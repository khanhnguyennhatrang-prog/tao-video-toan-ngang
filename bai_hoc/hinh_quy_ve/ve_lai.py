"""Sửa h12 sau cat_hinh.py: dồn khoảng trắng; h12_de bỏ điểm C và đoạn AC (điểm cần tìm). Chạy một lần trên bản mới cắt."""
from PIL import Image, ImageDraw

goc = Image.open("h12.png").convert("RGB")
if goc.height < 600:
    raise SystemExit("h12.png đã sửa rồi")
moi = Image.new("RGB", (goc.width, 440), "white")
moi.paste(goc.crop((0, 0, goc.width, 345)), (0, 0))
moi.paste(goc.crop((0, 735, goc.width, goc.height)), (0, 375))
moi.save("h12.png")

de = moi.copy()
v = ImageDraw.Draw(de)
do, den = goc.getpixel((200, 71)), (15, 23, 42)
v.line([(764, 71), (861, 262)], fill="white", width=18)  # đoạn AC
v.rectangle([735, 0, 795, 100], fill="white")  # điểm C và nhãn
v.line([(720, 71), (810, 71)], fill=do, width=7)
de.save("h12_de.png")

# h7: cắt hình làm mất dấu ")" của nhãn y = √(2x² − 5x − 9)
from PIL import ImageFont

h7 = Image.open("h7.png").convert("RGB")
rong = Image.new("RGB", (h7.width + 40, h7.height), "white")
rong.paste(h7, (0, 0))
f = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 46)
ImageDraw.Draw(rong).text((h7.width - 2, 476), ")", font=f, fill=(29, 78, 216), anchor="ls")
rong.save("h7.png")
