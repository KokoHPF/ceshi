#!/usr/bin/env python3
"""《关节镜术后感染诊治专家共识（2026）》解读 → 3:4 图文卡片（cardkit 早期版式）。
Fu H, et al. Burns & Trauma 2026;14:tkag073（CC BY 4.0）。照片均为 CC BY 文献插图，流程图与柱状图为编者据原文重绘。
用法：python3 build_cards.py <work 目录> <字体目录> <输出目录>"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'skills', 'paper-to-xhs-cards', 'scripts'))
from PIL import Image, ImageFilter, ImageOps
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
tone = lambda im: ImageOps.colorize(ImageOps.autocontrast(im.convert('L'), cutoff=1), black='#16324f', white='#f6f1e7', mid='#7d93a8')

scope = sharp(O('PMC10907894.1_gr1.jpg'))
acl_draw = sharp(O('PMC10907894.1_gr11.jpg'))
graft = sharp(O('PMC10907894.1_gr9.jpg'))
sem = O('PMC11205407.1_microorganisms-12-01198-g001.jpg')
sem = sharp(sem.crop((0, 0, sem.width, int(sem.height * 0.9))))
syn = tone(sharp(O('PMC7937740.1_gr4.jpg')))
mri = sharp(O('PMC7937740.1_gr3.jpg'))
CR_ACL = 'Arthrosc Tech 2024;13:102843 · CC BY'
CR_SYN = 'Int J Surg Case Rep 2021 · CC BY'

d = Deck(series='运动医学', source='Burns & Trauma 2026;14:tkag073',
         theme={'cover_tag': '指南干货', 'account': '骨科康复小黄'}, fonts_dir=FONTS)
d.cover(['关节镜术后感染', '诊治专家共识解读'], kicker='Burns & Trauma 2026 · 中国体育科学学会运动医学分会等',
        subtitle='19 个临床问题、24 条推荐：定义、分型、诊断、抗菌药、清创、移植物、预防',
        photos=[(scope, '关节镜视野'), (acl_draw, 'ACL 重建示意'), (sem, '细菌生物膜电镜')],
        banner='读共识笔记 · 仅供交流参考，如有侵权请联系删除')

d.text('先说结论', '这是首部专门针对关节镜术后感染（PASI）的共识', [
    ('box', '少见但难缠', '总体发生率 **<1%**；全球每年关节镜超过 1000 万台，相关感染约 **10 万**例', 'navy'),
    ('box', '诊断金标准', '关节液或组织**培养阳性**；关节液 WBC **>20 000/μl 且 PMN ≥70%** 强烈提示感染；切口流脓或窦道可直接诊断', 'accent'),
    ('box', '先采样，再用药', '怀疑感染时尽快穿刺取关节液，**采完样**再上静脉广谱抗菌药；静脉 2~4 周，总疗程 4~6 周', 'teal'),
    ('box', '能保就保', '充分关节镜清创 + 大量冲洗 + 敏感抗菌药，多数早期感染能控制且**保住移植物**', 'yellow')])

fig, ax = plt.subplots(figsize=(7.2, 4.6))
names = ['膝半月板切除', '肩袖修补', '踝关节镜', '髋关节镜', 'ACL 重建']
lo = [0.06, 0.10, 0.20, 0.41, 0.28]; hi = [0.06, 0.10, 0.20, 0.41, 1.0]
cols = ['#7d93a8', '#7d93a8', '#1d8a8a', '#1d8a8a', '#e8603c']
ax.barh(names, lo, color=cols, height=0.6)
ax.barh(names[4], hi[4] - lo[4], left=lo[4], color='#e8603c', alpha=.35, height=0.6)
for i, (a, b) in enumerate(zip(lo, hi)):
    ax.text(b + 0.02, i, f'{a}%' if a == b else f'{a}%~{b}%', va='center', fontsize=20, color='#16324f', fontweight='bold')
ax.set_xlim(0, 1.75); ax.tick_params(labelsize=19, length=0); ax.set_xticks([])
for s in ax.spines.values(): s.set_visible(False)
fig.subplots_adjust(0.30, 0.04, 0.98, 0.98)
d.chart('哪种关节镜更容易感染', '各术式术后感染率 · 编者据原文数字重绘', fig, [
    ('box', '规律', '有植入物（锚钉、挤压螺钉、移植物）的术式感染率更高；**ACL 重建**居首', 'accent'),
    ('box', '肩关节镜', '常见病原是**痤疮丙酸杆菌**（C. acnes），表现隐匿，要延长培养', 'navy')])

d.text('定义与危险因素', '推荐 1~2', [
    ('box', '什么算 PASI', '发生在关节镜术区或与之相关的感染：切口、关节腔、植入物、移植物或周围组织，表现为持续局部肿、热、痛、发热和 / 或关节功能障碍，经培养、病理和 / 或血炎症指标证实', 'navy'),
    ('box', '危险因素（高质量证据）', '**男性**、吸烟、糖尿病、肥胖、皮质类固醇用药史、复杂术式、术中用植入物、同一关节既往外科史、器械消毒不严或无菌技术不规范的穿刺史', 'accent')])

d.text('怎么分型', '推荐 3：四个维度', [
    ('box', '按深度', '① 浅表切口（皮肤、皮下）② 深部切口（关节囊、滑膜）③ 关节腔（关节液、软骨、骨）④ 植入物 / 移植物（锚钉、挤压螺钉、移植物）', 'navy'),
    ('box', '按病原', '常见菌：金葡菌、链球菌、凝固酶阴性葡萄球菌、肠杆菌科；少见：真菌、混合感染、耐药菌', 'teal'),
    ('box', '按宿主', 'Ⅰ类低危：无危险因素；Ⅱ类中危：1 个主要危险因素（如糖尿病）；Ⅲ类高危：多个并存', 'yellow'),
    ('box', '按处置反应', '低反应、中反应、高反应三型', 'grey')])

d.text('怎么分期', '推荐 4', [
    ('box', '按术后时间', '早期 **<2 周**；中期 **2~4 周**；晚期 **>4 周**', 'accent'),
    ('box', '按病程', '潜伏期 → 前驱期 → 症状期 → 恢复 / 结局期', 'navy'),
    ('box', '为什么要分', '早期感染多与术中污染直接相关，处置越早，保住软骨和移植物的机会越大；晚期和慢性感染常需更积极的清创', 'teal')])

d.figure('哪些表现要警惕', f'镜下增生的滑膜（单色处理） · {CR_SYN}', syn, None, [
    ('box', '局部', '关节痛**持续或加重**、压痛、肿胀积液、发红发热、活动受限', 'navy'),
    ('box', '直接提示', '切口**流脓或形成窦道**', 'accent'),
    ('box', '全身', '早期发热 **>38.5 ℃** 典型，但部分革兰阴性菌感染**不发热**', 'yellow'),
    ('box', '别漏掉', '用药后仍有滑膜炎、持续痛或功能障碍 → 想到**慢性低毒力感染**', 'teal')], max_h=360)

# 中文重绘诊疗流程（原文图 1）
fig, ax = plt.subplots(figsize=(7.0, 7.6))
ax.set_xlim(0, 10); ax.set_ylim(0, 10.6); ax.axis('off')
def box(x, y, w, h, t, c, fs=15, tc='white'):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0,rounding_size=0.18', fc=c, ec='none'))
    ax.text(x, y, t, ha='center', va='center', fontsize=fs, color=tc, linespacing=1.35)
def arr(x1, y1, x2, y2, t=None):
    ax.annotate('', (x2, y2), (x1, y1), arrowprops=dict(arrowstyle='-|>', color='#16324f', lw=2))
    if t: ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.22, t, fontsize=13, color='#e8603c', va='center', ha='center')
box(5, 10.05, 9.2, 0.8, '发热、关节痛、肿胀、活动受限，与预期恢复不符', '#16324f', 17)
arr(5, 9.65, 5, 9.25)
box(5, 8.85, 9.2, 0.8, '尽快穿刺取关节液送检 → 再用静脉广谱抗菌药', '#e8603c', 17)
arr(5, 8.45, 5, 8.05)
box(5, 7.55, 9.2, 1.0, '关节液：培养、WBC 及分类、葡萄糖\n血常规、生化、影像', '#1d8a8a', 16)
arr(3.6, 7.05, 2.6, 6.45); arr(6.4, 7.05, 7.4, 6.45)
box(2.6, 5.75, 4.6, 1.4, '未达确诊标准但高度怀疑\n→ 查少见病原、病理、分子检测\n不支持：考虑无菌性炎症、血肿', '#7d93a8', 13.5)
box(7.4, 5.75, 4.6, 1.4, '确诊：培养阳性\n或 WBC >20 000/μl 且 PMN >70%', '#16324f', 15)
arr(4.9, 5.75, 5.1, 5.75)
arr(7.4, 5.05, 7.4, 4.55)
box(7.4, 3.95, 4.6, 1.2, '立即外科处置：取 3~6 处组织\n培养 + 病理；静脉用药 2~4 周\n按药敏调整', '#e8603c', 13.5)
arr(6.4, 3.35, 5.6, 2.85); arr(8.4, 3.35, 8.6, 2.85)
box(8.6, 2.35, 2.6, 1.0, '急性 / 早期：镜下\n清创 + 大量冲洗', '#1d8a8a', 12.5)
box(4.6, 2.35, 3.0, 1.0, '慢性 / 复发 / 镜下\n失败：开放清创', '#c99a1e', 12.5)
arr(7.3, 2.35, 6.1, 2.35, '无效')
arr(8.6, 1.85, 6.0, 0.95, '有效'); arr(4.6, 1.85, 4.9, 0.95)
box(5.0, 0.5, 5.6, 0.8, '改口服 → 功能训练与随访；无效则重复评估', '#16324f', 14)
box(1.4, 2.35, 2.4, 1.0, '仍无效：\n融合或置换', '#b8c4cf', 12, '#16324f')
arr(3.1, 2.35, 2.6, 2.35)
fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
d.chart('怀疑感染后怎么走', '诊疗流程 · 编者据原文图 1 翻译重绘', fig, [])

d.text('诊断看什么', '推荐 6、11、12', [
    ('box', '金标准', '关节局部标本**培养阳性**；切口流脓或窦道也可直接诊断', 'accent'),
    ('box', '关节液指标', 'SF‑WBC **>20 000/μl** 且 PMN **≥70%** 强烈提示感染，不同关节阈值大体一致；关节液 CRP 也是关键指标', 'navy'),
    ('box', '病理', '滑膜内中性粒细胞 **≥5 个 / 高倍视野**，是培养阴性时确认细菌感染的关键证据；无菌性炎症以淋巴细胞、浆细胞为主', 'teal'),
    ('box', '同时排查', '其他感染源；结果都阴性但仍高度怀疑 → 少见病原、病理和分子检测', 'yellow')])

d.text('标本与培养', '推荐 9~10', [
    ('box', '首选关节液', '至少 **1 ml**；同时取滑膜、冲洗液、脓液及植入物周围组织；镜下冲洗时留**起始流出液**', 'navy'),
    ('box', '多点送检', '同一患者 **3~5 份**标本同时培养；高度怀疑而阴性时反复送检', 'teal'),
    ('box', '培养时长', '常规 4~7 天；阴性可延长到 **14 天**（低毒力菌、肩关节 C. acnes）；固体标本超声振荡处理可明显提高阳性率', 'yellow'),
    ('box', '停药再培养', '抗菌药反应差、培养阴性但高度怀疑慢性感染：可**停药 2 周**后复培养', 'accent')])

d.figure('血指标、影像与分子检测', f'感染后膝关节 MRI · {CR_SYN}', mri, None, [
    ('box', '血指标（推荐 8）', 'WBC、ESR、CRP、IL‑6、PCT 等均**不特异**，看**趋势**', 'navy'),
    ('box', '影像（推荐 13）', '超声看浅表软组织；X 线、CT 看骨破坏、骨道溶解；深部复杂选 **MRI**', 'teal'),
    ('box', '分子（推荐 14）', '培养无结果时可选 mNGS、多重 PCR、16S rDNA 测序', 'yellow')], max_h=360)

d.text('抗菌药怎么用', '推荐 15~16', [
    ('box', '时机', '**采完关节液和组织标本后**尽早开始', 'accent'),
    ('box', '经验方案', '糖肽类（万古霉素或替考拉宁）+ 一 / 二代头孢（头孢唑林、头孢呋辛）；首选杀菌药，不单用抑菌药；按革兰阴性风险、肩关节、β‑内酰胺过敏、肾功能调整', 'navy'),
    ('box', '疗程', '静脉 **2~4 周** → 病情稳定换高生物利用度口服药，总疗程 **4~6 周**；ACL 重建后等复杂感染可能更久', 'teal'),
    ('box', '何时停', '无发热 **14 天**、局部炎症完全消退、功能逐步改善、炎症指标正常、组织培养阴性', 'yellow')])

d.text('什么时候再进镜，怎么清', '推荐 17~18', [
    ('box', '时机', '初始处置失败或感染持续 → **立即关节镜**；控制不佳可重复；多次镜下仍难控或慢性感染 → 开放清创、去除感染组织和植入物，必要时分期重建', 'navy'),
    ('box', '目标', '清除感染，尽量保住关节软骨和功能，防止扩散和全身并发症', 'teal'),
    ('box', '核心', '充分清除失活组织和病变滑膜，**大容量持续冲洗**，保持关节充分扩张视野；能用的移植物和内植物尽量保留', 'yellow'),
    ('box', '不推荐', '**关节腔内注射抗菌药**：全身给药已能让局部浓度超过 MIC', 'accent')])

d.text('引流与冲洗', '推荐 19', [
    ('box', '负压引流', '建议常规放置，便于观察引流性状、减少血肿和复发；量少、清亮、无感染征象时尽早拔除', 'teal'),
    ('box', '别放太久', '留置 **>5~7 天**反而增加感染风险', 'accent'),
    ('box', '持续冲洗', '术后持续冲洗**不作常规**，只在高危或难治性感染中个体化考虑', 'navy'),
    ('box', '冲洗液加药', '一般患者**不明确推荐**在冲洗液里加抗菌药', 'yellow')])

d.figure('移植物：保还是取', f'ACL 重建后的镜下移植物 · {CR_ACL}', graft, None, [
    ('box', '先尝试保留', '清创冲洗 + 足量敏感抗菌药，多数能保住', 'teal'),
    ('box', '取出指征', '① 两次规范清创后仍持续或复发 ② 移植物松动、失效 ③ 软骨广泛破坏、骨缺损，或移植物被脓液紧密包裹', 'accent'),
    ('box', '取出后', '充分清创冲洗，骨道填**含抗菌药骨水泥**，为分期重建创造条件', 'navy')], max_h=330)

d.text('怎样算控制住，之后怎么练', '推荐 21~22', [
    ('box', '临床痊愈三条', '① 体温持续正常，肿痛等感染征象消失，切口愈合良好 ② 炎症指标恢复正常，影像显示关节内感染病灶消退 ③ 关节穿刺液或术中组织培养**阴性**', 'navy'),
    ('box', '功能训练', '感染充分控制后再开始；按感染程度、术式和恢复进度**分阶段**个体化推进，避免长期制动导致关节纤维化、活动度丢失和肌萎缩', 'teal'),
    ('box', '营养支持', '确诊感染后**尽早**补充热量和蛋白，必要时加免疫营养和维生素 D，对抗高分解代谢', 'yellow')])

d.text('怎么预防', '推荐 23~24', [
    ('box', '不需要预防用药', '**无植入物**的常规关节镜，术前不需预防性抗菌药（清洁切口，感染率本就 <1%）', 'teal'),
    ('box', '高危者要用', '有植入物（锚钉、挤压螺钉、自体或人工韧带）、镜下联合开放、免疫低下或有感染史：切皮前 **0.5~1 h** 给头孢唑林或头孢呋辛；过敏者 1~2 h 前给克林霉素或万古霉素', 'navy'),
    ('box', '术中追加', '时长 **>3 h**、超过药物 2 个半衰期或出血多时追加一剂', 'yellow'),
    ('box', '鼻腔筛查', '术区有皮肤软组织感染史或糖尿病、肥胖等高危者：筛查 MRSA / MSSA，阳性则术前**去定植**', 'accent')])

d.text('一页带走', '据原文整理', [
    ('steps', [('1', '与预期恢复不符的痛、肿、热、发热 → **先想到感染**'),
               ('2', '尽快穿刺：关节液培养 + WBC / PMN，**先采样后用药**'),
               ('3', '确诊即镜下清创 + 大量冲洗，术中多点取材'),
               ('4', '静脉 2~4 周、总 4~6 周，按药敏调整'),
               ('5', '移植物先保，满足指征再取'),
               ('6', '控制后分阶段训练 + 营养支持')]),
    ('box', '说明', '据 Burns & Trauma 2026;14:tkag073（CC BY 4.0）整理；照片为 CC BY 文献插图，图表为编者重绘；仅供交流参考，如有侵权请联系删除。具体方案请遵医嘱', 'grey')])
d.save(OUT)
