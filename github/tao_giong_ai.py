"""Tạo giọng AI (edge-tts) cho từng đoạn lời đọc, ghi các file wav và moc.json."""

import asyncio
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import edge_tts

from moc_tu import ghep, tach

loi_doc, ra, giong = sys.argv[1], Path(sys.argv[2]), sys.argv[3]


async def doc(van, tep, tep_moc):
    """Ghi mp3 và mốc từng từ [(giây đầu, giây cuối, từ)] do chính bộ đọc trả về."""
    for lan in range(8):
        try:
            moc_tu = []
            with open(tep, "wb") as f:
                async for m in edge_tts.Communicate(van, giong, boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY")).stream():
                    if m["type"] == "audio":
                        f.write(m["data"])
                    elif m["type"] == "WordBoundary":  # đơn vị 100 nano giây
                        moc_tu.append((m["offset"] / 1e7, (m["offset"] + m["duration"]) / 1e7, m["text"]))
            tep_moc.write_text(json.dumps(moc_tu))
            return
        except Exception:
            if lan == 7:
                raise
            cho = min(5 * (lan + 1), 30)
            print(f"  lỗi, thử lại sau {cho} giây", flush=True)
            await asyncio.sleep(cho)


def dai_cua(tep):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(tep)]))


ra.mkdir(parents=True, exist_ok=True)
# Giọng đã tạo được lưu theo nội dung đoạn: chỉ đoạn bị sửa mới phải tạo lại
kho = Path(os.environ.get("KHO_GIONG") or ra / "kho")
kho.mkdir(parents=True, exist_ok=True)
moc = []
doan = re.split(r"\n\s*\n", Path(loi_doc).read_text(encoding="utf-8").strip())
for i, goc in enumerate(doan, 1):
    van, chu = tach(goc)
    mp3, wav = ra / f"{i:02d}.mp3", ra / f"{i:02d}.wav"
    print(f"Đoạn {i}/{len(doan)}", flush=True)
    da_co = kho / (hashlib.sha256(f"{giong}\n{van}".encode()).hexdigest() + ".mp3")
    moc_da_co = da_co.with_suffix(".json")
    if da_co.is_file() and da_co.stat().st_size and moc_da_co.is_file():
        shutil.copy(da_co, mp3)
        print("  dùng lại giọng đã tạo", flush=True)
    else:
        asyncio.run(doc(van, mp3, moc_da_co))
        shutil.copy(mp3, da_co)
        time.sleep(1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), str(wav)], check=True)
    log = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(wav), "-af", "silencedetect=noise=-35dB:d=0.3", "-f", "null", "-"],
        capture_output=True, text=True, check=True).stderr
    dai = dai_cua(wav)
    # mốc đầu mỗi câu: chỗ lặng kết thúc, bỏ lặng ở đầu và cuối đoạn
    cau = [0.0] + [round(float(e) - 0.1, 2) for e in re.findall(r"silence_end: ([\d.]+)", log)
                   if 0.5 < float(e) < dai - 0.5]
    moc.append({"dai": round(dai, 2), "cau": cau, "tu": ghep(van, chu, json.loads(moc_da_co.read_text()), dai)})
(ra / "moc.json").write_text(json.dumps(moc))
print(f"Đã tạo giọng cho {len(moc)} đoạn")
