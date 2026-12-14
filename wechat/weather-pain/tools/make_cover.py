#!/usr/bin/env python3
"""期刊风封面（与本号其他封面同一版式：中间米色版心 + 左右实景照片）。
用法：python3 tools/make_cover.py <字体目录> <左图> <右图> <输出.jpg>"""
import random
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

FD, LEFT, RIGHT, OUT = sys.argv[1:5]
SE = lambda s, w='Bold': ImageFont.truetype(f'{FD}/NotoSerifSC-{w}.otf', int(s))
S = lambda s, w='Medium': ImageFont.truetype(f'{FD}/NotoSansSC-{w}.otf', int(s))

W, H = 2560, 1088
PW = 1180                     # 版心宽
x0 = (W - PW) // 2; x1 = x0 + PW
BRICK = (150, 52, 40); INK = (34, 34, 34); GREY = (96, 96, 96); CREAM = (250, 245, 236)

im = Image.new('RGB', (W, H), CREAM)
for path, (a, b) in [(LEFT, (0, x0)), (RIGHT, (x1, W))]:
    ph = ImageOps.fit(Image.open(path).convert('RGB'), (b - a, H), centering=(0.5, 0.5))
    im.paste(ph, (a, 0))

# 版心纸张颗粒
random.seed(7)
paper = Image.new('L', (PW, H), 0)
pd = paper.load()
for _ in range(PW * H // 9):
    pd[random.randrange(PW), random.randrange(H)] = random.randint(0, 255)
paper = paper.filter(ImageFilter.GaussianBlur(0.6))
panel = Image.new('RGB', (PW, H), CREAM)
dark = Image.new('RGB', (PW, H), (226, 216, 200))
panel = Image.composite(dark, panel, paper.point(lambda v: int(v * 0.16)))
im.paste(panel, (x0, 0))

dr = ImageDraw.Draw(im)
for x in (x0, x1 - 4):
    dr.rectangle([x, 0, x + 3, H], fill=BRICK)
cx = W // 2


def ct(y, t, f, c, sp=0):
    if sp:
        w = sum(dr.textlength(ch, font=f) for ch in t) + sp * (len(t) - 1)
        x = cx - w / 2
        for ch in t:
            dr.text((x, y), ch, font=f, fill=c); x += dr.textlength(ch, font=f) + sp
    else:
        dr.text((cx, y), t, font=f, fill=c, anchor='ma')


ct(70, 'WEATHER  &  JOINT  PAIN', SE(72, 'Black'), BRICK)
dr.line([cx - 420, 180, cx + 420, 180], fill=(205, 190, 170), width=2)
ct(206, '骨科循证精读　·　十余项研究', S(40), (70, 70, 70), sp=6)
ct(360, '一降温就关节疼', SE(150, 'Bold'), INK)
ct(560, '关节真的能预报天气吗？', SE(96, 'Bold'), BRICK)
dr.line([cx - 440, 730, cx + 440, 730], fill=(215, 202, 184), width=2)
ct(762, '荟萃分析　·　手机打卡　·　冬季训练', S(42), (52, 82, 96), sp=4)
ct(960, '骨科康复小黄', S(34, 'Regular'), GREY, sp=18)

im = im.resize((1800, 766), Image.LANCZOS)
im.save(OUT, quality=92)
print('cover ok')
