
# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont
OUT = r"D:\自动化任务\新闻自动化\视频\反馈"
BG=(250,246,238); INK=(35,31,26); ACC=(163,50,61); MUT=(154,140,119); LINE=(222,214,200)
F=r"C:\Windows\Fonts"
def font(s,b=False): return ImageFont.truetype(os.path.join(F,"msyhbd.ttc" if b else "msyh.ttc"), s)
def tw(d,t,f):
    b=d.textbbox((0,0),t,font=f); return b[2]-b[0], b[3]-b[1]
def ctext(d,cx,y,t,f,fill,sw=0,sf=None):
    w,h=tw(d,t,f); d.text((cx-w/2,y),t,font=f,fill=fill,stroke_width=sw,stroke_fill=sf)
def dots(img):
    d=ImageDraw.Draw(img)
    for y in range(0,img.height,30):
        for x in range(0,img.width,30):
            d.ellipse([x,y,x+2,y+2],fill=(232,224,210))
W,H=1920,1080

# 01 subtitle
img=Image.new("RGB",(W,H),BG); dots(img); d=ImageDraw.Draw(img)
d.text((80,42),"① 字幕：字号加大 + 不再截断",font=font(52,True),fill=INK)
d.text((80,112),"现在 40px，被切在“大”字上；改后 48px，整句保留",font=font(28),fill=MUT)
frame=Image.open(r"D:\自动化任务\新闻自动化\视频\成片\第34期-1206联播\f-e1.jpg").convert("RGB").resize((760,428))
def panel(y,label,sub,size,note,red):
    d.rectangle([80,y,840,y+428],outline=LINE,width=2)
    img.paste(frame,(80,y))
    d.rectangle([80,y,840,y+428],outline=LINE,width=2)
    f=font(size); w,h=tw(d,sub,f); cx=80+380; ty=y+428-62
    d.text((cx-w/2,ty),sub,font=f,fill=INK,stroke_width=3,stroke_fill=BG)
    if red: d.rectangle([cx-w/2-8,ty-8,cx+w/2+8,ty+h+14],outline=(220,60,60),width=3)
    d.text((900,y+20),label,font=font(34,True),fill=(220,60,60) if red else ACC)
    d.text((900,y+72),note,font=font(27),fill=INK)
panel(160,"现在 40px","我国变压器产能占全球大",40,"尾部被吃掉，应为“占全球约六成”",True)
panel(620,"改后 48px","我国变压器产能占全球约六成",48,"整句保留；字号 46–48，每行≤12字",False)
img.save(os.path.join(OUT,"01-字幕对比.jpg"),quality=92)

# 02 cover design
img=Image.new("RGB",(W,H),BG); dots(img); d=ImageDraw.Draw(img)
d.text((100,70),"● 12.06 联播解读",font=font(30,True),fill=ACC)
d.text((1720,72),"2026.12.06",font=font(26),fill=MUT,anchor="ra")
d.line([100,130,1820,130],fill=LINE,width=2)
d.text((100,210),"今天三件事",font=font(40),fill=ACC)
# big keywords
ctext(d,960,290,"变压器出口 +23%",font(120,True),INK)
ctext(d,960,450,"水利 6 万亿 · 火箭标准",font(84,True),ACC)
d.line([560,590,1360,590],fill=LINE,width=2)
ctext(d,960,640,"新闻联播天天有，带你解读最新信号",font(44),MUT)
ctext(d,960,760,"三组数字 · 三条产业链 · 一个判断",font(38),INK)
d.text((100,990),"数据来源：新闻联播 · 中电联 · 水利部 · 国家航天局",font=font(24),fill=MUT)
d.text((1820,990),"竖屏/横屏同款封面可自适应",font=font(24),fill=MUT,anchor="ra")
img.save(os.path.join(OUT,"02-封面方案.jpg"),quality=92)

# 03 third item no red
img=Image.new("RGB",(W,H),BG); dots(img); d=ImageDraw.Draw(img)
d.text((80,42),"③ “第三件”不再标红：序号不承担强调",font=font(52,True),fill=INK)
d.text((80,112),"强调交给数字和标题，序号统一墨黑；三个条目视觉权重一致",font=font(28),fill=MUT)
cards=[("第一件","电力装备 卖到高端"),("第二件","水利 6 万亿盘子"),("第三件","可复用火箭 标准先行")]
def row(y,red_third):
    for i,(k,t) in enumerate(cards):
        x=80+i*600
        d.rounded_rectangle([x,y,x+560,y+220],radius=18,fill=(255,255,255),outline=LINE,width=2)
        kc=(220,60,60) if (red_third and i==2) else MUT
        d.rounded_rectangle([x+200,y+26,x+360,y+76],radius=25,outline=kc,width=2)
        ctext(d,x+280,y+34,k,font(26),kc)
        ctext(d,x+280,y+110,t,font(34,True),INK)
row(220,True); d.text((80,196),"现在：第三件标红",font=font(26),fill=(220,60,60))
row(600,False); d.text((80,576),"改后：三件统一墨黑",font=font(26),fill=ACC)
d.text((80,900),"如果真要强调第三件，用它的数字/结论，而不是给序号换颜色",font=font(30),fill=INK)
img.save(os.path.join(OUT,"03-第三件不标红.jpg"),quality=92)
print("done")
