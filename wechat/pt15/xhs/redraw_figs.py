#!/usr/bin/env python3
"""编者据原文图 2、图 3 重绘的中文示意图（结构照原文，文字为编者翻译/补注）。
用法：python3 redraw_figs.py <字体目录> <work 目录>  → work/fig2_zh.jpg, work/fig3_zh.jpg"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

FONTS, WORK = sys.argv[1:3]
F = lambda w, s: ImageFont.truetype(os.path.join(FONTS, f'NotoSansSC-{w}.otf'), s)
NAVY, ACC, TEAL, ORG = (22, 50, 79), (238, 99, 72), (24, 128, 128), (214, 140, 30)
LIGHT = {ACC: (253, 232, 225), TEAL: (222, 240, 238), ORG: (255, 241, 214), NAVY: (228, 234, 242)}
WHITE, INK, MUTED, LINE = (255, 255, 255), (40, 40, 40), (110, 110, 110), (170, 180, 190)


def ctext(d, box, s, f, fill):
    x0, y0, x1, y1 = box
    lines = s.split('\n'); lh = f.size * 1.3; h = lh * len(lines)
    y = (y0 + y1) / 2 - h / 2 + (lh - f.size) / 2 - f.size * 0.12
    for ln in lines:
        d.text(((x0 + x1) / 2 - d.textlength(ln, font=f) / 2, y), ln, font=f, fill=fill); y += lh


def fig2():
    W, H = 1920, 900
    im = Image.new('RGB', (W, H), WHITE); d = ImageDraw.Draw(im)
    top = (W / 2 - 300, 40, W / 2 + 300, 190)
    d.rounded_rectangle(top, 28, fill=NAVY); ctext(d, top, '骨折风险', F('Black', 76), WHITE)
    cols = [(ACC, '跌倒次数', '少摔几次', '平衡、步态、\n功能性训练'),
            (TEAL, '跌倒冲击', '摔得轻一点', '安全着地技巧\n（快蹲、屈肘、翻滚）'),
            (ORG, '骨强度', '骨头更结实', '冲击类、高负荷\n抗阻训练')]
    bw, gap = 560, 60; x0 = (W - 3 * bw - 2 * gap) / 2; yb = 300
    d.line([W / 2, 190, W / 2, 245], fill=LINE, width=8)
    d.line([x0 + bw / 2, 245, x0 + 2.5 * bw + 2 * gap, 245], fill=LINE, width=8)
    for i, (c, a, b, e) in enumerate(cols):
        x = x0 + i * (bw + gap); cx = x + bw / 2
        d.line([cx, 245, cx, yb], fill=LINE, width=8)
        d.rounded_rectangle([x, yb, x + bw, yb + 230], 28, fill=c)
        ctext(d, (x, yb + 20, x + bw, yb + 140), a, F('Black', 68), WHITE)
        ctext(d, (x, yb + 130, x + bw, yb + 210), b, F('Medium', 44), WHITE)
        d.rounded_rectangle([x, yb + 260, x + bw, yb + 520], 28, fill=LIGHT[c])
        ctext(d, (x, yb + 270, x + bw, yb + 330), '对应练什么', F('Bold', 38), c)
        ctext(d, (x, yb + 330, x + bw, yb + 510), e, F('Medium', 46), INK)
    im.save(os.path.join(WORK, 'fig2_zh.jpg'), quality=94)


def fig3():
    W, H = 1920, 1250
    im = Image.new('RGB', (W, H), WHITE); d = ImageDraw.Draw(im)
    top = (W / 2 - 330, 30, W / 2 + 330, 170)
    d.rounded_rectangle(top, 28, fill=NAVY); ctext(d, top, '运动要素', F('Black', 72), WHITE)
    groups = [(ACC, '运动强度', [('负荷幅度', '有多重'), ('负荷速率', '发力有多快')]),
              (TEAL, '运动量', [('负荷次数', '做多少下'), ('负荷时长', '每下受力持续多久'), ('负荷频率', '每秒做几下（Hz）')]),
              (ORG, '运动密度', [('负荷与休息之比', '按秒、分、天、\n周、月来安排')]),
              (NAVY, '训练频率', [('每周 / 每月\n练几次', '')])]
    bw, gap = 430, 26; x0 = (W - 4 * bw - 3 * gap) / 2; yh = 280
    d.line([W / 2, 170, W / 2, 225], fill=LINE, width=8)
    d.line([x0 + bw / 2, 225, x0 + 3.5 * bw + 3 * gap, 225], fill=LINE, width=8)
    for i, (c, name, leaves) in enumerate(groups):
        x = x0 + i * (bw + gap); cx = x + bw / 2
        d.line([cx, 225, cx, yh], fill=LINE, width=8)
        d.rounded_rectangle([x, yh, x + bw, yh + 130], 26, fill=c)
        ctext(d, (x, yh, x + bw, yh + 130), name, F('Black', 60), WHITE)
        y = yh + 170
        for a, b in leaves:
            hh = 230 if b else 150
            d.line([cx, y - 40, cx, y], fill=LINE, width=6)
            d.rounded_rectangle([x + 10, y, x + bw - 10, y + hh], 24, fill=LIGHT[c], outline=c, width=4)
            if b:
                ctext(d, (x, y + 15, x + bw, y + 95), a, F('Bold', 50), c)
                ctext(d, (x, y + 95, x + bw, y + hh - 15), b, F('Medium', 42), INK)
            else:
                ctext(d, (x, y, x + bw, y + hh), a, F('Bold', 50), c)
            y += hh + 40
    im.save(os.path.join(WORK, 'fig3_zh.jpg'), quality=94)


fig2(); fig3()
print('ok')
