"""Sửa hình cắt từ PPT (chạy một lần trong thư mục này sau cat_hinh.py; h4a_new là bản cắt rộng từ PDF trang 4).
h6, h7: tách nhãn trục đè lên số; h15_de: bỏ đường Δ′; h20_de: bỏ toạ độ điểm B."""
from PIL import Image, ImageDraw, ImageFont

F = lambda c, i=True: ImageFont.truetype("LiberationSans-Italic.ttf" if i else "LiberationSans-Regular.ttf", c)
MUC, TRANG = "#0F172A", "white"


def nhan_truc(tep, o, so, truc_x, y):
    im = Image.open(tep).convert("RGB")
    d = ImageDraw.Draw(im)
    d.rectangle(o, fill=TRANG)
    d.text((truc_x - 16, y), so, font=F(44), fill=MUC, anchor="rm")
    d.text((truc_x + 16, y), "y", font=F(44), fill=MUC, anchor="lm")
    im.save(tep)


nhan_truc("h6.png", (385, 25, 430, 80), "4", 369, 58)
nhan_truc("h7.png", (572, 32, 625, 92), "2", 556, 62)
im = Image.open("h7.png")  # bớt khoảng trắng giữa hình và chú thích
moi = Image.new("RGB", (im.width, 590), TRANG)
moi.paste(im.crop((0, 0, im.width, 450)), (0, 0))
moi.paste(im.crop((0, 790, im.width, im.height)), (0, 520))
moi.save("h7.png")

im = Image.open("h15.png").convert("RGB")
d = ImageDraw.Draw(im)
nen = im.getpixel((100, 400))  # màu đất liền
d.rectangle((180, 120, 372, 762), fill=nen)
d.rectangle((245, 16, 280, 762), fill=nen)
d.rectangle((245, 0, 280, 15), fill=TRANG)
d.rectangle((245, 765, 280, 785), fill=TRANG)
im.save("h15_de.png")

im = Image.open("h20.png").convert("RGB")
d = ImageDraw.Draw(im)
d.rectangle((465, 110, 700, 175), fill=TRANG)
d.line((450, 142, 511, 99), fill="#DC2626", width=9)  # vẽ lại đoạn parabol vừa bị che
d.ellipse((437, 130, 462, 155), fill="#DC2626")
d.text((478, 148), "B", font=F(46), fill=MUC, anchor="lm")
im.save("h20_de.png")
