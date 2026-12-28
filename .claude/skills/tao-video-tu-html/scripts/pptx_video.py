#!/usr/bin/env python3
"""Dựng MP4 từ PowerPoint, hiện từng ý theo thứ tự bấm chuột.
  python3 pptx_video.py bai.pptx --kich-ban                      -> kich-ban.json
  python3 pptx_video.py bai.pptx --audio tts --out video.mp4     [--khong-tieng-dong] [--trang 1,4] [--am-thanh-rieng sua.json]
  --audio khong : video không lời, thời gian tính theo độ dài chữ
Tự dừng 2 giây trước ý mở đầu bằng Lời giải/Giải/Trả lời/Đáp án; thêm chỗ khác bằng --dung.
Giọng: tts/SS_YY.(mp3|wav|m4a). sua.json: {"05_02":"dung","05_03":"sai"} (dung, sai, khong, dapso, y)
Cần python-pptx, LibreOffice (soffice), pdftoppm, FFmpeg."""
import argparse, json, os, re, subprocess
from concurrent.futures import ThreadPoolExecutor
from lxml import etree
from pptx import Presentation
from pptx.oxml.ns import qn

FPS = 30

def clicks(slide):
    """Mỗi lần bấm: danh sách (spid, (đoạn đầu, đoạn cuối) | None, loại hiệu ứng)."""
    seq = [c for c in slide._element.iter(qn('p:cTn')) if c.get('nodeType') == 'mainSeq']
    if not seq:
        return []
    out = []
    for par in seq[0].find(qn('p:childTnLst')).findall(qn('p:par')):
        tg = []
        for eff in par.iter(qn('p:cTn')):
            cls = eff.get('presetClass')
            if cls not in ('entr', 'exit'):
                continue
            for t in eff.iter(qn('p:spTgt')):
                pr = t.find('.//' + qn('p:pRg'))
                key = (t.get('spid'), (int(pr.get('st')), int(pr.get('end'))) if pr is not None else None, cls)
                if key not in tg:
                    tg.append(key)
        out.append(tg)
    return out

def elements(slide, spid):
    # công thức toán lưu 2 bản (mc:Choice và mc:Fallback): phải xử lý cả hai
    return [c.getparent().getparent() for c in slide._element.iter(qn('p:cNvPr')) if c.get('id') == spid]

def clear_fill():
    f = etree.Element(qn('a:solidFill'))
    c = etree.SubElement(f, qn('a:srgbClr'), val='FFFFFF')
    etree.SubElement(c, qn('a:alpha'), val='0')
    return f

def hide_para(p):
    """Làm chữ trong suốt (không xoá, để bố cục không xê dịch)."""
    for r in p.iter(qn('a:r'), qn('a:fld'), qn('m:r')):
        rp = r.find(qn('a:rPr'))
        if rp is None:
            rp = etree.Element(qn('a:rPr'))
            t = r.find(qn('a:t'))
            if t is None:
                t = r.find(qn('m:t'))
            (t if t is not None else r[-1]).addprevious(rp)
        for tag in ('a:noFill', 'a:solidFill', 'a:gradFill', 'a:highlight'):
            for x in rp.findall(qn(tag)):
                rp.remove(x)
        ln = rp.find(qn('a:ln'))
        rp.insert(0 if ln is None else 1, clear_fill())
    pPr = p.find(qn('a:pPr'))
    if pPr is not None and (pPr.find(qn('a:buChar')) is not None or pPr.find(qn('a:buAutoNum')) is not None):
        for x in pPr.findall(qn('a:buClr')) + pPr.findall(qn('a:buClrTx')):
            pPr.remove(x)
        bu = etree.Element(qn('a:buClr'))
        c = etree.SubElement(bu, qn('a:srgbClr'), val='FFFFFF')
        etree.SubElement(c, qn('a:alpha'), val='0')
        i = 0
        for i, ch in enumerate(pPr):
            if ch.tag not in (qn('a:lnSpc'), qn('a:spcBef'), qn('a:spcAft')):
                break
        pPr.insert(i, bu)

def save_state(src, k, out):
    P = Presentation(src)
    for s in P.slides:
        cl = clicks(s)
        hidden = [t for g in cl[k:] for t in g if t[2] == 'entr'] + [t for g in cl[:k] for t in g if t[2] == 'exit']
        drop = []
        for spid, pr, _ in hidden:
            for el in elements(s, spid):
                body = el.find(qn('p:txBody'))
                if pr is None or body is None:
                    drop.append(el)
                else:
                    for p in body.findall(qn('a:p'))[pr[0]:pr[1] + 1]:
                        hide_para(p)
        for el in drop:
            if el.getparent() is not None:
                el.getparent().remove(el)
    P.save(out)

def step_texts(src):
    res = []
    for s in Presentation(src).slides:
        cl = clicks(s)
        first = ' '.join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame)
        notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide and s.notes_slide.notes_text_frame else ''
        steps = []
        for g in cl:
            t = []
            for spid, pr, _ in g:
                els = elements(s, spid)
                if not els:
                    continue
                ps = list(els[0].iter(qn('a:p')))
                if pr:
                    ps = ps[pr[0]:pr[1] + 1]
                for p in ps:
                    x = ''.join(n.text or '' for n in p.iter(qn('a:t'), qn('m:t')))
                    if x.strip():
                        t.append(x)
            steps.append(' / '.join(t))
        res.append({'steps': steps, 'title': first[:200], 'notes': notes})
    return res

def ff(args):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y'] + args, check=True)

def duration(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

def tone(f, st, d, v):
    return f'{v}*sin(2*PI*{f}*(t-{st}))*exp(-(t-{st})*{d})*gte(t,{st})'

def make_sounds(work):
    """Tiếng động tự tổng hợp, giống render.js."""
    ev = {'y': (.18, '0.35*sin(2*PI*(500*t+1600*t*t))*exp(-t*22)'),
          'dung': (.45, tone(880, 0, 9, .25) + '+' + tone(1318.5, .09, 9, .25)),
          'sai': (.4, tone(311, 0, 9, .3) + '+' + tone(233, .13, 9, .3)),
          'khong': (.2, tone(620, 0, 35, .35) + '+' + tone(930, 0, 45, .15)),
          'dapso': (.75, '+'.join(tone(f, round(i * .08, 2), 6, .18) for i, f in enumerate([523.25, 659.25, 783.99, 1046.5])))}
    for n, (d, e) in ev.items():
        ff(['-f', 'lavfi', '-i', f"aevalsrc='{e}':d={d}", '-ar', '48000', '-ac', '2', f'{work}/sfx_{n}.wav'])
    ff(['-f', 'lavfi', '-i', 'anoisesrc=color=pink:amplitude=0.6:d=0.5:seed=7', '-af',
        'highpass=f=500,lowpass=f=3500,afade=t=in:d=0.22,afade=t=out:st=0.22:d=0.28,volume=2.0',
        '-ar', '48000', '-ac', '2', f'{work}/sfx_trang.wav'])

def kind(text):
    t = text.lower().strip()
    if '✓' in t or t.startswith('đáp án') or t.startswith('đáp số'):
        return 'dapso'
    if 'không phải mệnh đề' in t[:25] or t.startswith('không là') or t.startswith('không phải'):
        return 'khong'
    d, s = bool(re.search(r'\bđúng\b', t)), bool(re.search(r'\bsai\b', t))
    if len(t) > 110 or d == s:
        return 'y'
    return 'dung' if d else 'sai'

def pauses(info, extra):
    """Các ý cần dừng trước khi hiện: chữ mở đầu là lời giải (chỉ ý đầu của cụm) và các mã ghi thêm."""
    res = set(extra)
    for i, x in enumerate(info, 1):
        before = False
        for k, t in enumerate(x['steps'], 1):
            now = bool(re.match(r'(lời giải|giải\b|trả lời|đáp án|đáp số|✓)', t.strip().lower()))
            if now and not before:
                res.add(f'{i:02d}_{k:02d}')
            before = now
    return res

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pptx')
    ap.add_argument('--kich-ban', action='store_true')
    ap.add_argument('--audio')
    ap.add_argument('--out', default='video.mp4')
    ap.add_argument('--work', default='_lam-viec')
    ap.add_argument('--trang')
    ap.add_argument('--khong-tieng-dong', action='store_true')
    ap.add_argument('--am-thanh-rieng')
    ap.add_argument('--dung', default='', help='mã cần dừng thêm, ví dụ 06_02,06_07')
    ap.add_argument('--giay-dung', type=float, default=2.0, help='0 = không dừng')
    a = ap.parse_args()
    info = step_texts(a.pptx)
    pages = [int(x) for x in a.trang.split(',')] if a.trang else list(range(1, len(info) + 1))
    if a.kich_ban:
        res = []
        for i in pages:
            x = info[i - 1]
            res.append({'id': f'{i:02d}_00', 'text': x['title'], 'notes': x['notes']})
            res += [{'id': f'{i:02d}_{k:02d}', 'text': t} for k, t in enumerate(x['steps'], 1)]
        json.dump(res, open('kich-ban.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(len(pages), 'trang,', len(res), 'đoạn -> kich-ban.json')
        return
    if not a.audio:
        ap.error('cần --audio THU_MUC (hoặc --audio khong)')
    silent = a.audio == 'khong'
    sfx = not a.khong_tieng_dong
    fix = json.load(open(a.am_thanh_rieng)) if a.am_thanh_rieng else {}

    def clip(i, k):
        if silent:
            return None
        for e in ('mp3', 'wav', 'm4a'):
            f = f'{a.audio}/{i:02d}_{k:02d}.{e}'
            if os.path.exists(f):
                return f
        return None

    stop = pauses(info, [x for x in a.dung.split(',') if x]) if a.giay_dung > 0 else set()

    keys = [(i, k) for i in pages for k in range(len(info[i - 1]['steps']) + 1)]
    if not silent:
        miss = [f'{i:02d}_{k:02d}' for i, k in keys if not clip(i, k)]
        if miss:
            raise SystemExit('Thiếu giọng đọc: ' + ' '.join(miss))

    st, seg = f'{a.work}/st', f'{a.work}/seg'
    os.makedirs(st, exist_ok=True)
    os.makedirs(seg, exist_ok=True)
    top = max(len(info[i - 1]['steps']) for i in pages)
    for k in range(top + 1):
        save_state(a.pptx, k, f'{st}/k{k:02d}.pptx')
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', st] + [f'{st}/k{k:02d}.pptx' for k in range(top + 1)],
                   check=True, capture_output=True)
    P = Presentation(a.pptx)
    ratio = min(1920 / P.slide_width, 1080 / P.slide_height)
    w, h = int(P.slide_width * ratio) // 2 * 2, int(P.slide_height * ratio) // 2 * 2
    for i, k in keys:
        subprocess.run(['pdftoppm', '-png', '-scale-to-x', str(w), '-scale-to-y', str(h), '-f', str(i), '-l', str(i),
                        '-singlefile', f'{st}/k{k:02d}.pdf', f'{st}/{i:02d}_{k:02d}'], check=True, capture_output=True)
    make_sounds(a.work)
    ff(['-f', 'lavfi', '-i', 'color=white:s=1920x1080', '-frames:v', '1', f'{st}/trang.png'])

    jobs, prev = [], f'{st}/trang.png'
    for i, k in keys:
        cur = f'{st}/{i:02d}_{k:02d}.png'
        jobs.append((i, k, prev, cur))
        prev = cur

    def build(job):
        i, k, before, after = job
        key = f'{i:02d}_{k:02d}'
        info_i = info[i - 1]
        text = info_i['steps'][k - 1] if k else info_i['title']
        last = k == len(info_i['steps'])
        c = clip(i, k)
        lead = .55 if sfx else .4
        want = lead + duration(c) + (1.1 if last else .5) if c else min(7, max(2, 1.2 + len(text) / 18)) + (2 if last else 0)
        wait = a.giay_dung if key in stop else 0  # giữ hình cũ, im lặng, rồi mới hiện
        sec = round((max(2.5, want) + wait) * FPS) / FPS
        f = f'scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:white,setsar=1,format=yuv420p,fps={FPS}'
        ff(['-loop', '1', '-framerate', str(FPS), '-t', str(sec), '-i', before,
            '-loop', '1', '-framerate', str(FPS), '-t', str(sec), '-i', after,
            '-filter_complex', f'[0:v]{f}[a];[1:v]{f}[b];[a][b]xfade=transition=fade:duration={0.5 if k == 0 else 0.3}:offset={wait}[v]',
            '-map', '[v]', '-t', str(sec), '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'stillimage', '-crf', '20', f'{seg}/{key}.mp4'])
        inp, flt, mix, n = ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo'], [], ['[0:a]'], 1
        if sfx:
            inp += ['-i', f"{a.work}/sfx_{fix.get(key) or (kind(text) if k else 'trang')}.wav"]
            flt.append(f'[{n}:a]volume=0.55,adelay={int(wait * 1000)}:all=1[s]')
            mix.append('[s]')
            n += 1
        if c:
            inp += ['-i', c]
            flt.append(f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int((wait + lead) * 1000)}:all=1[v]')
            mix.append('[v]')
        flt.append(f"{''.join(mix)}amix=inputs={len(mix)}:duration=longest:normalize=0[o]")
        ff(inp + ['-filter_complex', ';'.join(flt), '-map', '[o]', '-t', str(sec), f'{seg}/{key}.wav'])
        return key

    with ThreadPoolExecutor(4) as ex:
        ids = list(ex.map(build, jobs))
    for ext in ('mp4', 'wav'):
        with open(f'{a.work}/{ext}.txt', 'w') as f:
            f.write(''.join(f"file 'seg/{x}.{ext}'\n" for x in ids))
    sound = sfx or not silent
    args = ['-f', 'concat', '-safe', '0', '-i', f'{a.work}/mp4.txt']
    if sound:
        args += ['-f', 'concat', '-safe', '0', '-i', f'{a.work}/wav.txt', '-map', '0:v', '-map', '1:a',
                 '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k']
    ff(args + ['-c:v', 'copy', '-movflags', '+faststart', a.out])
    print('Xong:', a.out, len(ids), 'đoạn')

if __name__ == '__main__':
    main()
