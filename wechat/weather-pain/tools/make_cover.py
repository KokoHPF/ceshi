#!/usr/bin/env python3
"""鲜亮风封面：钴蓝渐变底 + 雨丝 + 白色粗体大标题 + 黄色副标题条 + 左右圆形照片徽章。
标题集中在中央正方形内（适配 1:1 裁切）。
用法：python3 tools/make_cover.py <字体目录> <左图> <右图> <输出.jpg>"""
import random
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

FD, LP, RP, OUT = sys.argv[1:5]
S = lambda s, w='Black': ImageFont.truetype(f'{FD}/NotoSansSC-{w}.otf', int(s))

W, H = 3600, 1532
top, bot = (30, 110, 255), (0, 190, 255)
bg = Image.new('RGB', (W, H))
d = ImageDraw.Draw(bg)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=tuple(int(top[i] * (1 - t) + bot[i] * t) for i in range(3)))
# 雨丝
random.seed(5)
rain = Image.new('L', (W, H), 0); rd = ImageDraw.Draw(rain)
for _ in range(260):
    x, y, l = random.randint(-200, W), random.randint(-200, H), random.randint(60, 180)
    rd.line([x, y, x - l * 0.35, y + l], fill=random.randint(60, 140), width=5)
bg = Image.composite(Image.new('RGB', (W, H), (255, 255, 255)), bg, rain.point(lambda v: int(v * 0.45)))
d = ImageDraw.Draw(bg)
cx = W // 2


def badge(path, c, r, ring=(255, 225, 77)):
    ph = ImageOps.fit(Image.open(path).convert('RGB'), (2 * r, 2 * r), centering=(0.5, 0.45))
    m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * r, 2 * r], fill=255)
    sh = Image.new('L', (W, H), 0)
    ImageDraw.Draw(sh).ellipse([c[0] - r - 6, c[1] - r + 24, c[0] + r + 6, c[1] + r + 36], fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(30))
    global bg
    bg = Image.composite(Image.new('RGB', (W, H), (10, 40, 110)), bg, sh)
    dd = ImageDraw.Draw(bg)
    dd.ellipse([c[0] - r - 22, c[1] - r - 22, c[0] + r + 22, c[1] + r + 22], fill=ring)
    bg.paste(ph, (c[0] - r, c[1] - r), m)


badge(LP, (520, 820), 380)
badge(RP, (W - 520, 760), 380)
d = ImageDraw.Draw(bg)


def snow(x, y, s, c=(255, 255, 255)):
    for a in range(3):
        import math
        ang = math.pi / 3 * a
        dx, dy = s * math.cos(ang), s * math.sin(ang)
        d.line([x - dx, y - dy, x + dx, y + dy], fill=c, width=10)
    d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=c)


snow(1080, 250, 70); snow(2560, 1320, 60); snow(2620, 230, 46)


def ct(y, t, f, c, sp=0, stroke=0, sc=None):
    w = sum(d.textlength(ch, font=f) for ch in t) + sp * (len(t) - 1)
    x = cx - w / 2
    for ch in t:
        d.text((x, y), ch, font=f, fill=c, stroke_width=stroke, stroke_fill=sc); x += d.textlength(ch, font=f) + sp


# 角标
f = S(70, 'Bold')
tag = '冬季关节科普'
tw = d.textlength(tag, font=f) + 90
d.rounded_rectangle([cx - tw / 2, 130, cx + tw / 2, 250], 60, fill=(255, 255, 255))
d.text((cx, 190), tag, font=f, fill=(30, 100, 240), anchor='mm')
# 主标题
shadow = (12, 50, 140)
for dy in (14,):
    ct(330 + dy, '一降温', S(330), shadow, sp=10)
    ct(690 + dy, '就关节疼', S(330), shadow, sp=10)
ct(330, '一降温', S(330), (255, 255, 255), sp=10)
ct(690, '就关节疼', S(330), (255, 255, 255), sp=10)
# 黄色副标题条
f = S(118, 'Black'); sub = '关节真的能预报天气吗？'
sw = d.textlength(sub, font=f) + 120
d.rounded_rectangle([cx - sw / 2, 1130, cx + sw / 2, 1310], 24, fill=(255, 225, 77))
d.text((cx, 1220), sub, font=f, fill=(20, 30, 60), anchor='mm')
d.text((cx, 1420), '骨科康复小黄　·　十余项研究告诉你', font=S(56, 'Medium'), fill=(225, 240, 255), anchor='mm')

bg.resize((1800, 766), Image.LANCZOS).save(OUT, quality=93)
print('cover ok')
