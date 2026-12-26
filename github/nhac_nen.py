"""Trộn nhạc nền nhẹ vào video. Nhạc do chính mã này tổng hợp nên không vướng bản quyền.

Dùng: python github/nhac_nen.py video.mp4   (ghi đè video.mp4)
"""

import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

TAN_SO = 22050
# C - Am - F - G, mỗi hợp âm 6 giây (Hz)
HOP_AM = [(261.63, 329.63, 392.00), (220.00, 261.63, 329.63),
          (174.61, 220.00, 261.63), (196.00, 246.94, 293.66)]
AM_LUONG = 0.035  # nhỏ hơn giọng đọc nhiều


def vong_nhac(giay=6.0):
    n = int(TAN_SO * giay)
    t = np.arange(n) / TAN_SO
    bao = np.minimum(1, np.minimum(t / 1.5, (giay - t) / 1.5))  # vào, ra êm
    doan = []
    for not_ in HOP_AM:
        nen = sum(np.sin(2 * np.pi * f * t) for f in not_) / 3 * bao
        for i in range(8):  # tiếng gảy rải nhẹ
            bat = int(i * n / 8)
            s = t[: n - bat]
            nen[bat:] += 0.35 * np.sin(2 * np.pi * 2 * not_[i % 3] * s) * np.exp(-4 * s) * np.minimum(1, s / 0.02)
        doan.append(nen * bao)
    return np.concatenate(doan)


video = Path(sys.argv[1])
with tempfile.TemporaryDirectory() as tam:
    nhac, ra = Path(tam) / "nhac.wav", Path(tam) / "ra.mp4"
    with wave.open(str(nhac), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(TAN_SO)
        f.writeframes((vong_nhac() * AM_LUONG * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-stream_loop", "-1", "-i", str(nhac),
                    "-filter_complex", "[0:a][1:a]amix=inputs=2:duration=first:normalize=0[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", str(ra)],
                   check=True)
    video.write_bytes(ra.read_bytes())
print(f"Đã trộn nhạc nền vào {video}")
