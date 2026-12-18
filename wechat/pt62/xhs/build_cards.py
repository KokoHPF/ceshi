#!/usr/bin/env python3
"""《军事训练相关肌肉骨骼损伤体外冲击波疗法临床应用指南（2026 年版）》解读 → 3:4 图文卡片（cardkit 早期版式）。
武警医学 2026;37(11):921-932。照片均为 CC BY 文献插图，图表为编者据原文数字重绘。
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

heel = sharp(O('PMC12052111.1_pone.0322397.g002.jpg').crop((0, 22, 300, 463)))
ank = O('PMC10143927.1_jcm-12-02966-g001.jpg').crop((0, 0, 764, 370))
ank_mid = sharp(ank.crop((254, 0, 508, 370)))
ank = sharp(ank)
knee = O('PMC9321712.1_PMRJ-14-611-g001.jpg')
knee_r = sharp(knee.crop((knee.width // 2 + 4, 0, knee.width, knee.height)))
knee = sharp(knee)
us = sharp(O('PMC12654180.1_life-15-01741-g001.jpg'))
olt = O('PMC12653189.1_jcm-14-07917-g001.jpg').crop((0, 0, 737, 300))
olt = sharp(olt)
CR_HEEL = 'PLoS One 2025;20:e0322397 · CC BY'
CR_ANK = 'J Clin Med 2023;12:2966 · CC BY'
CR_KNEE = 'PM R 2022;14:611 · CC BY'
CR_US = 'Life 2025;15:1741 · CC BY'
CR_OLT = 'J Clin Med 2025;14:7917 · CC BY'

d = Deck(series='冲击波疗法', source='武警医学 2026;37(11):921',
         theme={'cover_tag': '指南干货', 'account': '骨科康复小黄'}, fonts_dir=FONTS)
d.cover(['训练伤冲击波疗法', '临床应用指南解读'], kicker='武警医学 2026 · 冲击波医学专委会等',
        subtitle='8 种常见训练伤：靶点怎么找、能量怎么设、做几次、谁不能做',
        photos=[(heel, '足跟发散式冲击波'), (knee_r, '膝部冲击波'), (ank_mid, '踝部冲击波')],
        banner='读指南笔记 · 仅供交流参考，如有侵权请联系删除')

d.text('先说结论', '8 种训练相关肌骨损伤，分层推荐', [
    ('box', 'A 级推荐（证据 1a）', '**足底筋膜炎、肱骨外上髁炎、跟腱病**：随机对照和 Meta 分析证据充分', 'teal'),
    ('box', 'B 级推荐', '髌腱病、髂胫束摩擦综合征、内侧胫骨应力综合征、骨应力性损伤、距骨骨软骨损伤：证据有限，多作**辅助或可选**手段', 'yellow'),
    ('box', '常见疗程', '多数病种 **1 次 / 周，共 3~5 次**；骨应力性损伤和距骨病损隔天或更密集', 'navy'),
    ('box', '这三类不做', '**凝血功能障碍、冲击区恶性肿瘤、急性感染**', 'accent')])

fig, ax = plt.subplots(figsize=(7.2, 5.4))
dz = ['足底筋膜炎', '肱骨外上髁炎', '跟腱病', '髂胫束摩擦综合征', '髌腱病', '内侧胫骨应力综合征', '骨应力性损伤', '距骨骨软骨损伤']
lv = ['1a', '1a', '1a', '2a', '2b', '2b', '2b', '2b']
for i, (n, l) in enumerate(zip(dz, lv)):
    y = 7 - i; a = l == '1a'
    ax.add_patch(FancyBboxPatch((0, y - 0.38), 10, 0.76, boxstyle='round,pad=0,rounding_size=0.15', fc='#1d8a8a' if a else '#f2e3b3', ec='none'))
    ax.text(0.35, y, n, va='center', fontsize=21, color='white' if a else '#16324f', fontweight='bold')
    ax.text(7.6, y, f'证据 {l}', va='center', fontsize=16, color='white' if a else '#16324f')
    ax.text(9.6, y, 'A' if a else 'B', va='center', ha='right', fontsize=24, fontweight='bold', color='white' if a else '#c47f00')
ax.set_xlim(0, 10); ax.set_ylim(-0.6, 7.6); ax.axis('off')
fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
d.chart('8 个病种一图看', '证据等级与推荐等级（OCEBM）· 编者重绘', fig, [
    ('box', '怎么读', 'A：证据 1 级，推荐；B：证据 2~3 级，可推荐。B 级多是样本小、异质性大，并非无效', 'navy')])

d.text('冲击波为什么有用', '机械、空化、热三种效应', [
    ('box', '作用', '促进组织修复与重塑、改善局部微循环、诱导血管新生、调节炎症、缓解疼痛', 'teal'),
    ('box', '对慢性劳损', '松解粘连、改善组织滑动，对**钙化灶和异常瘢痕**有重塑作用', 'navy'),
    ('box', '定位', '属于综合方案的一部分，**不替代**负荷管理和标准功能训练', 'yellow'),
    ('box', '效果有限的情况', '急性炎症、结构性断裂、关节不稳、部分神经源性疼痛', 'accent')])

d.figure('聚焦式 vs 发散式', f'发散式冲击波用于膝部 · {CR_KNEE}', knee, None, [
    ('box', '聚焦式', '经反射体把能量汇聚到焦域，**穿透深**，适合骨和深部病变；分液电、电磁、压电三类；剂量看**能流密度**', 'navy'),
    ('box', '发散式（放散式）', '气压弹道原理，能量径向扩散、**无焦点**，适合软组织；剂量看压力、频率和冲击次数', 'teal'),
    ('box', '选择原则', '“疾病 — 波源 — 耐受”三位一体，动态调整', 'yellow')], max_h=330)

fig, ax = plt.subplots(figsize=(7.2, 3.7))
lv2 = [('低', '<0.08', '软组织损伤', '#7d93a8'), ('中', '0.08~0.14', '炎症修复', '#1d8a8a'),
       ('中高', '0.14~0.28', '骨软骨疾病', '#c99a1e'), ('高', '>0.28', '骨不连', '#e8603c')]
for i, (k, v, u, c) in enumerate(lv2):
    h = 1.2 + i * 0.9
    ax.add_patch(FancyBboxPatch((i * 2.5 + 0.15, 0), 2.2, h, boxstyle='round,pad=0,rounding_size=0.12', fc=c, ec='none'))
    ax.text(i * 2.5 + 1.25, h - 0.42, k, ha='center', fontsize=22, color='white', fontweight='bold')
    ax.text(i * 2.5 + 1.25, h + 0.25, v, ha='center', fontsize=17, color='#16324f', fontweight='bold')
    ax.text(i * 2.5 + 1.25, 0.3, u, ha='center', fontsize=15, color='white')
ax.set_xlim(0, 10); ax.set_ylim(0, 4.9); ax.axis('off')
fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
d.chart('参数怎么看', '聚焦式能流密度分级（mJ/mm²）· 编者重绘', fig, [
    ('box', '发散式压力', '常用 **1.5~4.0 bar**，软组织多设 2.0~3.5 bar（1 MPa = 10 bar）', 'navy'),
    ('box', '频率', '发散式浅表病变 **8~15 Hz**；聚焦式肌腱病 4~10 Hz；深部骨病 **1~6 Hz**，减少表层损伤', 'teal'),
    ('box', '剂量', '过低无效，过高增加损伤风险；不同设备的能流密度难以直接换算', 'yellow')])

d.figure('足底筋膜炎 · A 级', '足跟冲击波与筋膜超声 · PLoS One 2025 / Life 2025 · CC BY', [heel, us], None, [
    ('box', '靶点', '跟骨内侧结节**压痛明显处**，必要时沿筋膜近端多点覆盖；疑难病例超声或 MRI 辅助', 'navy'),
    ('box', '发散式', '**2.0~4.0 bar**，10~15 Hz，每次 2000 次，1 次 / 周，共 3~5 次', 'teal'),
    ('box', '聚焦式', '起始 **0.08~0.14**，4~8 Hz，每次 1500~2000 次，耐受后可增至 0.28', 'yellow'),
    ('box', '证据', '与皮质类固醇注射疗效相当、不良反应更少；中高能量优于低能量；可降低筋膜厚度', 'accent')], max_h=300)

d.text('肱骨外上髁炎 · A 级', '肘外侧痛常见原因，持握、攀爬、搬运多发', [
    ('box', '靶点', '肱骨外上髁伸肌腱附着处压痛点；肘微屈，**避开桡神经浅支**', 'navy'),
    ('box', '发散式', '**2.0~3.5 bar**，10~15 Hz，每次 2000 次，1 次 / 周，共 3~5 次', 'teal'),
    ('box', '聚焦式', '能流密度 **<0.14**，4~8 Hz，每次 1500~2500 次，间隔 1~7 天，共 3~5 次', 'yellow'),
    ('box', '证据', '疼痛缓解和握力改善明显；不劣于皮质类固醇注射和超声干预；不良反应 8%~18%，多为一过性疼痛、瘀斑', 'accent')])

d.text('跟腱病 · A 级', '高强度跑步、负重越野、急停冲刺多发', [
    ('box', '靶点', '跟腱中段或止点区压痛点；俯卧或仰卧，踝中立或微背屈', 'navy'),
    ('box', '发散式', '**2.0~3.5 bar**，8~15 Hz，每次 2000 次，1 次 / 周，共 3~5 次', 'teal'),
    ('box', '聚焦式', '低中能流密度 **<0.14**，4~10 Hz，每次 1500~2000 次，间隔 3~4 天，共 3~5 次', 'yellow'),
    ('box', '证据', '聚焦式优于发散式；**联合离心训练**优于单用；止点性获益优于中段；未见跟腱断裂报告', 'accent')])

d.text('髌腱病 · B 级', '跳跃、越障、频繁起跳落地多发', [
    ('box', '靶点', '髌骨下极或髌腱近端压痛点；膝轻度屈曲', 'navy'),
    ('box', '发散式', '**1.5~3.0 bar**，8~12 Hz，每次 2000 次，1 次 / 周，共 3~5 次；耐受好可增至 3.5 bar', 'teal'),
    ('box', '聚焦式', '中及中高能流密度 **0.08~0.28**，4~8 Hz，每次 1500~2000 次，1 次 / 周，共 3~5 次', 'yellow'),
    ('box', '为什么是 B', '缺少单病种高质量 Meta 分析；赛季中跳跃运动员研究为阴性，**时机**很要紧；适合慢性或保守无效者作辅助', 'accent')])

d.text('髂胫束摩擦综合征 · B 级', '长跑、负重越野后的膝外侧痛', [
    ('box', '靶点', '股骨外上髁附近髂胫束远端压痛点；仰卧或侧卧，髋膝轻屈', 'navy'),
    ('box', '发散式', '**2.0~3.5 bar**，10~15 Hz，每次 2000 次，1 次 / 周，**共 3 次**', 'teal'),
    ('box', '聚焦式', '能流密度 **0.08~0.28**，4~8 Hz，每次 1500~2000 次，1 次 / 周，共 3~5 次', 'yellow'),
    ('box', '证据', '与手法等其他干预**等效可选**，尚不足以证明更优；可作保守方案的叠加或替代', 'accent')])

d.text('内侧胫骨应力综合征 · B 级', '新训初期长途负重行军、持续跑步多发', [
    ('box', '靶点', '胫骨后内侧缘中远段弥漫压痛区，线状或多点覆盖；**避开**明显骨性突出和疑似应力骨折区', 'navy'),
    ('box', '聚焦式（主要证据）', '能流密度 **0.08~0.28**，4~8 Hz，每次 1500~2000 次，1 次 / 周，共 3~5 次', 'teal'),
    ('box', '发散式', '缺少专病研究；伴软组织附着点痛时可参考 2.0~3.0 bar、10~15 Hz、2000 次、1 次 / 周、共 3 次', 'yellow'),
    ('box', '证据', '疼痛和功能改善明确，研究对象多为跑者和军校学员，与训练人员匹配度高', 'accent')])

d.text('骨应力性损伤 · B 级', '胫骨、跖骨、股骨、骨盆等负重骨', [
    ('box', '先做 MRI', '明确部位与分级，评估骨髓水肿和骨皮质情况', 'navy'),
    ('box', '聚焦式', '能流密度 **<0.14**，**2~4 Hz**，每次 2~3 个点、每点 800~1000 次（共 2000~3000 次），**隔 1 天**，共 4~6 次；避开明显皮质破坏区', 'teal'),
    ('box', '适合谁', '负重管理和渐进训练后仍愈合延迟或症状持续的**Ⅰ~Ⅱ级**损伤；发散式暂无推荐参数', 'yellow'),
    ('box', '证据', '跑者经聚焦式冲击波后约 **98%** 恢复训练，但高等级损伤获益不明显', 'accent')])

d.figure('距骨骨软骨损伤 · B 级', f'MRI 显示距骨穹隆病损 · {CR_OLT}', olt, None, [
    ('box', '定位', '病变在距骨穹隆深部，须结合 **MRI 或 CT** 明确部位、范围和稳定性', 'navy'),
    ('box', '聚焦式', '能流密度 **0.08~0.28**，2~5 Hz，每次 2~3 个点、每点 1000 次；发散式不建议作主要波源', 'teal'),
    ('box', '适合谁', '规范保守 6~12 周无效、Berndt‑Harty **Ⅰ~Ⅱ级**、病灶 **<15 mm**、不愿或不宜外科干预者', 'yellow'),
    ('box', '不替代', 'Ⅲ~Ⅳ级或病灶大者仍以微骨折、骨软骨移植为主', 'accent')], max_h=250)

# 参数总表
fig, ax = plt.subplots(figsize=(7.6, 7.4))
ax.axis('off'); ax.set_xlim(0, 10); ax.set_ylim(0, 9.4)
rows = [('病种', '发散式', '聚焦式（mJ/mm²）', '疗程'),
        ('足底筋膜炎', '2.0~4.0 bar\n10~15 Hz', '0.08~0.14 起\n4~8 Hz', '1/周×3~5'),
        ('肱骨外上髁炎', '2.0~3.5 bar\n10~15 Hz', '<0.14\n4~8 Hz', '1/周×3~5'),
        ('跟腱病', '2.0~3.5 bar\n8~15 Hz', '<0.14\n4~10 Hz', '1/周×3~5'),
        ('髌腱病', '1.5~3.0 bar\n8~12 Hz', '0.08~0.28\n4~8 Hz', '1/周×3~5'),
        ('髂胫束', '2.0~3.5 bar\n10~15 Hz', '0.08~0.28\n4~8 Hz', '1/周×3'),
        ('胫骨应力综合征', '参考 2.0~3.0 bar', '0.08~0.28\n4~8 Hz', '1/周×3~5'),
        ('骨应力性损伤', '暂无推荐', '<0.14\n2~4 Hz', '隔天×4~6'),
        ('距骨骨软骨损伤', '不作主要波源', '0.08~0.28\n2~5 Hz', '—')]
xs = [0, 2.9, 5.3, 8.0, 10]
for r, row in enumerate(rows):
    y = 9.4 - (r + 1) * 1.04
    fc = '#16324f' if r == 0 else ('#eef2f5' if r % 2 else 'white')
    ax.add_patch(plt.Rectangle((0, y), 10, 1.04, fc=fc, ec='none'))
    for c, t in enumerate(row):
        ax.text((xs[c] + xs[c + 1]) / 2, y + 0.52, t, ha='center', va='center', fontsize=16.5 if r else 17,
                color='white' if r == 0 else ('#16324f' if c == 0 else '#333'), fontweight='bold' if (r == 0 or c == 0) else 'normal', linespacing=1.15)
fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
d.chart('参数速查表', '每次冲击 1500~3000 次不等 · 编者据原文整理', fig, [])

d.text('不良反应与禁忌', '总体轻微、可自行缓解', [
    ('box', '发生率', '足底筋膜炎 **5%~15%**；肱骨外上髁炎、髌腱病 8%~18%；跟腱病 10%~20%', 'navy'),
    ('box', '表现', '冲击部位一过性疼痛、**瘀斑**、肿胀，多在数日内消退；未见严重不良事件、骨不连或再骨折风险增加', 'teal'),
    ('box', '禁忌', '**凝血功能障碍、冲击区恶性肿瘤、急性感染**', 'accent'),
    ('box', '用前要做', '基于病史、查体和影像评估，个体化定方案；通常要 3~5 次才见稳定效果', 'yellow')])

d.text('一页带走', '据原文整理', [
    ('steps', [('1', '先分病种：足底筋膜炎、网球肘、跟腱病是 **A 级**'),
               ('2', '浅表软组织用发散式，深部骨和骨软骨用**聚焦式**'),
               ('3', '靶点找压痛点，疑难病例超声 / MRI 辅助'),
               ('4', '多数 1 次 / 周 × 3~5 次，能量从低到高'),
               ('5', '配合负荷管理和离心等训练，不单打独斗'),
               ('6', '凝血障碍、肿瘤、急性感染不做')]),
    ('box', '说明', '据武警医学 2026;37(11):921 整理；照片为 CC BY 文献插图，图表为编者重绘；原文非开放获取，仅供交流参考，如有侵权请联系删除。具体方案请遵医嘱', 'grey')])
d.save(OUT)
