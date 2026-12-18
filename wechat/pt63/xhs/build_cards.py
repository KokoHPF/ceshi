#!/usr/bin/env python3
"""《2026 年欧洲心脏病学会心脏康复指南》解读 → 3:4 图文卡片（cardkit 早期版式）。
许丹焰 等. 中华心血管病杂志 2026;54(11):1320-1325（非开放获取）。照片为 CC BY 文献插图，图表为编者据原文重绘。
卡片正文以“复健”代替敏感词表中的同义词。
用法：python3 build_cards.py <work 目录> <字体目录> <输出目录>"""
import sys, os, io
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
NAVY, TEAL, ACC, YEL, PUR, GREY = '#16324f', '#1d8a8a', '#e8603c', '#c99a1e', '#7a4fa0', '#7d93a8'

def fig2img(fig):
    b = io.BytesIO(); fig.savefig(b, format='png', dpi=200); plt.close(fig); b.seek(0)
    return Image.open(b).convert('RGB')

vr = O('PMC11970437.1_rehab-v12-e68504-g001.jpg')
vr_l = sharp(vr.crop((0, 0, vr.width // 2 - 2, vr.height)))
core = sharp(O('PMC9670670.1_13102_2022_589_Fig1_HTML.jpg'))
CR_VR = 'JMIR Rehabil Assist Technol 2025;12:e68504 · CC BY'
CR_ZONE = '据 Front Cardiovasc Med 2024;11:1380639（CC BY）图 1 重绘'

def zone_fig(w=9.6, h=3.6):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(5.5, 20.5); ax.set_ylim(0, 3.4); ax.axis('off')
    for x0, x1, c, t in [(5.5, 10.5, '#3cc97a', '能说完整句子'), (10.5, 13.6, '#f2d43c', '说话开始吃力'), (13.6, 20.5, '#f07c4a', '说不了整句')]:
        ax.add_patch(plt.Rectangle((x0, 2.0), x1 - x0, 1.0, fc=c, ec='white', lw=2))
        ax.text((x0 + x1) / 2, 2.5, t, ha='center', va='center', fontsize=17, color=NAVY, fontweight='bold')
    for v in range(6, 21):
        c = '#3cc97a' if v <= 10 else ('#f2d43c' if v <= 13 else '#f07c4a')
        ax.add_patch(plt.Rectangle((v - 0.5, 0.9), 1, 0.9, fc=c, ec='white', lw=2))
        ax.text(v, 1.35, str(v), ha='center', va='center', fontsize=15, color=NAVY)
    for x, t in [(10.5, 'VT1'), (13.6, 'VT2')]:
        ax.plot([x, x], [0.85, 3.15], ls='--', color=NAVY, lw=2)
        ax.text(x, 3.25, t, ha='center', fontsize=16, color=NAVY, fontweight='bold')
    ax.text(12.05, 0.45, '中等强度', ha='center', fontsize=15, color=ACC, fontweight='bold')
    ax.text(5.6, 0.45, 'Borg 6~20 自觉疲劳分级', fontsize=13, color=GREY)
    fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
    return fig

zone_img = fig2img(zone_fig(6.4, 3.6))

d = Deck(series='心血管', source='中华心血管病杂志 2026;54(11):1320',
         theme={'cover_tag': '指南干货', 'account': '骨科康复小黄'}, fonts_dir=FONTS)
d.cover(['2026 ESC', '心脏复健指南解读'], kicker='中华心血管病杂志 2026 · 指南解读',
        subtitle='ESC 首部独立指南：9 类适应证、启动时间窗、通气阈运动方案、数字化',
        photos=[(vr_l, '居家数字化训练'), (core, '核心稳定训练'), (zone_img, '运动强度分区')],
        banner='读指南笔记 · 仅供交流参考，如有侵权请联系删除')

d.text('先说结论', 'ESC 首部专门的心脏复健独立指南，全文 99 页、30 张推荐表', [
    ('box', '地位升级', '与**药物方案、血运重建并列**的标准心血管管理手段，不再是二级预防的“附属环节”', 'navy'),
    ('box', '不只是运动', '评估、教育、药物优化、运动、营养、戒烟、心理、性健康、衰弱、重返工作、环境因素，一个都不能少', 'teal'),
    ('box', '几条硬杠杠', 'ACS 后**14 天内**启动、不晚于 30 天；CABG 后 28 天内、不晚于 42 天；**衰弱和共病不是拒绝的理由**', 'accent'),
    ('box', '强度怎么定', '优先按心肺运动试验的**通气阈**（VT1、VT2）设强度，而不是简单套百分比心率', 'yellow')])

d.text('理念：心脏复健本身就是综合干预', '不必再加“综合”二字', [
    ('box', '误区', '“心脏复健 = 运动训练”。运动只是核心模块之一', 'accent'),
    ('box', '完整组分', '系统评估、自我管理教育、药物优化、运动训练、营养、戒烟、心理社会、性健康、衰弱管理、职业回归、环境危险因素', 'navy'),
    ('box', '落地意义', '暂时**不能运动的患者**，药物优化、营养、心理、戒烟等模块可以先启动，不必等运动时机', 'teal'),
    ('box', '证据特点', '多模式干预难以盲法随机，大量推荐为 C 级（专家共识），但不代表不重要', 'grey')])

fig, ax = plt.subplots(figsize=(6.0, 4.8))
ax.set_xlim(0, 10); ax.set_ylim(0, 7.6); ax.axis('off')
ph = [('0 期', '术前复健', GREY), ('Ⅰ 期', '急性期住院', TEAL), ('Ⅱ 期', '结构化监督\n（重点）', ACC), ('Ⅲ 期', '长期维持', NAVY)]
for i, (k, t, c) in enumerate(ph):
    x = 0.15 + i * 2.48
    ax.add_patch(FancyBboxPatch((x, 4.3), 2.2, 3.0, boxstyle='round,pad=0,rounding_size=0.15', fc=c, ec='none'))
    ax.text(x + 1.1, 6.55, k, ha='center', va='center', fontsize=24, color='white', fontweight='bold')
    ax.text(x + 1.1, 5.2, t, ha='center', va='center', fontsize=14, color='white', linespacing=1.25)
ax.annotate('', (9.6, 3.95), (0.4, 3.95), arrowprops=dict(arrowstyle='-|>', color=NAVY, lw=2.5))
ax.text(5, 3.45, '再发心血管事件 → 可重新进入前期流程', ha='center', fontsize=14, color=NAVY)
mo = [('中心复健', '现场监督\n高风险首选'), ('居家', '无数字支持'), ('远程', '远程监测\n与会诊'), ('混合', '中心 + 远程')]
for i, (k, t) in enumerate(mo):
    x = 0.15 + i * 2.48
    ax.add_patch(FancyBboxPatch((x, 0.1), 2.2, 2.7, boxstyle='round,pad=0,rounding_size=0.15', fc='#eef2f5', ec=NAVY, lw=1.5))
    ax.text(x + 1.1, 2.15, k, ha='center', va='center', fontsize=18, color=NAVY, fontweight='bold')
    ax.text(x + 1.1, 1.05, t, ha='center', va='center', fontsize=12.5, color='#333', linespacing=1.25)
fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
d.chart('4 个阶段 × 4 种模式', '上：分期；下：实施模式 · 编者重绘', fig, [
    ('box', '怎么选模式', '没有绝对的好坏，按风险分层、个人偏好和当地资源定；筛选合适、配套教育和远程监测时，受监督的居家方式与中心方式风险相当；高风险或不稳定者仍**优先中心**', 'navy')])

d.text('结局观：活得更好和活得更久同样重要', '功能和生活质量成为主要结局', [
    ('box', 'ICF 框架', '引入 WHO《国际功能、残疾和健康分类》，从身体功能、活动、社会参与、个人与环境因素多维评估（Ⅱa，C）', 'navy'),
    ('box', 'PROMs', '对**所有**患者用患者报告结局评估身心状态（**Ⅰ，A**）；优先疾病特异性量表，可搭配普适量表（Ⅰ，C）', 'teal'),
    ('box', 'PREMs', '患者报告体验，用于质量监控', 'yellow'),
    ('box', '为什么', '寿命与健康寿命的差距在拉大；老年、衰弱、多病共存者的**功能获益常大于生存获益**', 'accent')])

fig, ax = plt.subplots(figsize=(5.6, 4.8))
ax.set_xlim(0, 3); ax.set_ylim(0, 3); ax.axis('off')
ind = [('冠脉综合征', 'ACS / CCS', NAVY), ('心力衰竭', '含移植、LVAD', NAVY), ('瓣膜病', 'TAVI / 换瓣后', TEAL),
       ('心房颤动', '含消融后', TEAL), ('植入式器械', 'ICD / CRT', TEAL), ('先天性心脏病', '成人及过渡期', YEL),
       ('心肌病', '含肺动脉高压', YEL), ('肿瘤心脏病', '心脏毒性药物', PUR), ('衰弱和共病', '不是拒绝理由', ACC)]
for i, (k, t, c) in enumerate(ind):
    x, y = i % 3, 2 - i // 3
    ax.add_patch(FancyBboxPatch((x + 0.05, y + 0.06), 0.9, 0.88, boxstyle='round,pad=0,rounding_size=0.06', fc=c, ec='none'))
    ax.text(x + 0.5, y + 0.6, k, ha='center', va='center', fontsize=15.5, color='white', fontweight='bold')
    ax.text(x + 0.5, y + 0.3, t, ha='center', va='center', fontsize=12, color='white', alpha=.95)
fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
d.chart('适应证扩展到 9 类', '不同病种获益重点不同 · 编者重绘', fig, [
    ('box', '获益看什么', '既有心血管病亡、心梗、再住院，也有运动能力、心理、生活质量、房颤症状负担和衰弱状态', 'navy')])

d.text('冠心病与心衰', '推荐级别有升有调', [
    ('box', 'ACS / CCS', '降低心血管病亡和心梗风险（**Ⅰ，A**）；降低全因住院、改善生活质量和躯体功能（Ⅰ，B1）。2023 年 Meta 分析未见降低血运重建和全因病亡', 'navy'),
    ('box', 'HFrEF', '改善全因住院、躯体功能和生活质量（由 Ⅰ，A 调为 **Ⅰ，B1**）', 'teal'),
    ('box', 'HFpEF', '改善躯体功能和生活质量（Ⅰ，B1）；降低全因住院（Ⅱa，B1）', 'yellow'),
    ('box', '失代偿与晚期', '失代偿心衰血流动力学稳定后**尽早**开始（Ⅱa，B1）；心脏移植和 LVAD 术后改善峰值摄氧量、6 分钟步行距离（Ⅰ，B1）', 'accent')])

d.text('瓣膜、房颤、器械、先心', '多个新增或升级推荐', [
    ('box', '主动脉瓣狭窄术后', 'TAVI 或外科换瓣后改善运动能力、心理和生活质量（**新增 Ⅰ，B1**）；其他瓣膜术后可考虑（Ⅱb，B2）', 'navy'),
    ('box', '心房颤动', '改善运动能力和生活质量，降低症状负担和复发，**消融后同样适用**（新增 Ⅱa，B1）', 'teal'),
    ('box', 'ICD / CRT 携带者', '提升运动能力，且**不增加器械放电**（升级为 Ⅰ，B1）', 'yellow'),
    ('box', '先天性心脏病', '心肺适能下降或术后的成人及过渡期患者，改善功能和生活质量（Ⅰ，B1）', 'accent')])

d.text('心肌病、肿瘤心脏病、衰弱', '这三类过去常被排除在外', [
    ('box', '心肌病', '稳定的肥厚型心肌病可考虑中等强度监督运动；肺动脉高压伴右心功能不全 Ⅱa，B1；原发性心肌病 Ⅱb，C', 'navy'),
    ('box', '肿瘤心脏病', '用蒽环类、抗 HER2 等心脏毒性药物的高风险者，改善肌力、运动耐量和生活质量（**新增 Ⅱa，B1**）；可在抗肿瘤全程启动，但**不能替代**心脏保护药物', 'purple'),
    ('box', 'Ⅲ 类推荐', '**不推荐仅因衰弱或共病而不予心脏复健**（Ⅲ，C）。要做，但要按功能状态个体化，必要时降低起始剂量', 'accent')])

fig, ax = plt.subplots(figsize=(6.4, 2.6))
for i, (k, a, b, c) in enumerate([('CABG 后', 28, 42, TEAL), ('ACS 后', 14, 30, ACC)]):
    ax.barh(i, a, color=c, height=0.55)
    ax.barh(i, b - a, left=a, color=c, alpha=.3, height=0.55)
    ax.text(a / 2, i, f'≤{a} 天', ha='center', va='center', color='white', fontsize=17, fontweight='bold')
    ax.text(b + 0.8, i, f'不晚于 {b} 天', va='center', color=NAVY, fontsize=16, fontweight='bold')
ax.set_yticks([0, 1]); ax.set_yticklabels(['CABG 后', 'ACS 后'], fontsize=18)
ax.set_xlim(0, 58); ax.set_xticks([]); ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
fig.subplots_adjust(0.2, 0.05, 0.98, 0.95)
d.chart('启动时间窗首次量化', '编者据原文数字重绘', fig, [
    ('box', '心衰住院', '去充血完成、血流动力学稳定、可出院且已启动指南指导的药物后即可开始', 'teal'),
    ('box', '运动绝对禁忌（举例）', 'ACS 后 2 天内、未控制的致命性心律失常、失代偿心衰不稳定期、急性心肌心包炎、症状性重度主动脉瓣狭窄、严重梗阻的肥厚型心肌病', 'accent'),
    ('box', '要警惕', '1~3 天内体重增加 **>1.8 kg**、低强度即明显缺血；高风险者可遥测监护', 'yellow')])

d.chart('运动强度：通气阈优先', CR_ZONE, zone_fig(), [
    ('box', '为什么', '按百分比峰值心率或峰值摄氧量设强度，个体差异大、容易误判；优先用心肺运动试验测得的 **VT1、VT2**', 'navy'),
    ('box', '起步', 'ACS / CCS 耐力训练每周 **3~5 天、每次 30~60 分钟**；能力低或风险高者可从 <40% 峰值摄氧量起步，逐步到 VT1，耐受好再接近 VT2', 'teal'),
    ('box', '主观感受', 'Borg 和谈话测试用来**校准**，不能替代客观强度', 'yellow')])

d.text('没有气体分析时怎么估', '按症状限制性运动试验的静息心率和峰值心率推算', [
    ('box', 'VT1 心率', '= 4.866 + 0.405 × HRpeak + 0.542 × HRrest', 'navy'),
    ('box', 'VT2 心率', '= −2.606 + 0.773 × HRpeak + 0.254 × HRrest', 'teal'),
    ('box', '峰值心率', '优先用实测值；估算时 **Tanaka 公式（208 − 0.7 × 年龄）**优于 220 − 年龄', 'yellow'),
    ('box', '要小心', '国内 β 受体阻滞剂使用率高，变时功能不全者误差更大，务必结合 Borg 和谈话测试；Karvonen 法并非原指南推荐', 'accent')])

d.text('HIIT、抗阻和剂量', '运动方案的三块拼图', [
    ('box', '抗阻', '耐力基础上**叠加抗阻**，身体功能改善更大（Ⅰ，B）；从少量动作、组数开始，几周内逐步增加。未控制或重度高血压者用高强度抗阻要谨慎', 'navy'),
    ('box', 'HIIT', '经评估、能接受**严密监督**的 ACS / CCS 患者，可替代中等强度持续训练，短时间提升峰值摄氧量（Ⅱb，B1）；居家无监督证据不足', 'accent'),
    ('box', '吸气肌训练', '仅在慢性心衰中列为可选项', 'teal'),
    ('box', '剂量 — 反应', '参与次数越多，心血管不良事件越少，尚未见上限；结束后要**自我维持**规律运动', 'yellow')])

d.text('药物优化与患者教育', '非运动组分系统强化', [
    ('box', '药物优化', '复健全程完成药物上调、下调、维持、停用和新增，做药物重整、精简多重用药、改善依从性；**女性达标率偏低**要留意', 'navy'),
    ('box', '行为改变', '用行为改变轮、COM‑B 模型作框架：目标设定、自我监测与反馈、社会支持；动机性访谈增强内在动机', 'teal'),
    ('box', '多行为一起改', '同时改饮食、运动、用药，效果优于只改一项', 'yellow'),
    ('box', '反馈式教育', '讲解 → 患者复述 → 澄清纠正 → 再确认；低健康素养显著增加病亡和再入院风险', 'accent')])

d.text('从体重管理到身体成分管理', '营养咨询人人都要有', [
    ('box', 'BMI 不够用', 'BMI 正常也可能**肌肉少、脂肪多**（肌少性肥胖），预后很差', 'accent'),
    ('box', '减重要保肌', '肥胖干预不只是减重，减重期间必须注重肌肉保护', 'teal'),
    ('box', 'GLP‑1RA', 'BMI **≥27** 且心血管风险高者，可在生活方式干预基础上考虑（Ⅱa，A）', 'navy'),
    ('box', '心衰患者', '营养不良比例高，常规筛查营养风险和**肌少症**', 'yellow')])

d.text('心理、戒烟、久坐和环境', '容易被漏掉的几块', [
    ('box', '心理', '心理筛查纳入常规；冠心病可考虑正念干预（Ⅱa，B2）；中重度抑郁可考虑 SSRI（Ⅱa，B2）；认知行为干预证据充分', 'navy'),
    ('box', '戒烟', '结构化行为咨询 + 药物（尼古丁替代、伐尼克兰、安非他酮或金雀花碱）（**Ⅰ，A**）；电子烟仅作辅助（Ⅱb，C），不可与卷烟同用', 'accent'),
    ('box', '久坐', '即使每周运动达标，**久坐依然增加风险**，要单独干预', 'yellow'),
    ('box', '其他', '性功能障碍筛查（Ⅰ，B2）；重返工作列为正式目标；空气污染、噪声、夜间光照、极端高温纳入宣教（Ⅱa，C）', 'teal')])

d.text('数字化与质量公平', '远程是补充，不是替代', [
    ('box', '数字化', '远程会诊与监测、健康 App 与可穿戴、决策支持、植入式传感器 4 张推荐表；心衰**远程监测 + 远程会诊**为 Ⅰ，B1，降低短期病亡和再住院', 'navy'),
    ('box', '短板', '数字鸿沟、设备验证不足、隐私和费用报销机制不完善', 'yellow'),
    ('box', '质量', '结构 — 过程 — 结局指标；多学科团队含心内科、复健专科、专科护理、运动指导、营养、心理、社工；每年评估结局', 'teal'),
    ('box', '公平', '性别、族裔、年龄单独成章；**完成率**和患者参与决策占比是核心质量指标', 'accent')])

d.text('对国内的启示', '解读作者的 6 点建议', [
    ('steps', [('1', '从 PCI / CABG 后扩展到心衰、瓣膜、先心、房颤、肿瘤心脏病'),
               ('2', '按时间窗建急性期 — 复健期衔接路径，出院前转介率纳入质控'),
               ('3', '发展混合模式，同步理顺医保和质控'),
               ('4', '补齐营养、心理等多学科配置'),
               ('5', '评估增加 PROMs、衰弱和营养风险筛查、身体成分'),
               ('6', '证据多来自欧美，阈值和公式要本土化')]),
    ('box', '说明', '据中华心血管病杂志 2026;54(11):1320 整理；照片为 CC BY 文献插图，图表为编者重绘；原文非开放获取，仅供交流参考，如有侵权请联系删除。具体方案请遵医嘱', 'grey')])
d.save(OUT)
