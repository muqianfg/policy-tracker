
# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

OUT = r"D:\自动化任务\新闻自动化\视频\反馈"
BG = (250,246,238); INK=(35,31,26); ACC=(163,50,61); MUT=(154,140,119); LINE=(222,214,200)
F = r"C:\Windows\Fonts"
def font(size, bold=False):
    return ImageFont.truetype(os.path.join(F, "msyhbd.ttc" if bold else "msyh.ttc"), size)
def tw(d, t, f):
    b = d.textbbox((0,0), t, font=f); return b[2]-b[0], b[3]-b[1]
def center_text(d, cx, y, t, f, fill, stroke=0, stroke_fill=None):
    w,h = tw(d,t,f); d.text((cx-w/2, y), t, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
def dots(img):
    d = ImageDraw.Draw(img)
    for y in range(0, img.height, 30):
        for x in range(0, img.width, 30):
            d.ellipse([x,y,x+2,y+2], fill=(232,224,210))

W,H = 1920,1080

# ---------- 01 subtitle comparison ----------
img = Image.new("RGB",(W,H),BG); dots(img); d = ImageDraw.Draw(img)
d.text((80,50), "① 字幕：字号 +8，且不再截断", font=font(54,True), fill=INK)
d.text((80,120), "现在：40px，被切在“大”字上，后面“约六成”丢了", font=font(30), fill=MUT)

frame = Image.open(r"D:\自动化任务\新闻自动化\视频\成片\第34期-1206联播\f-e1.jpg").convert("RGB").resize((900,506))
def panel(y, label, subtitle, size, note, red=False):
    d.rectangle([80,y,980,y+506], fill=(255,255,255))
    img.paste(frame,(80,y))
    d.rectangle([80,y,980,y+506], outline=LINE, width=2)
    f = font(size)
    w,h = tw(d, subtitle, f)
    cx = 80+450; ty = y+506-70
    d.text((cx-w/2, ty), subtitle, font=f, fill=INK, stroke_width=3, stroke_fill=BG)
    if red:
        d.rectangle([cx-w/2-8, ty-10, cx+w/2+8, ty+h+16], outline=(220,60,60), width=3)
    d.text((1020,y+10), label, font=font(34,True), fill=(220,60,60) if red else ACC)
    d.text((1020,y+60), note, font=font(27), fill=INK)
panel(190, "现在 40px", "我国变压器产能占全球大", 40, "尾部被吃掉：应为“占全球约六成”", red=True)
panel(190+560, "改后 48px", "我国变压器产能占全球约六成", 48, "整句保留；字号加大后更易读", red=False)
d.text((80, 1010), "规则：字幕按语义切分，宁可少切一次，也不许丢字；每行≤12字，字号 46–48", font=font(28), fill=MUT)
img.save(os.path.join(OUT,"01-字幕对比.jpg"), quality=92)
print("01 ok")
