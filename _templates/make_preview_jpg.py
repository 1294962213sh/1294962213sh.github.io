#!/usr/bin/env python3
"""Compose wand-willow-gifted/preview.jpg (1200x630) from a 430-wide, 2x render at 12 s (shots/p430-12.0s.png)."""
from PIL import Image, ImageDraw, ImageFilter
src = Image.open('shots/p430-12.0s.png'); W,H = 1200,630
bg = Image.new('RGB',(W,H),(22,29,79))
glow = Image.new('RGB',(W,H),(22,29,79)); ImageDraw.Draw(glow).ellipse((200,-300,1000,300),fill=(44,56,130)); glow = glow.filter(ImageFilter.GaussianBlur(120)); bg = Image.blend(bg, glow, .8)
orb = Image.new('RGBA',(W,H),(0,0,0,0)); od = ImageDraw.Draw(orb)
for (x,y,r,a) in [(90,120,90,70),(1120,470,120,60),(1040,90,60,70),(150,520,70,50)]: od.ellipse((x-r,y-r,x+r,y+r),fill=(255,228,180,a))
orb = orb.filter(ImageFilter.GaussianBlur(28)); bg.paste(orb,(0,0),orb)
def place(im, x, y):
    sh = Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x+6,y+18,x+im.width+6,y+im.height+18),12,fill=(0,0,0,140)); sh = sh.filter(ImageFilter.GaussianBlur(18)); bg.paste(sh,(0,0),sh)
    m = Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width,im.height),8,fill=255); bg.paste(im,(x,y),m)
hero = src.crop((72,100,788,628)); hero = hero.resize((640, int(640*hero.height/hero.width)), Image.LANCZOS)
place(hero, 48, (H-hero.height)//2)
txt = src.crop((62,650,798,1225)); card = Image.new('RGB',txt.size,(246,233,231)); card.paste(txt,(0,0))
card = card.resize((440, int(440*card.height/card.width)), Image.LANCZOS)
place(card, 724, (H-card.height)//2)
bg.save('wand-willow-gifted/preview.jpg', quality=88, optimize=True); print("preview.jpg ok")
