#!/usr/bin/env python3
"""Recommendations for use of extracorporeal shockwave therapy in sports medicine: an international modified Delphi study
（Rhim HC 等，Br J Sports Med 2025;59:1287-1301）解读 → 3:4 图文卡片（cardkit 早期版式）。
照片均为 CC BY 文献插图，图表为编者据原文数字重绘。
用法：python3 build_cards.py <work 目录> <字体目录> <输出目录>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'skills', 'paper-to-xhs-cards', 'scripts'))
from PIL import Image, ImageFilter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch
from cardkit import Deck
WORK, FONTS, OUT = sys.argv[1:4]
font_manager.fontManager.addfont(os.path.join(FONTS, 'NotoSansSC-Regular.otf'))
font_manager.fontManager.addfont(os.path.join(FONTS, 'NotoSansSC-Bold.otf'))
plt.rcParams['font.family'] = 'Noto Sans SC'
O = lambda x: Image.open(os.path.join(WORK, x)).convert('RGB')
sharp = lambda im, k=2: im.resize((im.width * k, im.height * k), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.4, 70, 2))
NAVY, TEAL, YEL, ACC, GREY = '#16324f', '#1d8a8a', '#c99a1e', '#e8603c', '#9aa8b5'

heel = sharp(O('PMC12052111.1_pone.0322397.g002.jpg').crop((0, 22, 300, 463)))
ank = O('PMC10143927.1_jcm-12-02966-g001.jpg').crop((0, 0, 764, 370))
ank_mid = sharp(ank.crop((254, 0, 508, 370)))
ank = sharp(ank)
knee = O('PMC9321712.1_PMRJ-14-611-g001.jpg')
knee_r = sharp(knee.crop((knee.width // 2 + 4, 0, knee.width, knee.height)))
knee = sharp(knee)
us = sharp(O('PMC12654180.1_life-15-01741-g001.jpg'))
CR_KNEE = 'PM R 2022;14:611 · CC BY'
CR_ANK = 'J Clin Med 2023;12:2966 · CC BY'


def fig2img(fig, dpi=200):
    import io
    b = io.BytesIO(); fig.savefig(b, format='png', dpi=dpi, facecolor='white'); plt.close(fig); b.seek(0)
    return Image.open(b).convert('RGB')


def clean(ax):
    for s in ('top', 'right', 'left'):
        ax.spines[s].set_visible(False)
    ax.tick_params(left=False)


def hbars(names, vals, figsize, fs=17, thr=75, color_fn=None):
    fig, ax = plt.subplots(figsize=figsize)
    y = list(range(len(names)))[::-1]
    cols = [color_fn(v) if color_fn else (TEAL if v >= thr else GREY) for v in vals]
    ax.barh(y, vals, color=cols, height=0.68)
    for yy, v in zip(y, vals):
        ax.text(v + 1.2, yy, f'{v:g}', va='center', fontsize=fs - 2, color=NAVY)
    ax.set_yticks(y); ax.set_yticklabels(names, fontsize=fs, color=NAVY)
    ax.axvline(thr, color=ACC, ls='--', lw=1.6)
    ax.set_xlim(0, 112); ax.set_xticks([])
    clean(ax); ax.spines['bottom'].set_visible(False)
    fig.tight_layout()
    return fig, ax


d = Deck(series='冲击波共识', source='Br J Sports Med 2025;59:1287',
         theme={'cover_tag': '指南干货', 'account': '骨科康复小黄'}, fonts_dir=FONTS)
d.cover(['运动医学冲击波', '国际专家共识解读'], kicker='BJSM 2025 · 13 国 41 位专家 · 改良德尔菲法',
        subtitle='用在哪、怎么打、打几次、前后要注意什么',
        photos=[(heel, '足跟冲击波'), (knee_r, '膝部冲击波'), (ank_mid, '踝部冲击波')],
        banner='读文献笔记 · 仅供交流参考，如有侵权请联系删除')

d.text('先说结论', '118 条陈述，69 条达成共识（58.5%）', [
    ('box', '叫法要分清', '**聚焦式**才产生真正的冲击波，叫 ESWT；发散式应叫**径向压力波**。能量分低 / 中 / 高三档', 'navy'),
    ('box', '适用范围', '多种**肌腱病、足底筋膜病、低级别部分撕裂**，以及骨应力损伤、延迟愈合 / 骨不连、籽骨炎、胫骨内侧应力综合征', 'teal'),
    ('box', '怎么做', '不用局麻，按压痛点定位，**间隔 1~2 周、共 3~5 次**；肌腱用低中能量，骨用高能量聚焦式', 'yellow'),
    ('box', '前后注意', '疗程中避免**非甾体抗炎药**和氟喹诺酮类；肌腱、筋膜病打完**不限活动度、不限负重**', 'accent')])

fig, ax = plt.subplots(figsize=(7.2, 4.3))
rd = ['第 1 轮', '第 2 轮', '第 3 轮']; cnt = [46, 16, 7]
ax.bar(rd, cnt, color=[TEAL, '#4aa3a3', '#8cc5c5'], width=0.58)
for i, v in enumerate(cnt):
    ax.text(i, v + 1.2, f'{v} 条', ha='center', fontsize=20, color=NAVY, fontweight='bold')
ax.set_ylim(0, 56); ax.set_yticks([]); ax.tick_params(axis='x', labelsize=19, colors=NAVY, length=0)
clean(ax)
fig.tight_layout()
d.chart('这份共识怎么来的', '每轮新增达成共识的条目 · 编者据原文重绘', fig, [
    ('box', '专家组', '据 Meta 分析和随机对照研究作者打分 + 国际冲击波学会成员 + 滚雪球邀请；共邀 93 人，**41 人完成全部三轮**，平均冲击波临床经验 11.5 年', 'navy'),
    ('box', '规则', '匿名问卷，**≥75% 同意（或反对）**算达成共识；49 条未达成，其中 17 条是骨病的执行细节', 'teal')])

d.figure('聚焦式 vs 径向压力波', f'发散式冲击波用于膝部 · {CR_KNEE}', knee, None, [
    ('box', '聚焦式（ESWT）', '能量汇聚到焦点，**穿透更深**，产生真正的高振幅冲击波', 'navy'),
    ('box', '径向压力波', '能量向四周扩散，主要作用于**浅表结构**，不产生高振幅冲击波（80.5% 同意改叫此名）', 'teal'),
    ('box', '写报告时', '别笼统写“ESWT”，要写清用的是**聚焦式还是径向式**，以及能量档位', 'yellow')], max_h=330)

fig, ax = plt.subplots(figsize=(7.2, 3.6))
lv = [('低', '<0.10', '#7d93a8', 1.4), ('中', '0.10~0.28', TEAL, 2.4), ('高', '≥0.29', ACC, 3.4)]
for i, (k, v, c, h) in enumerate(lv):
    ax.add_patch(FancyBboxPatch((i * 3.33 + 0.2, 0), 2.9, h, boxstyle='round,pad=0,rounding_size=0.12', fc=c, ec='none'))
    ax.text(i * 3.33 + 1.65, h / 2, k, ha='center', va='center', fontsize=34, color='white', fontweight='bold')
    ax.text(i * 3.33 + 1.65, h + 0.3, v, ha='center', fontsize=21, color=NAVY, fontweight='bold')
ax.set_xlim(0, 10); ax.set_ylim(0, 4.4); ax.axis('off')
fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
d.chart('能量分三档', '能流密度（mJ/mm²）· 78% 同意 · 编者重绘', fig, [
    ('box', '来源', '沿用早期兔跟腱剂量研究的分档，人体研究也提示低中能量有利于软组织修复', 'navy'),
    ('box', '对应用途', '肌腱、筋膜病 → **低中能量**（78% 同意）；骨与关节病 → **高能量**（79.5% 同意）', 'teal'),
    ('box', '另一条共识', '不建议再用“高能 / 低能冲击波”区分聚焦式和径向式（88.1% 同意）', 'yellow')])

ind = [('足底筋膜病', 100), ('止点性跟腱病', 100), ('近端腘绳肌腱病', 100), ('肘外侧伸肌腱病', 100),
       ('髌腱病', 97.4), ('肘内侧肌腱病', 97.4), ('臀中 / 小肌腱病', 97.1), ('钙化性肩袖肌腱病', 97.1),
       ('中段跟腱病', 95.2), ('远端腘绳肌腱病', 91.9), ('大转子疼痛综合征', 91.2), ('非钙化性肩袖肌腱病', 76.5), ('膝骨关节炎', 68.6)]
fig, ax = hbars([a for a, b in ind], [b for a, b in ind], (7.4, 6.2), fs=17)
d.chart('肌腱与筋膜：推荐用', '专家“推荐”比例（%）· 红虚线 = 75% 共识线 · 编者重绘', fig, [
    ('box', '全票推荐', '足底筋膜病、止点性跟腱病、近端腘绳肌腱病、肘外侧伸肌腱病；膝骨关节炎仅 68.6%，**未达成共识**', 'teal')])

bone = [('延迟愈合（>3 月）', 92.3), ('骨不连（>6 月）', 92.3), ('胫骨内侧应力综合征', 92.3),
        ('骨应力损伤', 87.2), ('籽骨炎', 86.8)]
fig, ax = hbars([a for a, b in bone], [b for a, b in bone], (7.2, 3.4), fs=18)
d.chart('骨的问题：也推荐', '专家“推荐”比例（%）· 红虚线 = 75% · 编者重绘', fig, [
    ('box', '共识', '骨应力损伤、延迟愈合与骨不连、籽骨炎、胫骨内侧应力综合征都达到推荐共识', 'teal'),
    ('box', '但要看清', '骨病的研究证据比肌腱病少；本共识把冲击波定位为**辅助手段**，是综合方案的一部分，不是替代', 'yellow')])

fig, ax = plt.subplots(figsize=(7.4, 4.6))
grp = ['低级别\n部分撕裂', '高级别\n部分撕裂', '慢性\n全层撕裂']
rad = [87.8, 34.1, 17]; foc = [76.9, 45, 25]
x = range(3)
ax.bar([i - 0.2 for i in x], foc, 0.38, color=NAVY, label='聚焦式')
ax.bar([i + 0.2 for i in x], rad, 0.38, color=TEAL, label='径向压力波')
for i in x:
    ax.text(i - 0.2, foc[i] + 2, f'{foc[i]:g}', ha='center', fontsize=16, color=NAVY)
    ax.text(i + 0.2, rad[i] + 2, f'{rad[i]:g}', ha='center', fontsize=16, color=TEAL)
ax.axhline(75, color=ACC, ls='--', lw=1.6)
ax.set_xticks(list(x)); ax.set_xticklabels(grp, fontsize=17, color=NAVY)
ax.set_ylim(0, 105); ax.set_yticks([]); clean(ax); ax.tick_params(axis='x', length=0)
ax.legend(fontsize=16, frameon=False, loc='upper right')
fig.tight_layout()
d.chart('肌腱撕裂：看程度', '“推荐”比例（%）· 红虚线 = 75% · 编者重绘', fig, [
    ('box', '低级别部分撕裂', '两种都达成推荐共识，径向式（87.8%）略高于聚焦式（76.9%）', 'teal'),
    ('box', '高级别 / 全层撕裂', '**未达成**推荐，但也没被列为禁忌，需个体化判断', 'yellow')])

d.text('肌腱、筋膜：怎么打', '表中同意率均 ≥75%', [
    ('box', '不用局麻', '**全票**同意；按患者指认的痛点定位（临床定位），不必影像引导（76.2%）', 'navy'),
    ('box', '能量爬坡', '从患者轻松耐受的低档起步，逐步加到目标能量（92.9%）；过程中疼痛 **VAS 不超过 6 分**', 'teal'),
    ('box', '频次', '每次间隔 **1~2 周**（92.9%），一般 **3~5 次**（83.3%）；有条件可聚焦式 + 径向式联用（75.7%）', 'yellow'),
    ('box', '配合运动训练', '冲击波联合运动训练获益更大（**92.7%**）；联合富血小板血浆未达成共识（52.5%）', 'accent')])

fig, ax = plt.subplots(figsize=(7.4, 4.4))
lab = ['1000', '1500', '2000', '2500', '3000', '>3000']
f_t = [5.1, 10.3, 69.2, 7.7, 7.7, 0]; r_t = [2.5, 5, 47.5, 7.5, 20, 10]
x = range(6)
ax.bar([i - 0.2 for i in x], f_t, 0.38, color=NAVY, label='聚焦式')
ax.bar([i + 0.2 for i in x], r_t, 0.38, color=TEAL, label='径向压力波')
for i in x:
    if f_t[i] > 15: ax.text(i - 0.2, f_t[i] + 1.5, f'{f_t[i]:g}%', ha='center', fontsize=16, color=NAVY)
    if r_t[i] > 15: ax.text(i + 0.32, r_t[i] + 1.5, f'{r_t[i]:g}%', ha='center', fontsize=16, color=TEAL)
ax.set_xticks(list(x)); ax.set_xticklabels(lab, fontsize=16, color=NAVY)
ax.set_ylim(0, 80); ax.set_yticks([]); clean(ax); ax.tick_params(axis='x', length=0)
ax.legend(fontsize=16, frameon=False)
fig.tight_layout()
d.chart('每个部位打多少下', '肌腱单个部位冲击次数，专家选择比例 · 编者重绘', fig, [
    ('box', '2000 次是主流', '聚焦式 69.2%、径向式 47.5% 选 2000 次，但都**未达到** 75% 共识线', 'navy'),
    ('box', '起效与维持', '专家估计中位 **6 周**感到明显获益，效果至少维持约 **10 个月**', 'teal')])

d.text('骨病：怎么打', '与肌腱病不同的地方', [
    ('box', '用聚焦式 + 高能量', '聚焦探头（87.2%）、**≥0.29 mJ/mm²**（79.5%）；64.9% 专家不会用径向式打骨', 'navy'),
    ('box', '次数', '至少 **3~4 次**（83.4%）；不用局麻（89.5%），能量从低档慢慢加；疼痛 **VAS 不超过 7 分**', 'teal'),
    ('box', '联合方案', '联合运动训练（92.3%）、联合富血小板血浆（80.6%）都被认为获益更大', 'yellow'),
    ('box', '被否掉的做法', '全麻下单次高能聚焦冲击：**75% 反对**。早年设备大、在术间进行，已不符合现在的门诊模式', 'accent')])

fig, ax = plt.subplots(figsize=(7.4, 4.6))
grp = ['急性\n外伤骨折', '急性\n骨应力损伤', '外伤后\n延迟愈合', '应力损伤后\n延迟愈合']
ct = [6, 8, 8, 8]; mr = [8.5, 9, 12, 12]
x = range(4)
ax.bar([i - 0.2 for i in x], ct, 0.38, color=NAVY, label='CT')
ax.bar([i + 0.2 for i in x], mr, 0.38, color=YEL, label='MRI')
for i in x:
    ax.text(i - 0.2, ct[i] + 0.3, f'{ct[i]:g}', ha='center', fontsize=17, color=NAVY)
    ax.text(i + 0.2, mr[i] + 0.3, f'{mr[i]:g}', ha='center', fontsize=17, color='#9a7412')
ax.set_xticks(list(x)); ax.set_xticklabels(grp, fontsize=15.5, color=NAVY)
ax.set_ylim(0, 14.5); ax.set_yticks([]); clean(ax); ax.tick_params(axis='x', length=0)
ax.legend(fontsize=16, frameon=False, loc='upper left')
fig.tight_layout()
d.chart('骨病多久能看到愈合', '冲击波开始后影像显示愈合的周数（专家中位数）· 编者重绘', fig, [
    ('box', '随访影像选什么', '外周急性外伤骨折多选 **X 线**（65.9%）；急性骨应力损伤多选 **MRI**（48.8%）；延迟愈合 / 骨不连多选 **CT**（54%~56%）', 'navy'),
    ('box', '注意', '这些都**未达成共识**，只是专家意见的分布', 'grey')])

d.text('用药怎么配合', '疗程前后的药物', [
    ('box', '非甾体抗炎药', '整个疗程中**避免使用**（78.6%）：可能干扰组织重塑所需的正常炎症反应。疗程前停 1 周（58.5%）、结束后再停 2~6 周（53.7%）属多数意见，未达共识', 'navy'),
    ('box', '疼痛怎么办', '可用**对乙酰氨基酚**等非 NSAID 药物（95.2%）', 'teal'),
    ('box', '氟喹诺酮类', '疗程中**避免使用**（77.8%），以降低肌腱断裂风险', 'accent'),
    ('box', '未达共识', '小剂量阿司匹林是否要停（56.1% 认为不用停）、抗凝药期间能否做、局部冰敷要不要避免', 'grey')])

d.text('打完能不能动', '在赛季中的运动员也适用', [
    ('box', '肌腱、筋膜病', '**不需要限制关节活动度**（95.2%），**不需要负重保护**（78.6%）', 'teal'),
    ('box', '低级别部分撕裂', '同样不需要负重保护（85%）', 'navy'),
    ('box', '径向式打肌腱', '除该伤病本身的常规要求外，**无需额外限制活动**（77.5%）', 'yellow'),
    ('box', '尚无共识', '聚焦式打肌腱、任何方式打骨之后要不要限活动；高级别撕裂打完要不要负重保护（50% 认为需要）', 'grey')])

items = ['冲击区有活动性肿瘤', '冲击区有肺 / 肋骨', '起搏器等植入电子设备', '局部活动性感染', '全身活动性感染',
         '冲击区有骨骺板', '妊娠（远离腹部）', '冲击区有大神经']
foc_c = [100, 58.5, 63.4, 68.3, 63.4, 48.8, 46.3, 19.5]; rad_c = [97.6, 29.8, 56.1, 73.2, 58.5, 29.3, 36.6, 19.5]
fig, ax = plt.subplots(figsize=(7.4, 4.2))
y = list(range(len(items)))[::-1]
ax.barh([v + 0.2 for v in y], foc_c, 0.38, color=NAVY, label='聚焦式')
ax.barh([v - 0.2 for v in y], rad_c, 0.38, color=TEAL, label='径向压力波')
for yy, a, b in zip(y, foc_c, rad_c):
    ax.text(a + 1, yy + 0.2, f'{a:g}', va='center', fontsize=13, color=NAVY)
    ax.text(b + 1, yy - 0.2, f'{b:g}', va='center', fontsize=13, color=TEAL)
ax.set_yticks(y); ax.set_yticklabels(items, fontsize=16, color=NAVY)
ax.axvline(75, color=ACC, ls='--', lw=1.6)
ax.set_xlim(0, 112); ax.set_xticks([]); clean(ax); ax.spines['bottom'].set_visible(False)
ax.legend(fontsize=15, frameon=False, loc='lower right')
fig.tight_layout()
d.chart('哪些情况不能打', '认为属于“绝对禁忌”的专家比例（%）· 编者重绘', fig, [
    ('box', '达成共识', '冲击区**活动性恶性肿瘤**是绝对禁忌；聚焦式不打**肺**所在区域（77.8%）', 'accent'),
    ('box', '其余', '感染、起搏器、骨骺、妊娠等，“绝对 / 相对禁忌”看法不一', 'grey')])

se = ['冲击部位疼痛', '皮肤红斑', '皮肤瘀斑', '浅表水肿', '神经刺激感', '血肿', '头部不适']
rs = [100, 95.1, 92.7, 75.6, 65.9, 68.3, 22]; fs_ = [97.6, 85.4, 78, 68.3, 70.7, 61, 24.4]
fig, ax = plt.subplots(figsize=(7.4, 4.3))
y = list(range(len(se)))[::-1]
ax.barh([v + 0.2 for v in y], fs_, 0.38, color=NAVY, label='聚焦式')
ax.barh([v - 0.2 for v in y], rs, 0.38, color=TEAL, label='径向压力波')
for yy, a, b in zip(y, fs_, rs):
    ax.text(a + 1, yy + 0.2, f'{a:g}', va='center', fontsize=13, color=NAVY)
    ax.text(b + 1, yy - 0.2, f'{b:g}', va='center', fontsize=13, color=TEAL)
ax.set_yticks(y); ax.set_yticklabels(se, fontsize=17, color=NAVY)
ax.axvline(75, color=ACC, ls='--', lw=1.6)
ax.set_xlim(0, 112); ax.set_xticks([]); clean(ax); ax.spines['bottom'].set_visible(False)
ax.legend(fontsize=15, frameon=False, loc='lower right')
fig.tight_layout()
d.chart('可能的不良反应', '专家勾选比例（%）· 编者重绘', fig, [
    ('box', '常见', '冲击部位疼痛、皮肤红斑、瘀斑达成共识；两种方式导致肌腱断裂的风险都**很低**（82.5%~85.7%）', 'teal'),
    ('box', '少见但要知道', '高能聚焦式致气胸、肌腱断裂、骨折、肱骨头缺血性改变等，文献中偶有报道', 'accent')])

d.text('局限与待定问题', '读的时候心里有数', [
    ('box', '专家意见 ≠ 证据', '专家组都是冲击波常用者，存在偏倚；部分推荐（如止点性跟腱病、髌腱病）与现有系统评价结论并不一致', 'navy'),
    ('box', '骨病细节空白', '骨病的定位方式、间隔、影像随访等 17 条未达共识，需要更多研究', 'yellow'),
    ('box', '类固醇注射后多久能打', '局部皮质类固醇注射后 6 周是多数意见（55%~60%），未达共识', 'grey'),
    ('box', '代表性', '美国专家占 65.9%，男性占 80.5%，也未纳入患者代表', 'grey')])

d.text('一页带走', '据原文整理', [
    ('steps', [('1', '分清**聚焦式**和**径向压力波**，写明能量档位'),
               ('2', '肌腱、筋膜病：低中能量，按压痛点打，不用局麻'),
               ('3', '骨病：聚焦式 + 高能量，至少 3~4 次'),
               ('4', '间隔 1~2 周，共 3~5 次；配合运动训练'),
               ('5', '疗程中避开非甾体抗炎药和氟喹诺酮类'),
               ('6', '肌腱打完不限活动；冲击区有肿瘤不打')]),
    ('box', '说明', '据 Rhim HC, et al. Br J Sports Med 2025;59:1287-1301 整理；照片为 CC BY 文献插图，图表为编者重绘；原文版权归 BMJ，仅供交流参考，如有侵权请联系删除。具体方案请遵医嘱', 'grey')])
d.save(OUT)
