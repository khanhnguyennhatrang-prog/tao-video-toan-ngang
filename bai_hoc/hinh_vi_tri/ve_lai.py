"""Bản hình bỏ đáp án, dùng lúc đọc đề. Chạy lại sau mỗi lần cat_hinh.py."""
from pathlib import Path
from PIL import Image, ImageDraw

os_ = Path(__file__).parent

# Hình của HĐ1: bỏ toạ độ M và các đường gióng
a = Image.open(os_ / "h3.png").convert("RGB")
goc = a.copy()
d = ImageDraw.Draw(a)
for o in [(624, 292, 790, 347), (464, 312, 586, 330), (592, 338, 610, 570), (415, 298, 452, 342), (588, 590, 615, 635)]:
    d.rectangle(o, fill="white")
a.paste(goc.crop((468, 305, 480, 340)), (468, 305))  # trục tung
for o in [(458, 312, 470, 330), (592, 578, 610, 590)]:
    d.rectangle(o, fill="white")
d.line([(16, 613), (1058, 92)], fill=goc.getpixel((200, 521)), width=7)
d.line([(440, 803), (702, 16)], fill=goc.getpixel((662, 136)), width=7)
d.ellipse((589, 310, 612, 333), fill=goc.getpixel((600, 321)))
a.save(os_ / "h3_de.png")

# Bài 7.12: bỏ điểm I và các đoạn nét đứt
a = Image.open(os_ / "h17.png").convert("RGB")
goc = a.copy()
d = ImageDraw.Draw(a)
d.line([(258, 401), (370, 68)], fill="white", width=16)
d.line([(314, 234), (370, 401)], fill="white", width=16)
d.ellipse((298, 218, 331, 251), fill="white")
d.rectangle((336, 172, 368, 218), fill="white")
a.paste(goc.crop((250, 340, 266, 385)), (250, 340))  # trục tung, lấy lại đoạn không có nét đứt
d.rectangle((262, 340, 278, 385), fill="white")
d.line([(14, 401), (625, 401)], fill=goc.getpixel((100, 401)), width=4)
d.line([(258, 340), (258, 440)], fill=goc.getpixel((258, 150)), width=4)
for x, y in [(258, 401), (370, 401), (370, 68)]:
    d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=goc.getpixel((370, 401)))
a.save(os_ / "h17_de.png")

# Hình 7.8: nhãn góc hiện thành "α_Δ" do mất chỉ số dưới, vẽ lại
from PIL import ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"
a = Image.open(os_ / "h11.png").convert("RGB")
cam = a.getpixel((350, 478))
d = ImageDraw.Draw(a)
for o, x, co_so in [((298, 374, 380, 416), 303, False), ((616, 374, 718, 418), 621, True)]:
    d.rectangle(o, fill="white")
    to, nho, be = (ImageFont.truetype(FONT, c) for c in (42, 29, 21))
    d.text((x, 407), "α", font=to, fill=cam, anchor="ls")
    x += d.textlength("α", font=to) + 1
    d.text((x, 415), "Δ", font=nho, fill=cam, anchor="ls")
    if co_so:
        d.text((x + d.textlength("Δ", font=nho), 418), "o", font=be, fill=cam, anchor="ls")
a.save(os_ / "h11_sua.png")
