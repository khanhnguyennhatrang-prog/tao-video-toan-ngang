"""Âm thanh vui tai khi chuyển cảnh, chuyển câu. Tự tổng hợp nên không vướng bản quyền."""

import tempfile
import wave
from pathlib import Path

import numpy as np

TAN_SO = 24000
_THU_MUC = Path(tempfile.mkdtemp(prefix="hieu_ung_"))


def _not(f0, f1, dai, tat=18.0, to=1.0):
    """Một tiếng trượt từ f0 tới f1 Hz, tắt dần."""
    t = np.arange(int(TAN_SO * dai)) / TAN_SO
    f = f0 * (f1 / f0) ** (t / dai)
    pha = 2 * np.pi * np.cumsum(f) / TAN_SO
    bao = np.minimum(1, t / 0.005) * np.exp(-tat * t) * np.minimum(1, (dai - t) / 0.01)
    return to * np.sin(pha) * bao


def _ghep(*cac):
    """cac = [(giây bắt đầu, sóng)]."""
    ra = np.zeros(max(int(b * TAN_SO) + len(s) for b, s in cac))
    for b, s in cac:
        i = int(b * TAN_SO)
        ra[i:i + len(s)] += s
    return ra


def _ghi(ten, song, am):
    tep = _THU_MUC / f"{ten}.wav"
    song = song / np.abs(song).max() * am
    with wave.open(str(tep), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(TAN_SO)
        f.writeframes((song * 32767).astype("<i2").tobytes())
    return str(tep)


def _vut():
    """Tiếng 'vút' khi chuyển cảnh, kèm hai nốt chuông."""
    t = np.arange(int(TAN_SO * 0.45)) / TAN_SO
    on = np.random.default_rng(1).standard_normal(len(t))
    on = np.convolve(on, np.ones(12) / 12, "same") * np.sin(np.pi * t / 0.45) ** 3
    return _ghep((0, on * 0.9), (0.05, _not(300, 1200, 0.3, 8, 0.35)),
                 (0.3, _not(1047, 1047, 0.25, 14, 0.5)), (0.4, _not(1568, 1568, 0.3, 14, 0.5)))


CHUYEN_CANH = _ghi("vut", _vut(), 0.22)
# các tiếng nhỏ luân phiên khi sang câu mới: bóc, ting, bíp, boong
CHUYEN_CAU = [_ghi("boc", _not(350, 900, 0.12, 25), 0.13),
              _ghi("ting", _ghep((0, _not(1760, 1760, 0.18, 22)), (0, _not(2637, 2637, 0.18, 30, 0.4))), 0.09),
              _ghi("bip", _ghep((0, _not(784, 784, 0.07, 20)), (0.06, _not(1175, 1175, 0.09, 20))), 0.11),
              _ghi("boong", _not(900, 450, 0.16, 18), 0.11)]
# đồng hồ tích tắc trong 2 giây suy nghĩ
TICH_TAC = _ghi("tich_tac", _ghep(*[(k * 0.5, _not(f, f, 0.05, 60)) for k, f in enumerate((1500, 1100, 1500, 1100))]), 0.14)
# chuông vui khi bắt đầu lời giải
LOI_GIAI = _ghi("ta_da", _ghep(*[(k * 0.08, _not(f, f, 0.35, 10)) for k, f in enumerate((523, 659, 784, 1047))]), 0.16)
