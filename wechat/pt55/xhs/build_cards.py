#!/usr/bin/env python3
"""肥胖相关合并症临床诊疗指南（2026 版）要点解读 —— 图文卡片（1080×1440，杂志数据报道风）。
内容依据：中华医学杂志, 2026, 106(44): 4852-4882。非原文转载。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []
CR_VAT = 'Int J Colorectal Dis 2024;39:20 · CC BY'
CR_WB = 'Front Endocrinol 2018;9:728 · CC BY'
CR_US = 'PLoS One 2020;15:e0231044 · CC BY'
CITE = ('中国医师协会内分泌代谢科医师分会肥胖学组, 等. 肥胖相关合并症临床诊疗指南（2026 版）. '
        '中华医学杂志, 2026, 106(44): 4852-4882. DOI: 10.3760/cma.j.cn112137-20260819-02029')
GR = {'1': '强推荐', '2': '弱推荐', 'A': '高质量证据', 'B': '中等质量证据', 'C': '低质量证据'}


def img(n):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(WORK, n + '.jpg'), 'rb').read()).decode()


def rec(no, html, g):
    return (f'<div class="rec"><div class="rn"><small>推荐</small>{no:02d}</div><div class="rt"><p>{html}</p>'
            f'<span class="gd g{g[0]}">{g}</span><span class="gdt">{GR[g[0]]} · {GR[g[1]]}</span></div></div>')


def recs(*rs):
    return '<div class="recs">' + ''.join(rec(*r) for r in rs) + '</div>'


def note(label, html, cls=''):
    return f'<div class="nb {cls}">{f"<h4>{label}</h4>" if label else ""}{html}</div>'


def stats(*items, cls=''):
    return f'<div class="stats {cls}">' + ''.join(
        f'<div><b>{v}<small>{u}</small></b><span>{t}</span></div>' for v, u, t in items) + '</div>'


def cols(*cs, cls=''):
    return f'<div class="cols c{len(cs)} {cls}">' + ''.join(f'<div>{c}</div>' for c in cs) + '</div>'


def tb(head, rows, cls=''):
    h = ''.join(f'<th>{x}</th>' for x in head)
    r = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    return f'<table class="tb {cls}"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'


def hbars(rows, mx, unit='%', cls=''):
    """横向条形：rows=(label, value, text, color)"""
    out = ''
    for lab, v, txt, c in rows:
        out += (f'<div class="hb"><span class="hl">{lab}</span><div class="ht"><i style="width:{v / mx * 100:.1f}%;background:{c}"></i></div>'
                f'<b style="color:{c}">{txt}</b></div>')
    return f'<div class="hbars {cls}">{out}</div>'


def page(ch, sec, title, dek, inner):
    CARDS.append(('', f'''
<div class="mast"><span>肥胖相关合并症诊疗指南 2026 · 解读</span><span class="pg">{{N}}</span></div>
<div class="kick"><em>{ch}</em>{sec}</div>
<h1 class="h1">{title}</h1>{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer>{CITE} · 非原文转载，仅供交流参考，如有侵权请联系删除</footer>'''))


C, T, K, M, H = '#a3122a', '#0e6a70', '#1b1a17', '#8b8274', '#d39b1c'

# ============================ 01 封面 ============================
CARDS.append(('cover', f'''
<div class="mast"><span>指南解读</span><span>中华医学杂志 · 2026 年 12 月 · 第 106 卷第 44 期</span></div>
<div class="cv-kick">GUIDELINE READING · 34 条推荐意见</div>
<h1 class="cv-t">肥胖相关合并症<br>临床诊疗指南<br><span class="cv-y">（2026 版）</span><em>解读</em></h1>
<p class="cv-dek">管理目标从“减掉多少斤”，转向“改善了哪些合并症”。<br>8 类合并症的筛查、减重目标与用药，逐条拆开讲。</p>
<div class="cv-body">
  <div class="cv-st">
    <div><b>4.02<small>亿</small></b><span>我国超重及肥胖总人数（2023）</span></div>
    <div><b>200<small>余种</small></b><span>肥胖相关合并症</span></div>
    <div><b>90<small>%</small></b><span>肥胖症患者至少合并 1 种器官功能障碍或相关疾病</span></div>
  </div>
  <figure class="cv-fig"><img src="{img('wb')}"><figcaption><i class="sw" style="background:#e0475f"></i>内脏脂肪　<i class="sw" style="background:#4fb8de"></i>皮下脂肪　<i class="sw" style="background:#3fb8a0"></i>肌肉<br><small>全身 MRI 冠状面 · {CR_WB}</small></figcaption></figure>
</div>
<div class="cv-tags"><span>心血管</span><span>脂肪肝</span><span>2 型糖尿病</span><span>睡眠呼吸暂停</span><span>骨关节炎</span><span>多囊卵巢</span><span>高尿酸 / 痛风</span><span>胃食管反流</span></div>
<div class="cv-foot">{CITE} · 非原文转载，仅供交流参考，如有侵权请联系删除</div>'''))

# ============================ 02 背景 ============================
page('背景', '为什么要单独为“合并症”写一部指南',
     '肥胖是一种慢性病，<br>合并症才是真正的“账单”',
     '肥胖是多种慢病的“共同土壤”。新版指南把管理核心从“减重”移到“改善合并症和临床结局”',
     hbars([('超重', 36.9, '36.9%', T), ('肥胖', 20.1, '20.1%', C)], 45)
     + '<p class="src">我国成人超重和肥胖患病率（2023 年），合计 4.02 亿人</p>'
     + tb(['看什么', '标准', '提示'], [
         ['BMI', '≥24 kg/m² / ≥28 kg/m²', '超重 / 肥胖'],
         ['腰围', '男 ≥90 cm · 女 ≥85 cm', '腹型肥胖'],
         ['腰高比', '≥0.5', '腹型肥胖'],
         ['体脂率', '男 ≥25% · 女 ≥30%', '肥胖']])
     + note('容易被忽略的一类',
            'BMI 没到超重线，但<b class="u">内脏脂肪超标</b>（腹型肥胖），同样属于需要干预的对象。')
     + note('这份指南怎么来的',
            'GRADE 证据分级 + 2 轮 Delphi 专家函询；36 条预设意见修订为 <b>34 条</b>，同意率均 ≥75%，其中 13 条全票通过。', 'lt'))

# ============================ 03 机制 ============================
ORG = [('心血管', '内脏 / 心外膜脂肪 + 炎症'), ('脂肪肝', '游离脂肪酸涌入肝脏'), ('2 型糖尿病', '胰岛素抵抗，β 细胞超负荷'),
       ('睡眠呼吸暂停', '上气道狭窄 + 胸腹负荷'), ('骨关节炎', '机械负荷 + 代谢炎症'), ('多囊卵巢', '高胰岛素 ↔ 睾酮升高'),
       ('高尿酸 / 痛风', '肾脏尿酸排泄减少'), ('胃食管反流', '腹内压升高')]
chain = ''.join(f'<div class="ch"><b>{a}</b><span>{b}</span></div>' for a, b in [
    ('① 脂肪组织重塑', '脂肪细胞肥大、血管生成受限、纤维化、缺氧'),
    ('② 脂毒性', '游离脂肪酸进入循环，沉积在肝脏、肌肉'),
    ('③ 胰岛素抵抗', '代谢紊乱的核心枢纽'),
    ('④ 慢性低度炎症', '巨噬细胞浸润，炎症因子随血流到达全身')])
page('机制', '肥胖如何牵连全身',
     '脂肪不是“仓库”，<br>而是会发炎的器官',
     '内脏脂肪功能失调，经四步链条把问题扩散到多个系统',
     f'<div class="chain">{chain}</div>'
     + '<div class="org">' + ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in ORG) + '</div>'
     + note('“临床肥胖”是什么',
            '由体内过多脂肪<b class="u">直接引发组织或器官功能异常</b>的慢性、全身性疾病。从病理层面干预肥胖，合并症才会随之改善。'))

# ============================ 04 诊疗路径 + 用药矩阵 ============================
P, Q = '<i class="dt p"></i>', '<i class="dt q"></i>'
MX = [('糖尿病前期', '预防进展', P, P, P, Q, '奥利司他' + Q),
      ('2 型糖尿病', '降糖', P, P, P, P, ''),
      ('高血压', '降压', P, P, P, Q, '埃诺格鲁肽' + P),
      ('ASCVD', '减少 MACE', P, Q, '', Q, ''),
      ('HFpEF', '减少心衰事件', P, Q, '', '', ''),
      ('MASH', '改善 MASH', P, Q, Q, Q, ''),
      ('OSA', '降低 AHI', '', P, '', Q, ''),
      ('骨关节炎', '减轻疼痛', P, Q, '', Q, ''),
      ('多囊卵巢', '生殖与代谢', '', Q, '', Q, '')]
flow = ('<div class="flow">'
        '<div class="fb">筛查评估<small>BMI · 腰围 · 体成分 + 合并症严重程度 + 器官功能 + 意愿与可及性</small></div><i class="ar">→</i>'
        '<div class="fb dk">基础管理 + 药物<small>营养 · 运动 · 行为支持 · 睡眠与心理</small></div><i class="ar">→</i>'
        '<div class="fb">3~6 个月复评<small>体重 + 合并症结局</small></div></div>'
        '<div class="fork"><div><b>达到个体化目标</b>维持生活方式与有效方案，长期随访</div>'
        '<div class="rd"><b>未达标 / 高风险</b>评估依从性、疗效、耐受性，强化或调整，进入下一周期</div></div>')
page('路径', '原文图 1 重绘',
     '一个循环 + 一张用药表',
     '先评估，再干预，3~6 个月复评一次；药物按合并症挑“有证据”的',
     flow
     + tb(['合并症', '目标', '司美格鲁肽', '替尔泊肽', '玛仕度肽', '利拉鲁肽', '其他'],
          [list(r) for r in MX], 'mx')
     + '<p class="lg"><i class="dt p"></i>优先推荐：高质量证据支持且获益明确　<i class="dt q"></i>可能获益：证据尚不充分</p>'
     + note('', '合并高尿酸 / 痛风或胃食管反流者，目前尚无 GLP-1RA 类药物的大型临床研究；仅玛仕度肽和埃诺格鲁肽在超重、肥胖患者中显示出降尿酸作用。', 'lt'))

# ============================ 05 剂量效应 ============================
RG = [('预防糖尿病', 4, 10, T), ('改善血脂', 4, 17, T), ('降低血压', 5, 18, T), ('PCOS', 5, 18, T),
      ('促进血糖管理 → 糖尿病缓解', 5, 25, 'split'), ('MAFLD', 10, 24, C), ('OSA', 10, 17, C),
      ('HFpEF', 10, 23, C), ('CVD 与心血管结局', 10, 23, C)]
x0, x1, W0 = 250, 960, 25
sx = lambda v: x0 + (x1 - x0) * v / W0
svg = [f'<svg viewBox="0 0 1000 {90 + 62 * len(RG)}" class="rgs">']
for v in range(0, 26, 5):
    svg.append(f'<line x1="{sx(v):.0f}" y1="40" x2="{sx(v):.0f}" y2="{70 + 62 * len(RG)}" stroke="#c9bca6" stroke-width="{3 if v in (5, 10, 15) else 1.4}" stroke-dasharray="{"" if v in (5, 10, 15) else "4 6"}"/>'
               f'<text x="{sx(v):.0f}" y="28" text-anchor="middle" font-size="26" font-weight="700" fill="{C if v in (5, 10, 15) else M}">{v}%</text>')
for i, (lab, a, b, c) in enumerate(RG):
    y = 66 + 62 * i
    svg.append(f'<text x="0" y="{y + 24}" font-size="25" font-weight="700" fill="#1b1a17">{lab.split(" → ")[0] if c == "split" else lab}</text>')
    if c == 'split':
        svg.append(f'<rect x="{sx(a):.0f}" y="{y}" width="{sx(15) - sx(a):.0f}" height="34" fill="{T}" opacity=".55"/>'
                   f'<rect x="{sx(15):.0f}" y="{y}" width="{sx(b) - sx(15):.0f}" height="34" fill="{C}"/>'
                   f'<text x="{sx(15) + 12:.0f}" y="{y + 25}" font-size="22" font-weight="700" fill="#fff">糖尿病缓解</text>')
    else:
        svg.append(f'<rect x="{sx(a):.0f}" y="{y}" width="{sx(b) - sx(a):.0f}" height="34" fill="{c}" opacity="{.55 if c == T else 1}"/>')
svg.append('</svg>')
page('剂量效应', '原文图 2 重绘',
     '减得越多，获益越多：<br>每种合并症有自己的“门槛”',
     '获益是连续的。约 5% 起，血糖、血压、血脂、PCOS 开始改善；约 10% 起，肝脏、睡眠呼吸和心脏获益显现',
     ''.join(svg)
     + '<div class="tier">'
       '<div><b>5%~10%</b>代谢指标与合并症症状显著改善</div>'
       '<div><b>10%~15%</b>2 型糖尿病缓解、MASH 缓解、OSA 明显减轻</div>'
       '<div class="dk"><b>&gt;15%</b>逆转肝纤维化、降低 MACE、改善关节功能与生殖结局</div></div>'
     + '<p class="src">条形起止位置依据原文图 2 目测重绘，为示意；分层获益依据指南“总结与展望”。</p>')

# ============================ 06 CVD · 推荐 ============================
page('第 1 类', '心血管疾病（CVD）',
     '心血管：先量腰围，<br>再看内脏脂肪',
     '同样的 BMI，内脏脂肪多的人心血管风险可以完全不同',
     cols(f'<figure class="fig"><div class="fi"><img src="{img("vat")}"></div><figcaption>红＝内脏脂肪，蓝＝皮下脂肪。CVD 风险主要跟着“红色”走 <i>{CR_VAT}</i></figcaption></figure>',
          '<div class="gauge"><h4>腰围红线</h4>'
          '<div class="gz"><span>男</span><i class="ok">&lt;85</i><i class="wa">85~90<small>警惕</small></i><i class="bd">≥90<small>须减重</small></i></div>'
          '<div class="gz"><span>女</span><i class="ok">&lt;80</i><i class="wa">80~85<small>警惕</small></i><i class="bd">≥85<small>须减重</small></i></div>'
          '<p>单位 cm。HFpEF 患者利钠肽水平偏低，建议诊断切点下调约 50%。</p></div>', cls='w55')
     + recs((1, '所有肥胖合并 CVD 患者，以<b class="u">控制腰围</b>为核心目标（男 &lt;90 cm，女 &lt;85 cm），积极减少内脏脂肪。', '1A'),
            (2, '已合并 ASCVD 的超重及肥胖患者，推荐<b>司美格鲁肽</b>，降低主要不良心血管事件（MACE）风险。', '1A'),
            (3, '合并 HFpEF 的肥胖患者，推荐<b>司美格鲁肽、替尔泊肽</b>，改善心衰症状及身体功能。', '2A'),
            (4, '合并心房颤动者，把<b>减重</b>纳入综合危险因素管理；观察性证据提示减重与症状改善、心脏负荷降低相关。', '1B')))

# ============================ 07 CVD · 证据 ============================
page('第 1 类', '心血管疾病 · 证据与生活方式',
     '三项研究，<br>撑起心血管获益',
     '减重药的价值不只在体重秤上',
     hbars([('SELECT<small>司美格鲁肽 · ASCVD 无糖尿病</small>', 20, 'MACE ↓20%', C),
            ('STEP-HFpEF 汇总<small>司美格鲁肽 · HFpEF</small>', 31, '心衰事件复合风险 ↓31%', C),
            ('SUMMIT<small>替尔泊肽 · HFpEF</small>', 38, '心衰恶化复合风险 ↓38%', C)], 50, cls='tall')
     + stats(('16.6', '分', 'STEP-HFpEF：KCCQ-CSS 改善（安慰剂 8.7 分）'),
             ('6', '倍', '房颤患者减重 ≥10%，无房颤生存概率提高近 6 倍'),
             ('第四', '支柱', '体重管理已成为心率节律控制、抗凝之后的房颤管理支柱'))
     + cols(note('吃', '减重期每日能量缺口 <b>500~750 kcal</b>；地中海饮食可降低 MACE 风险。晚期心衰处于分解代谢状态者，避免或极其慎重地限制饮食。'),
            note('动', '每周 5~7 天中高强度有氧，每次 ≥30 min，另加 2~3 次抗阻；达标后每周 <b>200~300 min</b> 中等强度有氧，用于长期维持。'))
     + note('', '奥利司他心血管证据不足，确诊 CVD 者慎用。各类减重药都不能单打独斗，须同步规范生活方式；停药后多见体重回升。', 'lt'))

# ============================ 08 MASLD · 筛查 ============================
us = ''.join(f'<div><img src="{img("us_" + k)}"><b>{t}</b></div>' for k, t in zip('abcd', ['0 度', 'Ⅰ 度', 'Ⅱ 度', 'Ⅲ 度']))
page('第 2 类', '代谢相关脂肪性肝病（MASLD）',
     '脂肪肝：<br>超重了，就该查一查',
     '肥胖人士中约 7 成合并脂肪肝；亚洲人即使 BMI 不高，腰围超标也可能发病',
     hbars([('全国成人', 30.4, '30.4%', M), ('超重', 42.5, '42.5%', T), ('肥胖', 68.4, '68.4%', C)], 80)
     + f'<figure class="fig us"><div class="usg">{us}</div><figcaption>超声分级示例：肝实质回声逐级增强、深部回声衰减、血管与膈肌显示变模糊 <i>{CR_US}</i></figcaption></figure>'
     + recs((5, '所有超重和肥胖患者都建议做 <b>MASLD 筛查</b>，腹部超声是普及度很高的一线方法。', '2A'),
            (6, '进一步做定量或半定量评估：<b>MRI-PDFF</b>、瞬时弹性成像 CAP 或超声衰减参数 UAP。', '2A')))

# ============================ 09 MASLD · 纤维化与目标 ============================
page('第 2 类', 'MASLD · 纤维化分层与减重目标',
     '先用 FIB-4 分流，<br>再定“1 年减 10%”',
     '2 型糖尿病是脂肪肝进展为纤维化的首要推手',
     '<div class="fib"><div class="f0"><b>FIB-4 &lt;1.30</b>低风险 · 基层或内分泌科管理，每 2~3 年复查</div>'
     '<div class="f1"><b>1.30~2.67</b>（&gt;65 岁：1.30~2.00）· 加做瞬时弹性成像或磁共振弹性成像</div>'
     '<div class="f2"><b>&gt;2.67</b>（&gt;65 岁：&gt;2.00）· 进展期纤维化风险高，转诊肝病专科</div></div>'
     + '<div class="lad"><div><b>≥5%</b>肝脂肪减少</div><div><b>7%~10%</b>改善 MASH</div><div class="dk"><b>&gt;10%</b>可能逆转纤维化</div></div>'
     + recs((7, '合并 2 型糖尿病或代谢综合征者，首选 <b>FIB-4 + 瞬时弹性成像</b>筛查肝纤维化。', '1A'),
            (8, '肥胖合并 MASLD，设定 <b class="u">1 年内减重 ≥10%</b> 的目标。', '2B'),
            (9, '司美格鲁肽可改善肝脏组织学，减轻脂肪性肝炎、缓解纤维化。', '1A'),
            (10, '替尔泊肽可改善 MASH 组织学活动度。', '2B'),
            (11, '玛仕度肽、司美格鲁肽、替尔泊肽可显著减少肝脏脂肪含量。', '2B'),
            (12, 'BMI ≥32.5 kg/m² 且合并 MASLD，可考虑<b>代谢术式</b>。', '2B'))
    )

# ============================ 10 T2DM ============================
page('第 3 类', '2 型糖尿病（T2DM）',
     '糖尿病：体重和血糖，<br>放在同一个位置',
     '肥胖与 2 型糖尿病互为因果；减重 10~15 kg，病程较短者 64%~86% 可实现缓解',
     recs((13, '肥胖合并 T2DM，体重管理与血糖控制<b class="u">同等重要</b>；目标 BMI &lt;24 kg/m² 或体重下降 ≥10%。', '1A'),
          (14, '降糖药优先选<b>有减重证据</b>的：司美格鲁肽、替尔泊肽、玛仕度肽。', '1A'))
     + hbars([('STEP 2<small>司美格鲁肽 2.4 mg</small>', 10.6, '体重 −10.6% · HbA1c −1.9%', T),
              ('SURMOUNT-2<small>替尔泊肽 10 mg</small>', 13.4, '体重 −13.4%', C),
              ('SURMOUNT-2<small>替尔泊肽 15 mg</small>', 15.7, '体重 −15.7% · HbA1c −2.1%', C)], 20, cls='tall')
     + stats(('81', '%', 'STEP 10：糖尿病前期经司美格鲁肽后血糖恢复正常（对照 14%）'),
             ('23~29', '%', 'STAMPEDE：代谢术式后 5 年 HbA1c ≤6.0%'))
     + note('代谢术式门槛', 'BMI ≥32.5 kg/m² 强烈推荐；BMI ≥27.5 kg/m² 且生活方式和药物控糖不佳者推荐。术后 1 年以上留意高碳水餐后低血糖。'))

# ============================ 11 OSA ============================
page('第 4 类', '阻塞性睡眠呼吸暂停（OSA）',
     '打鼾憋醒：<br>减重是基础方案',
     '超重与肥胖人士中 OSA 患病率约 31.5%，两者互相加重',
     '<div class="dv"><div><b class="neg">−26%</b><span>体重 −10%<br>AHI 对应下降</span></div>'
     '<div><b class="pos">+32%</b><span>体重 +10%<br>AHI 对应上升</span></div>'
     '<div><b class="neg">−57%</b><span>BMI −20%<br>AHI 下降（荟萃分析）</span></div></div>'
     + recs((15, '所有肥胖患者常规做 <b>OSA 风险评估</b>（STOP-Bang、改良 Berlin、Epworth 嗜睡量表），高危者行多导睡眠监测。', '1A'),
            (16, '减重 <b class="u">≥10%</b> 可显著降低 AHI，作为 OSA 的基础方案。', '1A'),
            (17, '合并肥胖的中重度 OSA，推荐<b>替尔泊肽</b>改善 AHI，部分可达缓解。', '2B'),
            (18, 'BMI ≥35 kg/m² 且不耐受气道正压（PAP）者，强烈推荐转诊评估代谢术式。', '2B'))
     + cols(note('SURMOUNT-OSA', '替尔泊肽 52 周：<b>42.2%~50.2%</b> 达到临床缓解或轻度无症状 OSA；体重下降 18.1%~20.1%。'),
            note('别忘了', '无创 PAP 仍是一线；重度 OSA 单靠减重起效慢，需联合 PAP。侧卧睡姿、戒烟酒、规律作息作为辅助。')))

# ============================ 12 OA ============================
page('第 5 类', '骨关节炎（OA）',
     '膝髋关节痛：<br>机械负荷 + 代谢炎症',
     '体重压在关节上，脂肪因子还在关节里“点火”',
     cols(note('机械负荷', '关节负重增加 → 软骨磨损、半月板及韧带负荷异常'),
          note('代谢炎症', '瘦素 / 脂联素失衡、胰岛素抵抗、血脂异常 → 滑膜炎症、软骨基质降解'))
     + recs((19, '肥胖合并膝或髋 OA，都应<b>减重</b>：5%~10% 为初始目标，&gt;10% 进一步改善症状和功能。', '1A'),
            (20, '<b>司美格鲁肽</b>可减轻体重并改善 WOMAC 疼痛及功能评分（STEP 9）。', '2B'),
            (21, '镇痛优先<b>外用 NSAID</b>；口服 NSAID 先评估心血管、肾脏、胃肠道风险。', '2B'),
            (22, 'BMI ≥32.5 kg/m² 合并重度 OA，关节置换前可评估代谢术式以改善预后。', '2C'))
     + '<div class="steps3"><div><b>早期</b>健康教育 + 饮食控制 + 有氧与肌力训练</div>'
       '<div><b>中度</b>加用药物减重 + 外用 NSAID</div><div class="dk"><b>重度</b>代谢术式 / 关节置换</div></div>'
     + note('', '疗效看 WOMAC、疼痛评分、步行距离、镇痛药用量，不只看体重。水中运动、骑车、太极拳、八段锦等低冲击运动更合适。', 'lt'))

# ============================ 13 PCOS ============================
cyc = ('<svg viewBox="0 0 1000 300" class="cyc">'
       '<defs><marker id="ah" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="#a3122a"/></marker></defs>'
       + ''.join(f'<g><rect x="{x}" y="{y}" width="260" height="84" rx="4" fill="{f}"/><text x="{x + 130}" y="{y + 52}" text-anchor="middle" font-size="30" font-weight="700" fill="{tc}">{t}</text></g>'
                 for x, y, t, f, tc in [(20, 20, '肥胖 · 内脏脂肪', '#1b1a17', '#fff'), (720, 20, '胰岛素抵抗', '#0e6a70', '#fff'),
                                        (720, 196, '睾酮升高', '#a3122a', '#fff'), (20, 196, '排卵障碍', '#e9dfcd', '#1b1a17')])
       + '<line x1="290" y1="62" x2="710" y2="62" stroke="#a3122a" stroke-width="4" marker-end="url(#ah)"/>'
       + '<line x1="850" y1="110" x2="850" y2="186" stroke="#a3122a" stroke-width="4" marker-end="url(#ah)"/>'
       + '<line x1="710" y1="238" x2="290" y2="238" stroke="#a3122a" stroke-width="4" marker-end="url(#ah)"/>'
       + '<line x1="150" y1="186" x2="150" y2="110" stroke="#a3122a" stroke-width="4" stroke-dasharray="8 8" marker-end="url(#ah)"/>'
       + '<text x="500" y="48" text-anchor="middle" font-size="22" fill="#6e665b">高胰岛素血症</text>'
       + '<text x="500" y="226" text-anchor="middle" font-size="22" fill="#6e665b">下丘脑-垂体-卵巢轴受干扰</text>'
       + '<text x="500" y="150" text-anchor="middle" font-size="30" font-weight="900" fill="#a3122a">恶性循环</text></svg>')
page('第 6 类', '多囊卵巢综合征（PCOS）',
     '多囊卵巢：<br>无论想不想怀孕，先管体重',
     '全球约 10%~13% 女性受影响；减重 5%~10% 即可改善月经、排卵与糖脂代谢',
     cyc
     + recs((23, '确诊时即做 <b>OGTT</b>、胰岛功能、血脂和血压评估。', '2B'),
            (24, '无论生育意愿如何，<b>生活方式干预</b>都是一线方案，目标体重减轻 &gt;5%。', '1A'),
            (25, 'GLP-1RA 联合双胍类（metformin），控体重和改善排卵优于单药。', '2B'),
            (26, '重度肥胖可考虑代谢术式，<b class="u">术后至少避孕 1 年</b>。', '2C'))
     + tb(['抓手', '建议'], [['体成分', '内脏脂肪面积 &lt;80 cm²；蛋白质 1.0~1.5 g/(kg·d)，配合抗阻防掉肌肉'],
                             ['运动', '每周 150~300 min 中等强度，加 2~3 次抗阻'],
                             ['双胍类', '合并胰岛素抵抗或糖调节受损时，1000~2500 mg/d']]))

# ============================ 14 高尿酸 / 痛风 ============================
page('第 7 类', '高尿酸血症与痛风',
     '高尿酸：<br>减重要慢，别饿出痛风',
     'BMI 每升高 1 kg/m²，高尿酸血症风险约升 8%，痛风风险约升 5%',
     recs((27, '肥胖患者常规查血尿酸；合并肥胖、2 型糖尿病或代谢综合征属于<b class="u">“高危高尿酸血症”</b>，须积极干预。', '1A'),
          (28, '减重速度<b>每周 0.5~1.0 kg</b>，避免极低热量饮食诱发痛风急性发作。', '1B'),
          (29, '生活方式干预 3~6 个月仍不达标的高危肥胖患者，启用降尿酸药（别嘌醇、非布司他等）。', '1A'),
          (30, '在生活方式基础上，可联合 GLP-1RA 及多靶点激动剂降低血尿酸。', '2B'))
     + '<div class="ua"><div><b>&gt;420</b>诊断线<small>非同日 2 次空腹</small></div><div><b>&lt;360</b>一般肥胖者目标</div>'
       '<div class="dk"><b>&lt;300</b>合并痛风 / 尿酸性肾病 / 肾结石 / CVD</div></div><p class="src">单位：μmol/L</p>'
     + cols(note('为什么不能饿', '严格节食产生的酮体会竞争性抑制肾脏排尿酸，血尿酸可能<b>不降反升</b>。'),
            note('喝什么', '心肾功能正常者每日尿量 2000~3000 ml；远离含糖、含果糖饮料；不喝啤酒、黄酒和烈酒。'))
     + note('', '玛仕度肽：GLORY-1 48 周血尿酸较基线 −36.70 μmol/L（安慰剂 +7.91）；GLORY-2 9 mg 60 周 −86.10 μmol/L。代谢术式后早期尿酸可一过性升高。', 'lt'))

# ============================ 15 GERD ============================
press = ('<svg viewBox="0 0 1000 250" class="press">'
         '<rect x="10" y="20" width="230" height="200" fill="#1b1a17"/><text x="125" y="110" text-anchor="middle" font-size="30" font-weight="700" fill="#fff">内脏脂肪</text><text x="125" y="150" text-anchor="middle" font-size="30" font-weight="700" fill="#fff">堆积</text>'
         '<text x="285" y="132" font-size="46" fill="#a3122a">→</text>'
         '<rect x="350" y="20" width="230" height="200" fill="#a3122a"/><text x="465" y="110" text-anchor="middle" font-size="30" font-weight="700" fill="#fff">腹内压</text><text x="465" y="150" text-anchor="middle" font-size="30" font-weight="700" fill="#fff">升高</text>'
         '<text x="625" y="132" font-size="46" fill="#a3122a">→</text>'
         '<rect x="690" y="20" width="300" height="200" fill="#e9dfcd"/><text x="840" y="100" text-anchor="middle" font-size="28" font-weight="700" fill="#1b1a17">跨膈压差变大</text><text x="840" y="146" text-anchor="middle" font-size="28" font-weight="700" fill="#1b1a17">胃内容物被“推”</text><text x="840" y="186" text-anchor="middle" font-size="28" font-weight="700" fill="#1b1a17">回食管</text></svg>')
page('第 8 类', '胃食管反流病（GERD）',
     '烧心反流：<br>问题出在肚子里的压力',
     '近 20 年我国 GERD 患病率从 6.0% 升至 10.6%；中心性肥胖是关键推手',
     press
     + recs((31, '肥胖（尤其腹型肥胖）患者常规筛查 GERD：<b>烧心、反流、慢性咳嗽</b>等。', '2B'),
            (32, '减重 <b class="u">5%~10%</b> 可显著缓解症状，减少质子泵抑制剂用量。', '1A'),
            (33, '睡前 3 h 内不进食，<b>床头抬高 15~20 cm</b>，推荐地中海饮食。', '2B'),
            (34, '术前已有严重 GERD 或巴雷特食管的肥胖患者，减重术式优先 <b>Roux-en-Y 胃旁路</b>，而非袖状胃切除。', '2B'))
     + cols(note('不典型表现', '部分患者只有慢性咳嗽、哮喘样症状或咽部异物感，容易漏掉。'),
            note('药物', '质子泵抑制剂或钾离子竞争性酸阻滞剂为首选，疗程 4~8 周；促动力药只作辅助。')))

# ============================ 16 老年 + 肌少型肥胖 ============================
page('特殊对象', '65 岁以上 · 肌肉减少性肥胖',
     '老年人减重：<br>减脂，更要保肌',
     '多病共存、衰弱、肌少症、骨质疏松、多重用药，让“减多少”必须让位于“减什么”',
     '<div class="pri"><div><b>减脂</b>为基础</div><div class="dk"><b>保肌</b>为核心</div><div><b>功能</b>为导向</div></div>'
     + tb(['环节', '要点'], [
         ['评估', 'BMI 之外，加腰围、腰臀比；用生物电阻抗或双能 X 线测体脂率与肌肉量；疑似肌少症再测肌力和躯体功能'],
         ['吃', '适度能量限制，同时保证充足优质蛋白和微量营养素，避免单纯低热量饮食'],
         ['动', '阻力训练 + 有氧 + 平衡训练，减少肌肉量和功能下滑'],
         ['用药', '针对合并症选有获益证据的药物；<b>小剂量起始</b>，密切观察不良反应'],
         ['术式', '多学科评估器官功能和耐受力，权衡获益与风险后谨慎实施']])
     + stats(('&lt;7.0', 'kg/m²', '男性 ASMI 肌少症临界值（生物电阻抗）'),
             ('&lt;5.7', 'kg/m²', '女性 ASMI 肌少症临界值'),
             ('≈3∶1', '', '肌少型肥胖可选减脂肪 ∶ 减瘦体重接近 3∶1 的药物'))
     + note('', '肌少型肥胖目前尚无专门获批药物，营养 + 运动 + 心理综合干预是主线；老年减重药的肌肉、骨骼、衰弱等长期证据仍有限，需动态评估。', 'lt'))

# ============================ 17 用药注意 ============================
page('用药须知', '减重药不良反应 · 妊娠前后 · 围术期',
     '用减重药之前，<br>先过这几道关',
     'GLP-1RA 类不良反应以恶心、呕吐等胃肠反应为主，多为轻中度、一过性',
     tb(['关口', '怎么做'], [
         ['胆囊', '起始前评估胆囊并发症风险；用药中疑似胆囊炎、胆石症及时检查'],
         ['胰腺炎', 'TG ≥5.65 mmol/L 先把 TG 降下来再用药；疑似胰腺炎<b>暂停</b>，确诊则<b>停用</b>'],
         ['MTC / MEN2', '髓样癌或多发性内分泌腺瘤病 2 型的个人或家族史，属于禁忌证'],
         ['低血糖', '与磺脲类或胰岛素联用时风险增加'],
         ['妊娠', '计划妊娠或已妊娠<b>立即停药</b>；孕期以饮食和运动为主；哺乳期不推荐，哺乳结束后可启用'],
         ['术前', 'BMI ≥37.5 kg/m² 建议术前先减 5%~10%；长效 GLP-1RA 术前 1~3 周暂停，短效可在手术当日或前日停'],
         ['术后', '减重不足或反弹者，充分评估后可启用 GLP-1RA 类，减少二次术式风险']], 'wide')
     + stats(('79.1', '%', '术后早期联用司美格鲁肽 2.4 mg，总体重减轻 ≥30%（对照 52.7%）'),
             ('2/3', '', '停用 GLP-1RA 1 年内，多数人反弹约三分之二的已减体重')))

# ============================ 18 总结 ============================
SUM = [('定性', '肥胖是以慢性低度炎症、胰岛素抵抗、脂肪组织功能障碍为核心的慢性、复发性、进行性疾病，体重管理与控糖、控压、调脂同等重要。'),
       ('分层目标', '5%~10% 改善代谢与症状；10%~15% 缓解糖尿病、MASH、减轻 OSA；&gt;15% 逆转纤维化、降低 MACE。'),
       ('药物', '确诊超重 / 肥胖合并症，尽早起始有器官获益证据的药物；获益依赖持续用药，按慢病长期管理。'),
       ('术式', '重度肥胖或合并糖尿病、重度 OSA、进展期纤维化者，代谢术式仍是持久有效的选择，术后终身随访。'),
       ('多病共存', '不简单叠加单病种方案，先处理危及生命或影响功能的问题，选能同时改善多种合并症的干预，多学科协作。')]
page('总结', '把 34 条推荐收进一张卡',
     '五句话读完这部指南',
     '收藏这一张，复诊前对照看',
     '<div class="sum">' + ''.join(f'<div><em>{i:02d}</em><b>{a}</b><p>{b}</p></div>' for i, (a, b) in enumerate(SUM, 1)) + '</div>'
     + stats(('34', '条', '推荐意见'), ('8', '类', '重点合并症'), ('3~6', '月', '复评周期')))

CSS = '''
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Regular.otf);font-weight:400}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Medium.otf);font-weight:500}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Bold.otf);font-weight:700}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Black.otf);font-weight:900}
@font-face{font-family:R;src:url(file://{FONTS}/NotoSerifSC-Regular.otf);font-weight:400}
@font-face{font-family:R;src:url(file://{FONTS}/NotoSerifSC-SemiBold.otf);font-weight:600}
@font-face{font-family:R;src:url(file://{FONTS}/NotoSerifSC-Bold.otf);font-weight:700}
@font-face{font-family:R;src:url(file://{FONTS}/NotoSerifSC-Black.otf);font-weight:900}
:root{--p:#f3ece0;--p2:#e9dfcd;--k:#1b1a17;--c:#a3122a;--t:#0e6a70;--m:#6e665b;--l:#c9bca6}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#888;font-family:S,sans-serif;color:var(--k)}
.card{width:1080px;height:1440px;background:var(--p);display:flex;flex-direction:column;overflow:hidden;position:relative;font-size:calc(28px*var(--fs,1));line-height:1.55;--fs:1}
.mast{display:flex;justify-content:space-between;align-items:flex-end;margin:0 64px;padding:34px 0 12px;border-top:10px solid var(--k);border-bottom:1.5px solid var(--k);font-family:R;font-weight:700;font-size:21px;letter-spacing:1px;flex:none}
.card:not(.cover) .mast{border-top:0;padding-top:40px}
.pg{font-family:S;font-variant-numeric:tabular-nums;color:var(--m);font-weight:500}
.kick{margin:30px 64px 0;font-size:22px;font-weight:700;color:var(--c);letter-spacing:2px;display:flex;align-items:center;gap:14px;flex:none}
.kick em{font-style:normal;background:var(--c);color:#fff;padding:2px 14px;letter-spacing:1px}
.h1{margin:16px 64px 0;font-family:R;font-weight:900;font-size:62px;line-height:1.2;letter-spacing:-1px;flex:none}
.dek{margin:14px 64px 0;font-family:R;font-size:27px;line-height:1.5;color:var(--m);flex:none;padding-bottom:20px;border-bottom:1px solid var(--l)}
main{flex:1;display:flex;flex-direction:column;gap:16px;padding:24px 64px 0;min-height:0}
footer{font-size:14.5px;color:var(--m);margin:12px 64px 28px;border-top:1.5px solid var(--k);padding-top:9px;line-height:1.45;flex:none}
b.u,.u{background:linear-gradient(transparent 62%,rgba(163,18,42,.22) 62%)}
.src{font-size:.66em;color:var(--m);margin-top:-8px}
/* rec */
.recs{display:flex;flex-direction:column;border-top:2px solid var(--k)}
.rec{display:grid;grid-template-columns:110px 1fr;gap:14px;padding:12px 0;border-bottom:1px solid var(--l)}
.rn{font-family:R;font-weight:900;font-size:2em;line-height:1;color:var(--c);font-variant-numeric:tabular-nums}
.rn small{display:block;font-family:S;font-size:.3em;font-weight:700;letter-spacing:2px;color:var(--m);margin-bottom:6px}
.rt p{display:inline;line-height:1.5}
.gd{display:inline-block;margin-left:10px;font-size:.66em;font-weight:900;padding:0 8px;line-height:1.5;border:2px solid var(--k);vertical-align:2px}
.gd.g1{background:var(--k);color:#fff}
.gdt{font-size:.6em;color:var(--m);margin-left:8px;vertical-align:2px;white-space:nowrap}
/* notes */
.nb{background:var(--p2);border-left:6px solid var(--c);padding:12px 18px;font-size:.92em;line-height:1.5}
.nb h4{font-family:R;font-weight:900;font-size:1.06em;margin-bottom:4px}
.nb.lt{background:none;border-left:0;border-top:1px dashed var(--m);padding:10px 0 0;color:var(--m);font-size:.8em}
.cols{display:grid;gap:18px}.cols.c2{grid-template-columns:1fr 1fr}.cols.w55{grid-template-columns:1.1fr .9fr;align-items:stretch}
.cols>div{display:flex;flex-direction:column;gap:14px}.cols>div>.nb{flex:1}
/* stats */
.stats{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;border-top:2px solid var(--k);border-bottom:1px solid var(--l)}
.stats>div{padding:12px 16px 12px 0}.stats>div+div{padding-left:18px;border-left:1px solid var(--l)}
.stats b{display:block;font-family:R;font-weight:900;font-size:2.1em;line-height:1.05;color:var(--c);letter-spacing:-1px}
.stats b small{font-size:.42em;margin-left:4px;letter-spacing:0;color:var(--k)}
.stats span{font-size:.7em;color:var(--m);line-height:1.4;display:block;margin-top:4px}
/* tables */
.tb{width:100%;border-collapse:collapse;font-size:.88em}
.tb th{text-align:left;font-size:.78em;letter-spacing:1px;color:var(--m);border-bottom:2px solid var(--k);padding:6px 10px 6px 0;font-weight:700}
.tb td{border-bottom:1px solid var(--l);padding:9px 10px 9px 0;vertical-align:top;line-height:1.45}
.tb td:first-child{font-weight:700;white-space:nowrap;font-family:R;font-weight:900}
.tb.mx{font-size:.8em}.tb.mx td,.tb.mx th{text-align:center;padding:7px 4px;vertical-align:middle}
.tb.mx td:first-child,.tb.mx th:first-child{text-align:left}.tb.mx td:nth-child(2){font-family:S;font-weight:400;color:var(--m);font-size:.86em;text-align:left;white-space:nowrap}
.tb.mx td:last-child{font-size:.8em;white-space:nowrap}
.dt{display:inline-block;width:.8em;height:.8em;border-radius:50%;vertical-align:-1px}
.dt.p{background:var(--c)}.dt.q{border:2.5px solid var(--t)}
.tb.mx td:last-child .dt{margin-left:4px}
.lg{font-size:.7em;color:var(--m);margin-top:-6px}.lg .dt{margin:0 6px 0 0}.lg .dt.q{margin-left:20px}
/* hbars */
.hbars{display:flex;flex-direction:column;gap:12px}
.hb{display:grid;grid-template-columns:200px 1fr auto;align-items:center;gap:14px}
.hbars.tall .hb{grid-template-columns:300px 1fr auto}
.hl{font-family:R;font-weight:900;line-height:1.2}.hl small{display:block;font-family:S;font-weight:400;font-size:.62em;color:var(--m)}
.ht{height:34px;background:rgba(0,0,0,.05)}.ht i{display:block;height:100%}
.hb>b{font-family:R;font-weight:900;font-size:1.02em;white-space:nowrap}
/* figures */
.fig{display:flex;flex-direction:column}
.fig .fi{height:min(var(--fh,360px),430px);overflow:hidden;background:#111}
.fig img{width:100%;height:100%;object-fit:cover;display:block}
.fig figcaption{font-size:.66em;color:var(--m);margin-top:8px;line-height:1.45}
.fig figcaption i{display:block;font-style:normal;font-size:.9em;opacity:.8}
.usg{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.usg div{position:relative;height:min(var(--fh,220px),300px);overflow:hidden;background:#000}
.usg img{width:100%;height:100%;object-fit:cover}
.usg b{position:absolute;left:0;top:0;background:var(--c);color:#fff;padding:2px 12px;font-size:.8em}
/* gauge */
.gauge{background:var(--p2);padding:16px 18px;display:flex;flex-direction:column;gap:12px;flex:1}
.gauge h4{font-family:R;font-weight:900;font-size:1.1em}
.gz{display:grid;grid-template-columns:40px 1fr 1fr 1fr;gap:4px;align-items:stretch}
.gz span{font-family:R;font-weight:900;align-self:center}
.gz i{font-style:normal;text-align:center;padding:6px 2px;font-weight:700;font-size:.88em;line-height:1.2}
.gz i small{display:block;font-size:.72em;font-weight:400}
.gz .ok{background:#fff;color:var(--t)}.gz .wa{background:#e8c27a}.gz .bd{background:var(--c);color:#fff}
.gauge p{font-size:.7em;color:var(--m);line-height:1.45}
/* mech */
.chain{display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:2px solid var(--k)}
.ch{padding:12px 16px 12px 0;border-bottom:1px solid var(--l)}.ch:nth-child(even){padding-left:18px;border-left:1px solid var(--l)}
.ch b{display:block;font-family:R;font-weight:900;color:var(--c);font-size:1.02em;line-height:1.3}
.ch span{font-size:.76em;color:var(--m);line-height:1.45;display:block;margin-top:6px}
.org{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.org div{background:#fff;padding:12px 16px;border-left:5px solid var(--t)}
.org b{font-family:R;font-weight:900;display:block;line-height:1.3}.org span{font-size:.78em;color:var(--m)}
/* path */
.flow{display:flex;align-items:stretch;gap:8px}
.fb{flex:1;background:#fff;border:2px solid var(--k);padding:10px 14px;font-family:R;font-weight:900;line-height:1.3}
.fb small{display:block;font-family:S;font-weight:400;font-size:.66em;color:var(--m);margin-top:4px;line-height:1.4}
.fb.dk{background:var(--k);color:#fff}.fb.dk small{color:#cfc6b8}
.ar{font-style:normal;align-self:center;color:var(--c);font-weight:900;font-size:1.3em}
.fork{display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:.8em;line-height:1.45}
.fork div{border-top:4px solid var(--t);padding-top:8px}.fork div.rd{border-color:var(--c)}
.fork b{display:block;font-family:R;font-weight:900;font-size:1.1em}
/* dose */
.rgs{width:100%;height:auto;font-family:S}
.tier{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}
.tier div{background:#fff;padding:12px 14px;font-size:.8em;line-height:1.45;border-top:5px solid var(--t)}
.tier div.dk{border-color:var(--c)}
.tier b{display:block;font-family:R;font-weight:900;font-size:1.5em;color:var(--k);line-height:1.2;margin-bottom:4px}
/* fib / ladders */
.fib{display:flex;flex-direction:column;gap:6px}
.fib div{padding:10px 16px;font-size:.86em;line-height:1.45}
.fib b{font-family:R;font-weight:900;font-size:1.1em;margin-right:12px}
.f0{background:#fff;border-left:8px solid var(--t)}.f1{background:#efd9a6;border-left:8px solid #c4901c}.f2{background:var(--c);color:#fff;border-left:8px solid var(--k)}
.lad,.steps3,.pri,.ua{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0}
.lad div,.steps3 div,.pri div,.ua div{padding:10px 14px;background:#fff;border-right:3px solid var(--p);font-size:.84em;line-height:1.4}
.lad div:nth-child(2),.steps3 div:nth-child(2),.ua div:nth-child(2){background:#efd9a6}
.lad .dk,.steps3 .dk,.pri .dk,.ua .dk{background:var(--c)!important;color:#fff}
.lad b,.steps3 b,.pri b,.ua b{display:block;font-family:R;font-weight:900;font-size:1.4em;line-height:1.2}
.ua small{display:block;font-size:.8em;opacity:.8}
.pri div{text-align:center;font-size:1em}.pri b{font-size:1.8em}
/* OSA */
.dv{display:grid;grid-template-columns:1fr 1fr 1fr;border-top:2px solid var(--k);border-bottom:1px solid var(--l)}
.dv div{padding:12px 0 12px 18px}.dv div:first-child{padding-left:0}.dv div+div{border-left:1px solid var(--l)}
.dv b{display:block;font-family:R;font-weight:900;font-size:2.4em;line-height:1}.dv .neg{color:var(--t)}.dv .pos{color:var(--c)}
.dv span{font-size:.74em;color:var(--m);line-height:1.4;display:block;margin-top:6px}
.cyc,.press{width:100%;height:auto;font-family:S}
/* summary */
.sum{display:flex;flex-direction:column;border-top:2px solid var(--k)}
.sum div{display:grid;grid-template-columns:76px 150px 1fr;gap:12px;padding:14px 0;border-bottom:1px solid var(--l);align-items:baseline}
.sum em{font-style:normal;font-family:R;font-weight:900;font-size:1.6em;color:var(--c);line-height:1}
.sum b{font-family:R;font-weight:900;font-size:1.06em}
.sum p{line-height:1.5;font-size:.94em}
.tb.wide td:first-child{width:150px}
/* cover */
.cover{padding:0}
.cv-kick{margin:44px 64px 0;font-size:20px;font-weight:700;letter-spacing:4px;color:var(--c)}
.cv-t{margin:18px 64px 0;font-family:R;font-weight:900;font-size:100px;line-height:1.12;letter-spacing:-3px}
.cv-t .cv-y{font-size:.62em;letter-spacing:-1px;color:var(--m)}
.cv-t em{font-style:normal;color:#fff;background:var(--c);padding:0 18px;margin-left:12px;font-size:.62em;letter-spacing:2px;vertical-align:8px}
.cv-dek{margin:26px 64px 0;font-family:R;font-size:30px;line-height:1.55;color:#3d3830;border-left:6px solid var(--c);padding-left:20px}
.cv-body{display:grid;grid-template-columns:1fr 410px;gap:40px;margin:36px 64px 0}
.cv-st{display:flex;flex-direction:column;border-top:2px solid var(--k)}
.cv-st div{padding:14px 0;border-bottom:1px solid var(--l)}
.cv-st b{display:block;font-family:R;font-weight:900;font-size:68px;line-height:1;color:var(--c);letter-spacing:-2px}
.cv-st b small{font-size:28px;color:var(--k);letter-spacing:0;margin-left:6px}
.cv-st span{font-size:21px;color:var(--m);display:block;margin-top:6px;line-height:1.4}
.cv-fig img{width:100%;height:560px;object-fit:cover;object-position:50% 0%;display:block;background:#000}
.cv-fig figcaption{font-size:19px;margin-top:10px;line-height:1.5}
.cv-fig small{font-size:14px;white-space:nowrap;color:var(--m)}
.sw{display:inline-block;width:18px;height:18px;vertical-align:-2px;margin-right:6px}
.cv-tags{position:absolute;left:64px;width:500px;bottom:110px;display:flex;flex-wrap:wrap;gap:10px}
.cv-tags span{border:1.5px solid var(--k);padding:4px 12px;font-size:19px;font-weight:700}
.cv-foot{position:absolute;left:64px;right:64px;bottom:28px;font-size:14.5px;color:var(--m);line-height:1.45;border-top:1.5px solid var(--k);padding-top:9px}
'''.replace('{FONTS}', FONTS)
total = len(CARDS)
html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, (cls, b) in enumerate(CARDS, 1):
    html += f'<section class="card {cls}">' + b.replace('{N}', f'{i:02d} / {total:02d}') + '</section>'
open(os.path.join(OUT, 'cards.html'), 'w').write(html + '</body></html>')
print('cards', total)
