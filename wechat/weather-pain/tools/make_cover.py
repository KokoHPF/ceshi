#!/usr/bin/env python3
"""杂志风封面：满版雨夜街景 + 暗角压暗 + 胶片颗粒 + 细内框，文字集中在中央正方形内（适配 1:1 裁切）。
用法：python3 tools/make_cover.py <字体目录> <背景照片> <输出.jpg>"""
import random
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageEnhance

FD, BGP, OUT = sys.argv[1:4]
SE = lambda s, w='Bold': ImageFont.truetype(f'{FD}/NotoSerifSC-{w}.otf', int(s))
S = lambda s, w='Regular': ImageFont.truetype(f'{FD}/NotoSansSC-{w}.otf', int(s))

W, H = 2700, 1149
bg = ImageOps.fit(Image.open(BGP).convert('RGB'), (W, H), centering=(0.5, 0.45))
bg = ImageEnhance.Color(bg).enhance(0.55)
bg = ImageEnhance.Brightness(bg).enhance(0.62)
# 冷色调
tone = Image.new('RGB', (W, H), (18, 40, 52))
bg = Image.blend(bg, tone, 0.28)
# 中央压暗（径向）
mask = Image.new('L', (W, H), 0)
ImageDraw.Draw(mask).ellipse([W * 0.22, -H * 0.15, W * 0.78, H * 1.15], fill=200)
mask = mask.filter(ImageFilter.GaussianBlur(160))
bg = Image.composite(Image.new('RGB', (W, H), (8, 16, 22)), bg, mask)
# 边缘暗角
vig = Image.new('L', (W, H), 0)
ImageDraw.Draw(vig).rectangle([0, 0, W, H], outline=255, width=1)
vig = Image.new('L', (W, H), 255)
ImageDraw.Draw(vig).ellipse([-W * 0.15, -H * 0.4, W * 1.15, H * 1.4], fill=0)
vig = vig.filter(ImageFilter.GaussianBlur(220))
bg = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), bg, vig.point(lambda v: int(v * 0.75)))
# 胶片颗粒
random.seed(3)
g = Image.effect_noise((W, H), 28).filter(ImageFilter.GaussianBlur(0.7))
bg = Image.blend(bg, Image.merge('RGB', (g, g, g)), 0.06)

dr = ImageDraw.Draw(bg)
WHITE = (246, 242, 234); SOFT = (200, 208, 210); RED = (232, 96, 70)
m = 46
dr.rectangle([m, m, W - m, H - m], outline=(230, 230, 225), width=2)
cx = W // 2


def ct(y, t, f, c, sp=0):
    w = sum(dr.textlength(ch, font=f) for ch in t) + sp * (len(t) - 1)
    x = cx - w / 2
    for ch in t:
        dr.text((x, y), ch, font=f, fill=c); x += dr.textlength(ch, font=f) + sp


ct(150, 'JOINT PAIN  ×  WEATHER', SE(44, 'SemiBold'), SOFT, sp=10)
dr.line([cx - 60, 238, cx + 60, 238], fill=RED, width=4)
ct(330, '一降温', SE(190, 'Black'), WHITE, sp=14)
ct(560, '就关节疼', SE(190, 'Black'), WHITE, sp=14)
ct(820, '关节，真的能预报天气吗？', SE(66, 'SemiBold'), RED, sp=6)
ct(960, '骨科康复小黄　·　循证精读', S(38), SOFT, sp=8)
# 左右角标
dr.text((m + 40, H - m - 70), '冬季特辑', font=S(32), fill=SOFT)
dr.text((W - m - 40, H - m - 70), '十余项研究', font=S(32), fill=SOFT, anchor='ra')

bg.resize((1800, 766), Image.LANCZOS).save(OUT, quality=93)
print('cover ok')
