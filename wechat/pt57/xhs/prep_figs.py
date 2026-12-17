#!/usr/bin/env python3
"""把 CC BY 原图的英文标注替换成中文，并裁出封面用图。用法：python3 prep_figs.py <work 目录> <字体目录>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
WORK, FONTS = sys.argv[1:3]
F = lambda s: ImageFont.truetype(os.path.join(FONTS, 'NotoSansSC-Bold.otf'), s)


def up(name, k=2):
    im = Image.open(os.path.join(WORK, name)).convert('RGB')
    im = im.resize((im.width * k, im.height * k), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(1.6, 80, 2))


def relabel(im, labels, fs=24):
    d = ImageDraw.Draw(im)
    for box, txt, *opt in labels:
        x0, y0, x1, y1 = box
        d.rectangle(box, fill='white')
        al = opt[0] if opt else 'l'; s = opt[1] if len(opt) > 1 else fs
        lines = txt.split('\n'); lh = s * 1.2; ty = (y0 + y1) / 2 - lh * len(lines) / 2
        for i, t in enumerate(lines):
            w = d.textlength(t, font=F(s))
            tx = x0 if al == 'l' else (x1 - w if al == 'r' else (x0 + x1 - w) / 2)
            d.text((tx, ty + i * lh), t, font=F(s), fill=(40, 40, 40))
    return im


# 咳嗽反射弧 + 正常/慢性咳嗽气道（Clin Transl Med 2023;13:e1343，CC BY）
im = up('CTM2-13-e1343-g002.jpg')
relabel(im, [
    ((0, 0, 44, 24), 'A'), ((0, 598, 40, 624), 'B'),
    ((744, 78, 960, 106), '孤束核', 'l', 28), ((744, 108, 960, 136), '三叉旁核', 'l', 28),
    ((744, 138, 960, 166), '颈静脉神经节', 'l', 28), ((744, 168, 960, 198), '结状神经节', 'l', 28),
    ((150, 180, 264, 212), '喉', 'r', 30), ((150, 272, 264, 304), '气管', 'r', 30),
    ((150, 390, 262, 424), '肺', 'r', 30), ((150, 484, 264, 516), '膈肌', 'r', 30),
    ((340, 596, 455, 634), '正常气道', 'c', 30), ((690, 596, 880, 634), '慢性咳嗽', 'c', 30),
    ((986, 662, 1120, 724), '内外源性\n气道刺激物', 'l', 22),
    ((0, 698, 112, 748), 'P2X3\n受体', 'c', 22), ((0, 754, 112, 802), 'TRP\n通道', 'c', 22),
    ((22, 864, 104, 890), 'Aδ纤维'), ((990, 880, 1070, 908), 'C纤维'), ((0, 926, 116, 952), '迷走神经'),
])
im.save(os.path.join(WORK, 'reflex_zh.jpg'), quality=92)
pad = Image.new('RGB', (im.width + 48, im.height + 40), 'white'); pad.paste(im, (24, 20))
pad.save(os.path.join(WORK, 'reflex_zh_pad.jpg'), quality=92)

# 胃食管反流性咳嗽的可能机制（Front Physiol 2022;13:1005404，CC BY）
im = up('fphys-13-1005404-g001.jpg')
relabel(im, [
    ((0, 352, 230, 394), '微量误吸', 'c', 34), ((14, 644, 210, 724), '食管动力障碍', 'c', 32),
    ((856, 204, 1040, 248), '酸反流', 'c', 34), ((834, 432, 1052, 474), '气道反流', 'c', 34),
    ((1056, 652, 1276, 696), '反射学说', 'c', 34), ((1172, 158, 1324, 278), '延髓\n咳嗽中枢', 'c', 30),
])
im.save(os.path.join(WORK, 'gerc_zh.jpg'), quality=92)

# 鼻腔后部分泌物内镜图（Int Arch Otorhinolaryngol 2023;28:e95，CC BY）
im = Image.open(os.path.join(WORK, '10-1055-s-0043-1767799-i2022041260or-1.jpg')).convert('RGB')
w = im.width // 3
for i, k in enumerate('abc'):
    p = im.crop((i * w + 26, 26, (i + 1) * w - 26, im.height - 4)).resize((w * 2 - 52, im.height * 2 - 60), Image.LANCZOS)
    p.filter(ImageFilter.UnsharpMask(1.4, 70, 2)).save(os.path.join(WORK, f'nasal_{k}.jpg'), quality=92)

# 封面用：反射弧人体部分（不含英文标注区）、慢性咳嗽气道局部
src = Image.open(os.path.join(WORK, 'CTM2-13-e1343-g002.jpg')).convert('RGB')
px = src.load()
for _ in range(3):  # 擦掉近水平的细标注引线：比上下 3 px 都暗、且上下相近的像素，用上下均值填补
    for y in range(36, 262):
        for x in range(75, 380):
            if x > 268 and y > 100: continue  # 避开肺内神经分支
            c, u, dn = px[x, y], px[x, y - 3], px[x, y + 3]
            if all(c[i] < u[i] - 6 and c[i] < dn[i] - 6 for i in range(3)) and sum(abs(u[i] - dn[i]) for i in range(3)) < 40:
                px[x, y] = tuple((u[i] + dn[i]) // 2 for i in range(3))
im = src.resize((src.width * 2, src.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 80, 2))
im.crop((290, 0, 740, 560)).save(os.path.join(WORK, 'cv_body.jpg'), quality=92)
im = Image.open(os.path.join(WORK, 'reflex_zh.jpg'))
im.crop((590, 640, 940, 900)).save(os.path.join(WORK, 'cv_airway.jpg'), quality=92)
