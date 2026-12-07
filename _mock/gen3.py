
# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont
OUT=r"D:\自动化任务\新闻自动化\视频\反馈"
BG=(250,246,238); INK=(35,31,26); ACC=(163,50,61); MUT=(154,140,119); LINE=(222,214,200)
F=r"C:\Windows\Fonts"
def font(s,b=False): return ImageFont.truetype(os.path.join(F,"msyhbd.ttc" if b else "msyh.ttc"), s)
def tw(d,t,f):
    b=d.textbbox((0,0),t,font=f); return b[2]-b[0], b[3]-b[1]
def dots(img):
    d=ImageDraw.Draw(img)
    for y in range(0,img.height,30):
        for x in range(0,img.width,30):
            d.ellipse([x,y,x+2,y+2],fill=(232,224,210))
W,H=1920,1080
img=Image.new("RGB",(W,H),BG); dots(img); d=ImageDraw.Draw(img)
d.text((80,42),"① 字幕：字号加大 + 不再截断",font=font(52,True),fill=INK)
d.text((80,112),"现在 40px，被切在“大”字上；改后 48px，整句保留",font=font(28),fill=MUT)
frame=Image.open(r"D:\自动化任务\新闻自动化\视频\成片\第34期-1206联播\f-e1.jpg").convert("RGB").resize((760,428))
def panel(y,label,sub,size,note,red):
    img.paste(frame,(80,y))
    d.rectangle([80,y,840,y+428],outline=LINE,width=2)
    # 盖住原帧底部数据行，只保留字幕区
    d.rectangle([82,y+318,838,y+426],fill=BG)
    d.line([80,y+316,840,y+316],fill=(238,231,220),width=1)
    f=font(size); w,h=tw(d,sub,f); cx=80+380
    ty=y+330+(96-h)//2
    d.text((cx-w/2,ty),sub,font=f,fill=INK,stroke_width=3,stroke_fill=BG)
    if red: d.rectangle([cx-w/2-8,ty-8,cx+w/2+8,ty+h+12],outline=(220,60,60),width=3)
    d.text((900,y+20),label,font=font(34,True),fill=(220,60,60) if red else ACC)
    d.text((900,y+72),note,font=font(27),fill=INK)
panel(160,"现在 40px","我国变压器产能占全球大",40,"尾部被吃掉，应为“占全球约六成”",True)
panel(620,"改后 48px","我国变压器产能占全球约六成",48,"整句保留；字号 46–48，每行≤12字",False)
d.text((80,1052),"规则：字幕按语义整句切分，宁可多给一行，也不许丢字；字号 46–48",font=font(26),fill=MUT)
img.save(os.path.join(OUT,"01-字幕对比.jpg"),quality=92)
print("ok")
