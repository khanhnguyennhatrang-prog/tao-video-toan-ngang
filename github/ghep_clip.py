"""Ghép intro, một đoạn chuyển slide và outro vào video bài giảng.

Dùng (trong bai_hoc, sau phụ đề và nhạc nền): python ../github/ghep_clip.py video.mp4 [số màn hình]
Đoạn chuyển chỉ chèn đúng một lần, ở ranh giới hai màn hình: sau màn hình chỉ định (vừa giải xong
một bài khó), bỏ trống thì chỗ gần giữa video nhất. Mốc lấy từ moc_slide.json do khung_ppt ghi.
"""

import json
import subprocess
import sys
from pathlib import Path

CLIP = Path(__file__).with_name("clip")
SAU_MOC = 0.9  # moc_slide ghi trước lúc slide mờ hẳn chừng này giây


def hoi(tep, muc):
    return subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", muc,
                                    "-of", "default=nw=1:nk=1", str(tep)], text=True).split()


def cho_chuyen(moc, dai, man=None):
    """moc = {số màn hình: mốc hết màn hình}. Trả giây cần cắt, None nếu video chỉ có một màn hình."""
    if len(moc) < 2:
        return None
    ds = sorted((float(v) + SAU_MOC, int(k)) for k, v in moc.items())[:-1]  # không chèn sau màn hình cuối
    if man:
        chon = [t for t, k in ds if k == man]
        if not chon:
            sys.exit(f"::error::Không chèn được đoạn chuyển sau màn hình {man}")
        return chon[0]
    return min((t for t, _ in ds), key=lambda t: abs(t - dai / 2))


def main():
    video = Path(sys.argv[1])
    man = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else None
    rong, cao, fps, dai = hoi(video, "stream=width,height,r_frame_rate:format=duration")
    dai = float(dai)
    tep_moc = Path("moc_slide.json")
    cat = cho_chuyen(json.loads(tep_moc.read_text()), dai, man) if tep_moc.is_file() else None

    # các khúc: (chỉ số đầu vào, từ giây, đến giây)
    vao = [CLIP / "intro.mp4", video, CLIP / "chuyen.mp4", CLIP / "outro.mp4"]
    khuc = [(0, None, None)]
    khuc += [(1, 0, cat), (2, None, None), (1, cat, None)] if cat else [(1, None, None)]
    khuc.append((3, None, None))

    loc = []
    for j, (i, a, b) in enumerate(khuc):
        cat_v = cat_a = ""
        if a is not None or b is not None:
            moc = f"start={a or 0}" + (f":end={b}" if b else "")
            cat_v, cat_a = f"trim={moc},setpts=PTS-STARTPTS,", f"atrim={moc},asetpts=PTS-STARTPTS,"
        loc.append(f"[{i}:v]{cat_v}scale={rong}:{cao},fps={fps},format=yuv420p,setsar=1[v{j}]")
        loc.append(f"[{i}:a]{cat_a}aresample=44100,aformat=channel_layouts=stereo[a{j}]")
    loc.append("".join(f"[v{j}][a{j}]" for j in range(len(khuc))) + f"concat=n={len(khuc)}:v=1:a=1[v][a]")

    Path("chuyen_cat.json").write_text(json.dumps(cat))  # cho mo_ta.py

    ra = video.with_name("ghep_tam.mp4")
    lenh = ["ffmpeg", "-v", "error", "-y"]
    for t in vao:
        lenh += ["-i", str(t)]
    subprocess.run(lenh + ["-filter_complex", ";".join(loc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
                           "-crf", "21", "-preset", "veryfast", "-c:a", "aac", "-b:a", "128k", str(ra)], check=True)
    ra.replace(video)
    print(f"Đã ghép intro, outro" + (f", đoạn chuyển ở giây {cat:.1f}" if cat else "") + f" vào {video}")


if __name__ == "__main__":
    main()
