#!/usr/bin/env python3
"""Tách bản thu âm của MỘT trang thành từng ý, cắt ở những khoảng lặng dài nhất.
   python3 tach_ghi_am.py TRANG.m4a SO_DOAN SO_TRANG THU_MUC_RA
Người đọc nghỉ khoảng 2 giây giữa hai ý."""
import os, re, subprocess, sys
src, n, page, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
log = subprocess.run(['ffmpeg', '-i', src, '-af', 'silencedetect=noise=-35dB:d=0.6', '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
starts = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', log)]
ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
gaps = [(s, e) for s, e in zip(starts, ends) if s > 0.3 and e < dur - 0.3]
if len(gaps) < n - 1:
    sys.exit(f'Trang {page}: cần {n-1} khoảng nghỉ, chỉ thấy {len(gaps)}. Nhờ thu lại, nghỉ lâu hơn giữa các ý.')
ranked = sorted(gaps, key=lambda g: g[1] - g[0], reverse=True)
if n > 1 and len(ranked) >= n and ranked[n-2][1] - ranked[n-2][0] < 1.3 * (ranked[n-1][1] - ranked[n-1][0]):
    print(f'CẢNH BÁO trang {page}: khoảng nghỉ giữa các ý không rõ, hãy nghe kiểm tra.')
cuts = sorted(ranked[:n-1])
points = [0.0] + [x for s, e in cuts for x in (s, e)] + [dur]
os.makedirs(out, exist_ok=True)
trim = 'silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse'
for k in range(n):
    a, b = points[2*k], points[2*k+1]
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-ss', str(max(0, a-.1)), '-to', str(b+.1),
                    '-af', trim, f'{out}/{page:02d}_{k:02d}.wav'], check=True)
print(f'Trang {page}: tách {n} đoạn')
