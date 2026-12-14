#!/usr/bin/env python3
"""《一降温就关节疼》推文配图（第 2 版，沿用本号"天冷以后，骨折真的更多吗？"的图表风格）。
全部为编者根据文献公开数据绘制，不使用论文原图。
用法：python3 tools/make_figs.py <字体目录> <输出目录>"""
import sys
from PIL import Image, ImageDraw, ImageFont

FD, OUT = sys.argv[1:3]
S = lambda s, w='Regular': ImageFont.truetype(f'{FD}/NotoSansSC-{w}.otf', int(s))
SE = lambda s, w='Bold': ImageFont.truetype(f'{FD}/NotoSerifSC-{w}.otf', int(s))

TEAL = (14, 94, 111); BRICK = (181, 71, 58); BG = (244, 248, 248); INK = (43, 43, 43); GREY = (122, 134, 139)
LGREY = (214, 222, 224); SAND = (226, 150, 92); CREAM = (250, 244, 236)
W = 1080


def canvas(h, title, sub=None):
    im = Image.new('RGB', (W, h), BG); dr = ImageDraw.Draw(im)
    dr.text((56, 48), title, font=S(46, 'Medium'), fill=INK)
    if sub: dr.text((58, 118), sub, font=S(28), fill=GREY)
    return im, dr


def note(dr, h, lines):
    y = h - 40 - 42 * len(lines)
    for l in lines: dr.text((58, y), l, font=S(25), fill=GREY); y += 42


def wrap(dr, t, f, w):
    out, line = [], ''
    for ch in t:
        if dr.textlength(line + ch, font=f) > w: out.append(line); line = ch
        else: line += ch
    return out + [line]


def person(dr, x, y, s, c, k=1.0):
    """简笔人形：x,y 为头顶中心，s 为高度，k 为胖瘦"""
    r = s * 0.15 * k
    dr.ellipse([x - r, y, x + r, y + 2 * r], fill=c)
    dr.rounded_rectangle([x - s * 0.24 * k, y + 2 * r + s * 0.05, x + s * 0.24 * k, y + s], radius=s * 0.12 * k, fill=c)


def save(im, n): im.save(f'{OUT}/img{n:02d}.jpg', quality=92)


# ---------- 图 1：10 个人里 7 个觉得天气影响关节痛 ----------
H = 820
im, dr = canvas(H, '10 位骨关节炎老人，7 位觉得"跟天气有关"', '欧洲六国 712 名 65～85 岁骨关节炎患者的自我报告')
for i in range(10):
    person(dr, 118 + i * 94, 200, 150, BRICK if i < 7 else LGREY)
dr.text((56, 386), '67.2%', font=S(66, 'Bold'), fill=BRICK)
dr.text((286, 410), '认为天气会影响自己的关节痛', font=S(32), fill=INK)
dr.line([56, 492, W - 56, 492], fill=LGREY, width=2)
dr.text((56, 516), '这些人平时也更疼（两周平均，0～10 分）', font=S(30), fill=INK)
for k, (lab, v, c) in enumerate([('自觉敏感', 4.1, BRICK), ('不觉得', 3.1, TEAL)]):
    y = 572 + k * 64
    dr.text((56, y + 4), lab, font=S(28), fill=INK)
    dr.rounded_rectangle([230, y, 230 + v * 150, y + 44], 4, fill=c)
    dr.text((246 + v * 150, y + 2), f'{v} 分', font=S(32, 'Medium'), fill=c)
note(dr, H, ['"觉得有关"是自我感受，不等于被测量证实。数据：Timmermans 等，2014。'])
save(im, 1)

# ---------- 图 2：2023 荟萃分析，用"关联强弱"代替相关系数 ----------
H = 760
im, dr = canvas(H, '骨关节炎疼痛，和哪种天气走得近？', '2023 年荟萃分析 · 条越长，关联越明显')
rows = [('气温', 0.36, '越冷越疼', BRICK, '3 项研究'), ('气压', 0.35, '气压越高越疼', BRICK, '3 项研究'), ('湿度', 0.086, '基本看不出关系', LGREY, '5 项研究')]
x0, x1 = 210, 900
yb = 590
for v, lab in [(0.1, '弱'), (0.3, '中等'), (0.5, '较强')]:
    x = x0 + (x1 - x0) * v / 0.6
    dr.line([x, 200, x, yb], fill=(222, 230, 232), width=2)
    dr.text((x, yb + 10), lab, font=S(26), fill=GREY, anchor='mt')
for k, (lab, r, txt, c, n) in enumerate(rows):
    y = 210 + k * 120
    dr.text((56, y + 2), lab, font=S(36, 'Medium'), fill=INK)
    dr.text((56, y + 50), n, font=S(24), fill=GREY)
    dr.rounded_rectangle([x0, y + 6, x0 + (x1 - x0) * r / 0.6, y + 62], 4, fill=c)
    dr.text((x0 + (x1 - x0) * r / 0.6 + 18, y + 10), txt, font=S(34, 'Medium'), fill=c if c != LGREY else GREY)
note(dr, H, ['条长为相关系数绝对值（气温 −0.36，气压 0.35，湿度 0.086），不是疼痛增幅。', '数据：Wang 等，2023。'])
save(im, 2)

# ---------- 图 3：Dixon 2019，换算成"疼痛加重的几率变化" ----------
H = 820
im, dr = canvas(H, '潮湿、刮风的日子，更容易"疼的一天"', '英国 2658 人手机打卡 · 疼痛加重的几率变化')
rows = [('湿度每高 10 个百分点', 13.9, BRICK), ('风速每大 1 米/秒', 2.0, BRICK), ('气压每高 10 百帕', -3.8, TEAL),
        ('气温每高 1℃', 0, LGREY), ('雨量每多 1 毫米', 0, LGREY)]
zx, sc = 560, 26
dr.line([zx, 190, zx, 650], fill=(170, 180, 184), width=3)
for k, (lab, v, c) in enumerate(rows):
    y = 200 + k * 92
    if v < 0:
        dr.text((zx + v * sc - 24, y + 8), lab, font=S(30), fill=INK, anchor='ra')
    else:
        dr.text((zx - 24, y + 8), lab, font=S(30), fill=INK, anchor='ra')
    if v:
        a, b = sorted([zx, zx + v * sc]); dr.rounded_rectangle([a, y, b, y + 50], 4, fill=c)
        if v > 0:
            dr.text((zx + v * sc + 16, y + 4), f'+{v:.1f}%', font=S(34, 'Medium'), fill=c)
        else:
            dr.text((zx + 16, y + 4), f'−{-v:.1f}%', font=S(34, 'Medium'), fill=c)
    else:
        dr.text((zx + 18, y + 6), '无明显变化', font=S(30), fill=GREY)
note(dr, H, ['由原文比值比换算（如 1.139 → +13.9%）。条件差的天气组合，几率也只高 20% 多一点。', '雨量为补充分析。数据：Dixon 等，2019。'])
save(im, 3)

# ---------- 图 4：Yimer 2022，100 个人的点阵 ----------
H = 1110
im, dr = canvas(H, '100 位慢性疼痛患者，对气温敏感的约 11 位', '英国 6213 人的再分析 · 已校正情绪、活动量等因素')
cols = [BRICK] * 6 + [SAND] * 5 + [LGREY] * 89
for i, c in enumerate(cols):
    r_, cc = divmod(i, 10)
    person(dr, 150 + cc * 86, 192 + r_ * 66, 58, c, 1.45)
ly = 864
for c, t, x in [(BRICK, '越冷越疼 约 6 位', 58), (SAND, '越热越疼 约 5 位', 400)]:
    dr.rounded_rectangle([x, ly + 6, x + 34, ly + 40], 6, fill=c); dr.text((x + 48, ly), t, font=S(30), fill=INK)
dr.rounded_rectangle([58, ly + 62, 92, ly + 96], 6, fill=LGREY); dr.text((106, ly + 56), '看不出与气温有关 约 89 位', font=S(30), fill=INK)
note(dr, H, ['按原文 6.3% 和 4.7% 取整。对湿度、风、气压敏感的人更少，', '每 100 人中约 2～4 位。数据：Yimer 等，2022。'])
save(im, 4)

# ---------- 图 5：Jena 2017 BMJ ----------
H = 640
im, dr = canvas(H, '下雨天，来看关节痛的人并没有更多', '美国 155 万名老人、1167 万次门诊')
dr.text((56, 190), '每 100 次门诊中，因关节痛或背痛就诊的次数', font=S(30), fill=INK)
for k, (lab, v, c) in enumerate([('下雨天', 6.35, TEAL), ('不下雨', 6.39, LGREY)]):
    y = 262 + k * 96
    dr.text((56, y + 8), lab, font=S(32), fill=INK)
    dr.rounded_rectangle([210, y, 210 + v * 100, y + 60], 4, fill=c)
    dr.text((226 + v * 100, y + 6), f'{v} 次', font=S(36, 'Medium'), fill=TEAL if c == TEAL else GREY)
dr.text((56, 470), '雨天反而少 0.04 次，差别小到没有实际意义。', font=S(30, 'Medium'), fill=BRICK)
note(dr, H, ['统计的是就诊，不是每天的疼痛感受。数据：Jena 等，2017。'])
save(im, 5)

# ---------- 图 6：可能的机制 ----------
items = [('冷刺激', '皮肤和组织里有感受冷的通道，参与冷痛阈值。但人体试验里，阻断它们并没有让冷痛明显减轻。', BRICK),
         ('关节本来就"敏感"', '关节炎大鼠在低气压、低温下更疼，正常大鼠没有变化。这是动物实验。', BRICK),
         ('天冷不想动', '不出门、久坐、训练停了，关节更僵，第二天起床更难受。', TEAL),
         ('记忆在挑选', '下雨又疼的那天记得牢，下雨不疼的日子很快忘了。', TEAL)]
tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
hs = [62 + len(wrap(tmp, t, S(31), W - 260)) * 50 + 34 for _, t, _ in items]
H = 200 + sum(hs) + 24 * 3 + 250
im, dr = canvas(H, '天冷时更疼，可能有这几条原因', '多为推测或间接证据，没有一条被完整证实')
y = 190
for k, ((t, body, c), h) in enumerate(zip(items, hs)):
    dr.rounded_rectangle([56, y, W - 56, y + h], 10, fill='white')
    dr.text((90, y + 20), f'0{k + 1}', font=SE(40, 'Bold'), fill=c)
    dr.text((170, y + 24), t, font=S(36, 'Medium'), fill=c)
    yy = y + 84
    for l in wrap(dr, body, S(31), W - 260): dr.text((170, yy), l, font=S(31), fill=INK); yy += 50
    y += h + 24
dr.rounded_rectangle([56, y + 10, W - 56, y + 140], 10, fill=CREAM)
dr.text((W / 2, y + 48), '更疼、更僵 ≠ 关节有了新损伤', font=S(36, 'Medium'), fill=INK, anchor='mt')
note(dr, H, ['据 Resch 2025、Sato 2004、Timmermans 2016、Redelmeier 1996 整理。'])
save(im, 6)

# ---------- 图 7：要点回顾（思维导图） ----------
br = [('有关联吗', BRICK, ['骨关节炎：天冷更疼', '多数病：没有稳定触发', '痛风例外：又热又干易发作']),
      ('哪种天气', SAND, ['潮湿、刮风、气压低', '气温、下雨本身不明显', '差天气：几率高 20% 多']),
      ('谁会敏感', TEAL, ['对气温敏感的约 1/10', '有人怕冷，也有人怕热', '"觉得有关"多于"测得出来"']),
      ('怎么办', (70, 110, 90), ['保暖、热敷让人舒服', '运动治疗不能停', '记 4～8 周日志再下结论'])]
H = 1180
im = Image.new('RGB', (W, H), BG); dr = ImageDraw.Draw(im)
cx, cy = W / 2, H / 2
pos = [(40, 40), (W / 2 + 10, 40), (40, H - 40 - 380), (W / 2 + 10, H - 40 - 380)]
bw, bh = W / 2 - 50, 380
for (t, c, its), (x, y) in zip(br, pos):
    dr.line([cx, cy, x + bw / 2, y + bh if y < cy else y], fill=c, width=5)
for (t, c, its), (x, y) in zip(br, pos):
    dr.rounded_rectangle([x, y, x + bw, y + bh], 12, fill='white', outline=c, width=4)
    dr.text((x + 28, y + 22), t, font=S(40, 'Medium'), fill=c)
    yy = y + 96
    for it in its:
        dr.ellipse([x + 28, yy + 16, x + 42, yy + 30], fill=c)
        for l in wrap(dr, it, S(32), bw - 70): dr.text((x + 54, yy), l, font=S(32), fill=INK); yy += 48
        yy += 18
dr.ellipse([cx - 170, cy - 92, cx + 170, cy + 92], fill=INK)
dr.text((cx, cy - 26), '天气与关节痛', font=SE(40, 'Bold'), fill='white', anchor='mm')
dr.text((cx, cy + 30), '能感觉，不能预报', font=S(28), fill=(240, 220, 190), anchor='mm')
save(im, 7)

# ---------- 图 8：疼痛 × 天气记录表 ----------
H = 1240
im = Image.new('RGB', (W, H), 'white'); dr = ImageDraw.Draw(im)
dr.rectangle([0, 0, W, 170], fill=TEAL)
dr.text((56, 36), '我的关节痛 × 天气记录表', font=SE(48, 'Bold'), fill='white')
dr.text((58, 110), '每天同一时间记一行，连续 4～8 周再看规律', font=S(28), fill=(210, 230, 232))
cols = [('日期', 120), ('疼痛\n0～10', 120), ('气温\n℃', 100), ('天气', 160), ('活动\n分钟', 110), ('睡眠', 110), ('备注\n晨僵、肿胀、用药', 360)]
y0, hh, rh = 200, 110, 106
dr.rectangle([0, y0, W, y0 + hh], fill=BG)
x = 0
for name, w in cols:
    ps = name.split('\n')
    dr.text((x + w / 2, y0 + (34 if len(ps) > 1 else 55)), ps[0], font=S(30, 'Medium'), fill=TEAL, anchor='mm')
    if len(ps) > 1: dr.text((x + w / 2, y0 + 78), ps[1], font=S(22), fill=GREY, anchor='mm')
    x += w
ex = ['12/15', '5', '3', '阴、风大', '20', '一般', '晨僵 15 分钟']
for r in range(8):
    y = y0 + hh + r * rh
    dr.line([0, y, W, y], fill=LGREY, width=2)
    if r == 0:
        x = 0
        for e, (_, w) in zip(ex, cols): dr.text((x + w / 2, y + rh / 2), e, font=S(28), fill=(160, 170, 174), anchor='mm'); x += w
yend = y0 + hh + 8 * rh
dr.line([0, yend, W, yend], fill=LGREY, width=2)
x = 0
for _, w in cols[:-1]:
    x += w; dr.line([x, y0, x, yend], fill=LGREY, width=2)
dr.text((56, yend + 30), '第一行是示例。关节突然红肿发热、发烧、不能负重，请及时就医。', font=S(26), fill=BRICK)
save(im, 8)
print('figs ok')
