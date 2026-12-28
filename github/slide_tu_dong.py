"""Dựng video từ dau_vao_slide/TEN.pptx và lời đọc TEN.md, giọng AI edge-tts.

    python slide_tu_dong.py TEN.pptx ket_qua.mp4 [giọng]
Thiếu TEN.md: ghi bản lời mẫu cạnh ket_qua.mp4 rồi thoát với mã 3.
"""

import asyncio
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".claude/skills/tao-video-tu-html/scripts/pptx_video.py"
GIONG = {"ai_nam": "vi-VN-NamMinhNeural", "ai_nu": "vi-VN-HoaiMyNeural"}

pptx, ra = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
giong = GIONG[sys.argv[3] if len(sys.argv) > 3 else "ai_nam"]
tam = Path(tempfile.mkdtemp())
ra.parent.mkdir(parents=True, exist_ok=True)


def chay(*them):
    subprocess.run([sys.executable, str(SCRIPT), str(pptx), *them], cwd=tam, check=True)


chay("--kich-ban")
kich_ban = json.loads((tam / "kich-ban.json").read_text(encoding="utf-8"))
md = pptx.with_suffix(".md")

if not md.is_file():
    mau = ra.parent / f"{pptx.stem}.md"
    mau.write_text("".join(f"- **{d['id']}:** {' '.join(d['text'].split())}\n" for d in kich_ban), encoding="utf-8")
    print(f"Chưa có {md.name}. Đã tạo bản lời mẫu {len(kich_ban)} đoạn.")
    sys.exit(3)

loi = dict(re.findall(r"^- \*\*(\d\d_\d\d):\*\*[ \t]*(\S.*?)\s*$", md.read_text(encoding="utf-8-sig"), re.M))
ids = [d["id"] for d in kich_ban]
# [dừng] ở đầu lời: dừng 2 giây trước khi ý đó hiện
dung = [i for i, van in loi.items() if van.startswith("[dừng]")]
loi = {i: van.removeprefix("[dừng]").strip() for i, van in loi.items()}
thieu, thua = [i for i in ids if i not in loi], [i for i in loi if i not in ids]
if thieu or thua:
    sys.exit(f"{md.name} không khớp slide. Thiếu {len(thieu)}: {' '.join(thieu[:15])}. Thừa {len(thua)}: {' '.join(thua[:15])}")


async def doc(van, tep):
    import edge_tts
    for lan in range(8):
        try:
            await edge_tts.Communicate(van, giong).save(str(tep))
            return
        except Exception:
            if lan == 7:
                raise
            await asyncio.sleep(min(5 * (lan + 1), 30))


async def doc_het():
    tts = tam / "tts"
    tts.mkdir()
    da_co = {}
    for n, i in enumerate(ids, 1):
        khoa = hashlib.sha256(loi[i].encode()).hexdigest()
        if khoa in da_co:
            shutil.copy(da_co[khoa], tts / f"{i}.mp3")
            continue
        print(f"Giọng {n}/{len(ids)}", flush=True)
        await doc(loi[i], tts / f"{i}.mp3")
        da_co[khoa] = tts / f"{i}.mp3"
        await asyncio.sleep(0.5)


asyncio.run(doc_het())
sua = pptx.with_suffix(".json")
chay("--audio", "tts", "--out", str(ra), "--dung", ",".join(dung), *(["--am-thanh-rieng", str(sua)] if sua.is_file() else []))

# Bot Telegram gửi tối đa 50 MB
if ra.stat().st_size > 49_000_000:
    dai = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ra)]))
    bv = max(int(45_000_000 * 8 / dai) - 130_000, 80_000)
    nen = ra.with_name("nen.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ra), "-c:v", "libx264", "-preset", "veryfast",
                    "-b:v", str(bv), "-maxrate", str(bv * 2), "-bufsize", str(bv * 4),
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(nen)], check=True)
    nen.replace(ra)
