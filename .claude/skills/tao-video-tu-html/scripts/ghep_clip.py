#!/usr/bin/env python3
"""Ghép clip video có sẵn (ví dụ video YouTube trên slide) vào video đã dựng bằng pptx_video.py.
  python3 scripts/ghep_clip.py CLIP.mp4 --sau 17_01 --out video-cuoi.mp4 [--work _lam-viec]
Chạy trong thư mục đã dựng (có _lam-viec/mp4.txt, wav.txt, seg/). Clip giữ tiếng gốc, đổi về 1920x1080, 30 fps.
"""
import argparse, os, subprocess, sys

def ff(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)

ap = argparse.ArgumentParser()
ap.add_argument('clip')
ap.add_argument('--sau', required=True, help='mã ý (SS_YY): clip chèn ngay sau đoạn này')
ap.add_argument('--out', default='video-cuoi.mp4')
ap.add_argument('--work', default='_lam-viec')
a = ap.parse_args()
w = a.work
ff('-i', a.clip, '-vf', 'scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,setsar=1,format=yuv420p,fps=30',
   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-an', f'{w}/seg/clip.mp4')
ff('-i', a.clip, '-vn', '-af', 'aresample=48000,aformat=channel_layouts=stereo', '-c:a', 'pcm_s16le', f'{w}/seg/clip.wav')
for e in ('mp4', 'wav'):
    out, found = [], False
    for line in open(f'{w}/{e}.txt'):
        out.append(line)
        if f'seg/{a.sau}.{e}' in line:
            out.append(f"file 'seg/clip.{e}'\n"); found = True
    if not found:
        sys.exit(f'Không thấy mã {a.sau}')
    open(f'{w}/{e}2.txt', 'w').writelines(out)
ff('-f', 'concat', '-safe', '0', '-i', f'{w}/mp42.txt', '-f', 'concat', '-safe', '0', '-i', f'{w}/wav2.txt', '-map', '0:v', '-map', '1:a',
   '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-c:v', 'copy', '-movflags', '+faststart', a.out)
print('Xong:', a.out)
