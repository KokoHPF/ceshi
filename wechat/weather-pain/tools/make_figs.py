#!/usr/bin/env python3
"""《一降温就关节疼》推文配图：全部由编者根据原文公开数据重新绘制，不使用论文原图。
用法：python3 tools/make_figs.py <字体目录> <输出目录>"""
import sys, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FD, OUT = sys.argv[1:3]
for w in ('Regular', 'Medium', 'Bold', 'Black'):
    fm.fontManager.addfont(f'{FD}/NotoSansSC-{w}.otf')
plt.rcParams.update({'font.family': 'Noto Sans SC', 'axes.unicode_minus': False})
F = lambda s, w='Medium': ImageFont.truetype(f'{FD}/NotoSansSC-{w}.otf', int(s))

GREEN = '#2E8B57'; NAVY = '#1F3A5F'; RED = '#AB1942'; BLUE = '#3E7CB1'; ORANGE = '#E07A2E'; GREY = '#8A939E'; LIGHT = '#EEF3F8'; INK = '#222222'
SRC = '编者根据原文数据重新绘制'


def save_fig(fig, n):
    p = f'{OUT}/img{n:02d}.png'
    fig.savefig(p, dpi=200, facecolor='white'); plt.close(fig)
    im = Image.open(p).convert('RGB'); os.remove(p)
    if im.width > 1400: im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
    im.save(f'{OUT}/img{n:02d}.jpg', quality=90)


def header(fig, title, sub):
    fig.text(0.04, 0.955, title, fontsize=15.5, weight='bold', color=NAVY, va='top')
    fig.text(0.04, 0.885, sub, fontsize=10, color=GREY, va='top')


def foot(fig, t):
    fig.text(0.04, 0.025, t, fontsize=8.5, color=GREY)


# ---------- 图 1：67.2% 自觉天气敏感（EPOSA 2014） ----------
fig = plt.figure(figsize=(5.6, 4.0))
header(fig, '近 7 成骨关节炎老人觉得"天气管着膝盖"', 'EPOSA 研究：欧洲六国 712 名 65–85 岁骨关节炎患者')
ax = fig.add_axes([0.03, 0.10, 0.45, 0.72])
ax.pie([67.2, 32.8], colors=[RED, '#D9DEE4'], startangle=90, counterclock=False, wedgeprops=dict(width=0.32, edgecolor='white'))
ax.text(0, 0.08, '67.2%', ha='center', va='center', fontsize=24, weight='bold', color=RED)
ax.text(0, -0.22, '自觉天气敏感', ha='center', fontsize=10.5, color=INK)
ax2 = fig.add_axes([0.52, 0.16, 0.42, 0.56])
bars = ax2.bar(['自觉天气敏感', '不敏感'], [4.1, 3.1], color=[RED, '#B8C1CC'], width=0.55)
for b_, v in zip(bars, [4.1, 3.1]): ax2.text(b_.get_x() + b_.get_width() / 2, v + 0.1, f'{v}', ha='center', fontsize=13, weight='bold', color=INK)
ax2.set_ylim(0, 5); ax2.set_yticks([]); [ax2.spines[s].set_visible(False) for s in ('top', 'right', 'left')]
ax2.set_title('两周平均关节痛（0–10 分）', fontsize=11, color=NAVY, pad=14)
ax2.tick_params(axis='x', labelsize=10.5)
ax2.text(0.5, 4.75, 'P < 0.001', ha='center', fontsize=9.5, color=GREY)
foot(fig, '数据：Timmermans 2014。编者重绘。"自觉"≠ 被客观证实')
save_fig(fig, 1)

# ---------- 图 2：Wang 2023 Meta 分析 合并相关系数 ----------
fig = plt.figure(figsize=(5.6, 3.9))
header(fig, '2023 Meta：气温越低，骨关节炎越疼', '合并相关系数 r 及 95% CI（0 线左侧为负相关）')
ax = fig.add_axes([0.30, 0.16, 0.66, 0.62])
rows = [('气温（3 项研究）', -0.36, -0.54, -0.16, BLUE), ('气压（3 项研究）', 0.35, 0.15, 0.53, RED), ('相对湿度（5 项研究）', 0.086, -0.05, 0.22, GREY)]
for i, (k, r, lo, hi, c) in enumerate(rows):
    y = 2 - i
    ax.plot([lo, hi], [y, y], color=c, lw=3, solid_capstyle='round'); ax.plot(r, y, 's', ms=12, color=c)
    ax.text(r, y + 0.28, f'r = {r:g}  [{lo:g}, {hi:g}]', ha='center', va='bottom', fontsize=9.5, color=c)
ax.axvline(0, color='#555', lw=1, ls='--')
ax.set_yticks([2, 1, 0]); ax.set_yticklabels([r[0] for r in rows], fontsize=10.5)
ax.set_xlim(-0.7, 0.85); ax.set_ylim(-0.6, 2.6); ax.set_xlabel('相关系数 r', fontsize=10)
[ax.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; ax.tick_params(axis='y', length=0)
foot(fig, '数据：Wang 2023（定量合并仅 3–5 项研究）。编者重绘')
save_fig(fig, 2)

# ---------- 图 3：Dixon 2019 OR 森林图 ----------
fig = plt.figure(figsize=(5.6, 4.4))
header(fig, '潮湿、大风、低气压时更容易疼', '英国 2658 人手机打卡：疼痛加重的 OR（>1 更易疼）')
ax = fig.add_axes([0.33, 0.14, 0.40, 0.66])
rows = [('相对湿度 ↑10 个百分点', 1.139, 1.099, 1.181, RED, True), ('风速 ↑1 m/s', 1.020, 1.005, 1.035, RED, True),
        ('气压 ↑10 hPa', 0.962, 0.937, 0.987, BLUE, True), ('气温 ↑1 ℃', 0.996, 0.985, 1.007, GREY, False),
        ('日降雨 ↑1 mm *', 0.996, 0.989, 1.003, GREY, False)]
for i, (k, o, lo, hi, c, sig) in enumerate(rows):
    y = 4 - i
    ax.plot([lo, hi], [y, y], color=c, lw=3, solid_capstyle='round'); ax.plot(o, y, 's', ms=11, color=c)
    ax.text(1.215, y, f'{o:.3f}\n[{lo:.3f}–{hi:.3f}]' + ('' if sig else '\n不显著'), va='center', fontsize=8.5, color=c, linespacing=1.25, clip_on=False)
ax.axvline(1, color='#555', lw=1, ls='--')
ax.set_yticks(range(4, -1, -1)); ax.set_yticklabels([r[0] for r in rows], fontsize=10)
ax.set_xlim(0.92, 1.20); ax.set_xticks([0.95, 1.0, 1.1]); ax.set_xlabel('OR', fontsize=10)
[ax.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; ax.tick_params(axis='y', length=0)
foot(fig, '数据：Dixon 2019。* 降雨为补充分析。编者重绘')
save_fig(fig, 3)

# ---------- 图 4：Yimer 2022 天气敏感的个体差异 ----------
fig = plt.figure(figsize=(5.6, 4.3))
header(fig, '真正"对天气敏感"的只是少数', '6213 名慢性疼痛患者：模型判定的敏感比例（%）')
ax = fig.add_axes([0.16, 0.16, 0.80, 0.63])
cats = ['气温', '相对湿度', '风速', '气压']
a = [6.3, 2.9, 2.2, 1.6]; b_ = [4.7, 0.6, 0.6, 0.7]
la = ['越冷越疼', '越潮越疼', '风越大越疼', '气压越低越疼']; lb = ['越热越疼', '越干越疼', '风越小越疼', '气压越高越疼']
y = np.arange(4)[::-1]
ax.barh(y, a, color=RED, height=0.55); ax.barh(y, b_, left=a, color=ORANGE, height=0.55)
for yi, x1, x2, t1, t2 in zip(y, a, b_, la, lb):
    ax.text(x1 / 2, yi, f'{x1}%', ha='center', va='center', color='white', fontsize=10, weight='bold')
    ax.text(x1 + x2 + 0.3, yi, f'{t1} {x1}%\n{t2} {x2}%', va='center', fontsize=9.5, color=INK, linespacing=1.4)
ax.set_yticks(y); ax.set_yticklabels(cats, fontsize=11); ax.set_xlim(0, 26); ax.set_ylim(-0.5, 3.9); ax.set_xlabel('占全部患者的比例（%）', fontsize=10)
[ax.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; ax.tick_params(axis='y', length=0)
ax.text(25.8, 3.55, '约 89% 的人对气温不敏感', ha='right', fontsize=10.5, color=NAVY, weight='bold')
foot(fig, '数据：Yimer 2022（已校正年龄、性别、情绪、活动量等）。编者重绘')
save_fig(fig, 4)

# ---------- 图 5：Jena 2017 BMJ 雨天就诊 ----------
fig = plt.figure(figsize=(5.6, 3.6))
header(fig, '下雨天，关节痛就诊并没有更多', '155 万老人、1167 万次门诊：相关门诊占比（校正后）')
ax = fig.add_axes([0.20, 0.17, 0.74, 0.58])
vals = [6.35, 6.39]; labs = ['下雨天', '不下雨']
ax.barh([1, 0], vals, color=[BLUE, '#B8C1CC'], height=0.5)
for yi, v in zip([1, 0], vals): ax.text(v + 0.08, yi, f'{v}%', va='center', fontsize=13, weight='bold', color=INK)
ax.set_yticks([1, 0]); ax.set_yticklabels(labs, fontsize=11.5); ax.set_xlim(0, 8); ax.set_xlabel('%', fontsize=10)
[ax.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; ax.tick_params(axis='y', length=0)
ax.text(7.9, 0.5, '雨天反而低 0.04 个百分点\n差异没有临床意义', ha='right', va='center', fontsize=10, color=RED)
foot(fig, '数据：Jena 2017，BMJ（美国 Medicare）。编者重绘')
save_fig(fig, 5)


# ---------- PIL 工具 ----------
def wrap(dr, t, f, w):
    out, line = [], ''
    for ch in t:
        if ch == '\n': out.append(line); line = ''; continue
        if dr.textlength(line + ch, font=f) > w: out.append(line); line = ch
        else: line += ch
    out.append(line); return out


def box(dr, xy, fill, title, body, tc, fs=30, r=22):
    x0, y0, x1, y1 = xy
    dr.rounded_rectangle(xy, r, fill=fill)
    dr.text(((x0 + x1) / 2, y0 + 26), title, font=F(fs + 4, 'Bold'), fill=tc, anchor='mt')
    yy = y0 + 26 + fs + 26
    for ln in body:
        for l in wrap(dr, ln, F(fs - 4), x1 - x0 - 40):
            dr.text(((x0 + x1) / 2, yy), l, font=F(fs - 4), fill=INK, anchor='mt'); yy += fs + 8


# ---------- 图 6：可能机制示意（竖版，手机易读） ----------
W = 1080
cols = [('① 外周：冷刺激', '#FBE9EC', RED, '冷感受通道（TRPM8、TRPA1）参与冷痛阈值；组织温度下降，局部痛觉可能更敏感'),
        ('② 神经：敏化放大', '#E8F0F8', BLUE, '已有炎症、敏化的关节，对气压、温度变化更"放大"（大鼠实验支持）'),
        ('③ 行为：天冷少动', '#FFF1E5', ORANGE, '不出门、久坐、训练中断，关节更僵、更不舒服'),
        ('④ 认知：选择性记忆', '#EEF0F3', '#55606E', '"下雨就疼"更容易被记住，不疼的雨天被忽略；预期和情绪也会影响疼痛')]
tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
hs = [74 + 60 + len(wrap(tmp, t, F(38), W - 200)) * 56 + 26 for _, _, _, t in cols]
H = 250 + 120 + sum(hs) + 40 * len(cols) + 230 + 70
im = Image.new('RGB', (W, H), 'white'); dr = ImageDraw.Draw(im)
dr.text((50, 40), '天冷潮湿时为什么有人更疼？', font=F(54, 'Bold'), fill=NAVY)
dr.text((50, 118), '可能的 4 条路｜多为假说或间接证据，不是已证实的因果链', font=F(32), fill=GREY)
dr.rounded_rectangle([190, 190, 890, 290], 50, fill=NAVY)
dr.text((540, 240), '气温 · 湿度 · 气压变化', font=F(44, 'Bold'), fill='white', anchor='mm')
y = 340
dr.line([100, 290, 100, y + sum(hs) + 40 * len(cols)], fill='#9AA5B1', width=6)
for (t, fill, c, body), h in zip(cols, hs):
    dr.line([100, y + 50, 140, y + 50], fill='#9AA5B1', width=6)
    dr.rounded_rectangle([140, y, W - 40, y + h], 24, fill=fill)
    dr.rectangle([140, y, 152, y + h], fill=c)
    dr.text((180, y + 24), t, font=F(44, 'Bold'), fill=c)
    yy = y + 24 + 76
    for l in wrap(dr, body, F(38), W - 260): dr.text((180, yy), l, font=F(38), fill=INK); yy += 56
    y += h + 40
dr.rounded_rectangle([40, y, W - 40, y + 190], 30, fill='#FFF6D6', outline='#E3B23C', width=4)
dr.text((540, y + 60), '部分人的疼痛、僵硬感波动', font=F(46, 'Bold'), fill=INK, anchor='mm')
dr.text((540, y + 135), '≠ 新的损伤  ≠ 软骨磨损加速', font=F(42, 'Bold'), fill=RED, anchor='mm')
dr.text((50, H - 56), '编者根据 Sato 2004、Resch 2025、Timmermans 2016、Redelmeier 1996 整理绘制', font=F(26), fill=GREY)
im.save(f'{OUT}/img06.jpg', quality=90)

# ---------- 图 7：全文思维导图（竖版树状） ----------
W = 1080
branches = [
    ('天气会影响疼痛吗？', RED, ['2023 Meta：骨关节炎越冷越疼', '2024 Meta：多数病无稳定"触发"', '痛风例外：又热又干更易发作']),
    ('哪种天气最"可疑"？', ORANGE, ['潮湿、大风、低气压', '气温、降雨本身不显著', '效应很小：最坏组合约 +20%']),
    ('为什么因人而异？', BLUE, ['对气温敏感的约 1/10', '有人怕冷，也有人怕热', '自觉敏感 ≠ 统计上敏感']),
    ('那该怎么办？', GREEN, ['保暖、热敷：舒服，但只是辅助', '运动治疗是核心：天冷别停练', '记 4–8 周日志再下结论']),
]
bh = 74 + 3 * 60 + 40
H = 330 + len(branches) * (bh + 40) + 60
im = Image.new('RGB', (W, H), '#FAFBFC'); dr = ImageDraw.Draw(im)
dr.text((W / 2, 40), '一张图看懂：天气与关节疼痛', font=F(54, 'Bold'), fill=NAVY, anchor='mt')
dr.rounded_rectangle([90, 130, W - 90, 290], 80, fill=NAVY)
dr.text((W / 2, 180), '关节能预报天气吗？', font=F(50, 'Bold'), fill='white', anchor='mm')
dr.text((W / 2, 246), '能"感觉到"，不能"预报"', font=F(40, 'Bold'), fill='#FFD966', anchor='mm')
y = 330; x0 = 150
dr.line([x0 - 60, 290, x0 - 60, y + (len(branches) - 1) * (bh + 40) + 37], fill='#B8C1CC', width=8)
for t, c, items in branches:
    dr.line([x0 - 60, y + 37, x0, y + 37], fill=c, width=8)
    dr.rounded_rectangle([x0, y, W - 40, y + bh], 24, fill='white', outline=c, width=5)
    dr.rounded_rectangle([x0, y, W - 40, y + 74], 24, fill=c); dr.rectangle([x0, y + 40, W - 40, y + 74], fill=c)
    dr.text((x0 + 30, y + 37), t, font=F(42, 'Bold'), fill='white', anchor='lm')
    yy = y + 100
    for it in items:
        dr.ellipse([x0 + 32, yy + 16, x0 + 50, yy + 34], fill=c)
        dr.text((x0 + 70, yy), it, font=F(38), fill=INK); yy += 60
    y += bh + 40
dr.text((W / 2, H - 40), '编者根据文中文献整理绘制', font=F(28), fill=GREY, anchor='mm')
im.save(f'{OUT}/img07.jpg', quality=90)

# ---------- 图 8：疼痛-天气观察日志（可保存打印） ----------
W, H = 1400, 1180
im = Image.new('RGB', (W, H), 'white'); dr = ImageDraw.Draw(im)
dr.rectangle([0, 0, W, 150], fill=NAVY)
dr.text((50, 40), '我的关节疼痛 × 天气观察日志', font=F(46, 'Bold'), fill='white')
dr.text((52, 104), '每天固定时间记录，坚持 4–8 周再看规律｜长按保存，可打印', font=F(26), fill='#CFE0F0')
cols = ['日期', '疼痛\n0–10分', '气温\n℃', '天气\n晴/阴/雨/风', '活动量\n分钟', '睡眠\n好/中/差', '其他\n晨僵、肿胀、用药']
ws = [150, 150, 130, 220, 150, 170, 430]
x0, y0, rh = 0, 190, 112
dr.rectangle([0, y0, W, y0 + 120], fill=LIGHT)
x = 0
for c, w in zip(cols, ws):
    for k, l in enumerate(c.split('\n')):
        dr.text((x + w / 2, y0 + 38 + k * 44), l, font=F(30 if k == 0 else 22, 'Bold' if k == 0 else 'Regular'), fill=NAVY if k == 0 else GREY, anchor='mm')
    x += w
for r in range(7):
    yy = y0 + 120 + r * rh
    dr.line([0, yy, W, yy], fill='#D5DCE3', width=2)
    if r == 0:
        ex = ['例：12/15', '5', '3', '阴、大风', '20', '中', '晨僵 15 分钟']
        x = 0
        for e, w in zip(ex, ws): dr.text((x + w / 2, yy + rh / 2), e, font=F(28), fill='#9AA5B1', anchor='mm'); x += w
x = 0
for w in ws[:-1]:
    x += w; dr.line([x, y0, x, y0 + 120 + 7 * rh], fill='#D5DCE3', width=2)
dr.line([0, y0 + 120 + 7 * rh, W, y0 + 120 + 7 * rh], fill='#D5DCE3', width=2)
dr.text((50, H - 58), '这是自我观察工具，不是诊断量表；出现红肿热痛、发热、无法负重请及时就医', font=F(24), fill=RED)
im.save(f'{OUT}/img08.jpg', quality=90)

# ---------- 封面 900×383（按 2 倍尺寸绘制） ----------
W, H = 1800, 766
im = Image.new('RGB', (W, H), '#1B2F4B'); dr = ImageDraw.Draw(im)
for i in range(H):
    t = i / H; c = tuple(int(a + (b - a) * t) for a, b in zip((27, 47, 75), (52, 90, 130)))
    dr.line([0, i, W, i], fill=c)
# 雨滴
rng = np.random.default_rng(3)
for _ in range(140):
    x, y = rng.uniform(980, 1800), rng.uniform(220, 766)
    dr.line([x, y, x - 10, y + 34], fill=(150, 190, 225), width=3)
# 云
cl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(cl)
for (x, y, r) in [(1250, 200, 120), (1380, 150, 150), (1530, 200, 120), (1640, 240, 90), (1150, 250, 85)]:
    dc.ellipse([x - r, y - r, x + r, y + r], fill=(220, 228, 238, 255))
dc.rectangle([1150, 240, 1640, 330], fill=(220, 228, 238, 255))
cl = cl.filter(ImageFilter.GaussianBlur(2)); im.paste(cl, (0, 0), cl)
# 温度计
dr.rounded_rectangle([1000, 300, 1060, 620], 30, fill='white')
dr.ellipse([975, 580, 1085, 690], fill=(200, 40, 60)); dr.rounded_rectangle([1018, 470, 1042, 640], 12, fill=(200, 40, 60))
for k in range(6): dr.line([1062, 330 + k * 45, 1085, 330 + k * 45], fill='white', width=4)
dr.text((1100, 440), '↓', font=F(120, 'Black'), fill=(120, 200, 255))
# 膝关节"闪痛"
dr.ellipse([1460, 450, 1640, 630], outline=(235, 90, 90), width=10)
for a in range(0, 360, 45):
    rad = np.radians(a); x1, y1 = 1550 + 110 * np.cos(rad), 540 + 110 * np.sin(rad); x2, y2 = 1550 + 160 * np.cos(rad), 540 + 160 * np.sin(rad)
    dr.line([x1, y1, x2, y2], fill=(235, 90, 90), width=9)
dr.text((1550, 540), '疼', font=F(80, 'Black'), fill=(255, 120, 120), anchor='mm')
dr.text((90, 120), '一降温就关节疼', font=F(118, 'Black'), fill='white')
dr.text((90, 290), '关节真的能', font=F(96, 'Black'), fill='white')
dr.text((90, 410), '预报天气吗？', font=F(96, 'Black'), fill=(255, 215, 90))
dr.rounded_rectangle([90, 580, 880, 660], 40, fill=(171, 25, 66))
dr.text((485, 620), '十余项研究 · 循证解读', font=F(44, 'Bold'), fill='white', anchor='mm')
im.save(f'{OUT}/cover.jpg', quality=92)
print('ok')
