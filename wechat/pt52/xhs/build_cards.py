#!/usr/bin/env python3
"""退行性脊柱侧弯专家共识（2026 版）要点解读 —— 图文卡片（1080×1440，期刊学术风）。
内容依据：中华医学杂志，2026，106(44)：4900-4918。非原文转载。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []
COBB = open(os.path.join(WORK, 'cobb_svg.txt')).read()
CU = 'Cureus 2023;15:e40884 · CC BY'
SS = 'Scoliosis Spinal Disord 2018;13:28 · CC BY'
SR = 'Sci Rep 2022;12:18675 · CC BY'


def img(n):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(WORK, n + '.jpg'), 'rb').read()).decode()


def rec(no, lv, st, html):
    c = {'强推荐': 's1', '推荐': 's2', '建议': 's3'}[st]
    return f'<div class="rec"><div class="rh"><b>推荐意见 {no}</b><span class="lv">证据 {lv} 级</span><span class="st {c}">{st}</span></div><p>{html}</p></div>'


def key(label, html, cls=''):
    return f'<div class="key {cls}">{f"<h4>{label}</h4>" if label else ""}{html}</div>'


def tb(head, rows, cls=''):
    h = ''.join(f'<th>{x}</th>' for x in head) if head else ''
    r = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    return f'<table class="tb {cls}">{f"<thead><tr>{h}</tr></thead>" if h else ""}<tbody>{r}</tbody></table>'


def fig(no, n, cap, credit, pos='50% 50%', cls=''):
    return (f'<figure class="fig {cls}"><div class="fi"><img src="{img(n)}" style="object-position:{pos}"></div>'
            f'<figcaption><b>图 {no}</b>　{cap}<i>{credit}</i></figcaption></figure>')


def stats(*items):
    return '<div class="stats">' + ''.join(f'<div><b>{v}<small>{u}</small></b><span>{t}</span></div>' for v, u, t in items) + '</div>'


def cols(*cs, cls=''):
    return f'<div class="cols c{len(cs)} {cls}">' + ''.join(f'<div>{c}</div>' for c in cs) + '</div>'


def page(eng, zh, title, dek, inner):
    CARDS.append(('', f'''
<header class="top"><span>退行性脊柱侧弯专家共识 · 2026 解读</span><span class="pg">{{N}}</span></header>
<div class="eye"><b>{eng}</b><span>{zh}</span></div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer>解读依据：退行性脊柱侧弯专家共识（2026 版）. 中华医学杂志, 2026, 106(44): 4900-4918 · 非原文转载，仅供交流参考，如有侵权请联系删除</footer>'''))


# ============================ 封面 ============================
QS = ['诊断标准', '影像检查', '分型方法', '保守管理', '外科指征', '术前评估',
      '术式选择', '固定融合范围', '术后管理', '疗效评估', '随访计划', '预防措施']
TOC = ''.join(f'<li><b>{i + 1:02d}</b>{q}</li>' for i, q in enumerate(QS))
CARDS.append(('cover', f'''
<div class="mast"><span>专家共识解读</span><span>中华医学杂志 · 2026 年第 106 卷第 44 期</span></div>
<div class="cv-cat">EXPERT CONSENSUS<span>2026 版</span></div>
<h1 class="cv-t">退行性脊柱侧弯<br>诊疗专家共识</h1>
<div class="cv-ed">要点解读 · 24 条推荐意见逐条看懂</div>
<div class="cv-body">
  <figure class="cv-fig"><div class="fi"><img src="{img('x_cor')}"></div>
  <figcaption><b>图</b>　老年患者站立位全脊柱正位片：C7 铅垂线偏离骶骨中垂线，腰弯 Cobb 角 76°。<i>{CU}</i></figcaption></figure>
  <div class="cv-toc"><h4>本文覆盖的 12 个临床问题</h4><ol>{TOC}</ol></div>
</div>
<div class="cv-stat"><div><b>24</b><span>条推荐意见</span></div><div><b>2</b><span>轮德尔菲函询</span></div><div><b>132</b><span>篇纳入文献</span></div><div><b>70.5</b><span>岁 平均发病年龄</span></div></div>
<div class="cv-foot">内容依据：退行性脊柱侧弯专家共识（2026 版）. 中华医学杂志, 2026, 106(44): 4900-4918. DOI: 10.3760/cma.j.cn112137-20260601-01424 · 非原文转载，仅供交流参考，如有侵权请联系删除</div>'''))

# ============================ 02 背景 ============================
page('BACKGROUND', '背景', '一种"上了年纪才出现"的侧弯', '成年后新发、随年龄增长而增多，和青少年特发性侧弯是两回事', f'''
{stats(('70.5', '岁', '平均发病年龄'), ('6', '%', '50 岁以上患病率'), ('38', '%', '由无症状轻度退变进展而来'))}
{key('一句话定义', '成年后，<mark>椎间盘不对称退变</mark>、小关节退变、韧带钙化和骨质疏松共同作用，引起的<b>脊柱三维畸形</b>，属于"新发脊柱侧凸"（de novo scoliosis）。<b>女性更多见</b>，患病率随年龄显著升高。')}
<div class="chain"><h4>为什么会越来越弯：一个恶性循环</h4><div class="cyc"><div>椎间盘<br><b>不对称塌陷</b></div><i>→</i><div>椎体<b>旋转</b><br>与侧方滑移</div><i>→</i><div>小关节增生<br><b>冠状面失衡</b></div><i>→</i><div>骨质疏松<br><b>削弱稳定</b></div><i>↺</i></div></div>
{tb(['典型表现', '机制'], [
    ['<b>顽固性腰背痛</b>', '凹侧关节突应力集中 + 凸侧肌肉代偿性痉挛'],
    ['下肢放射痛、<b>间歇性跛行</b>', '神经根受压、椎管狭窄'],
    ['躯干倾斜、双肩不等高、骨盆倾斜', '脊柱整体力学失衡'],
])}
{key('怎么读推荐意见', '<span class="st s1">强推荐</span> 专家全体一致　<span class="st s2">推荐</span> 共识度 90%~99%　<span class="st s3">建议</span> 70%~89%<br><span class="small">证据等级：Ⅰ 高质量随机对照试验 · Ⅱ 有局限的随机对照试验 · Ⅲ 观察性研究 · Ⅳ 病例系列/个案</span>', 'plain')}
''')

# ============================ 03 诊断标准 ============================
page('DIAGNOSIS', '诊断', '诊断：影像 + 症状，缺一不可', '以影像学退变证据为核心客观标准', f'''
{rec(1, 'Ⅲ', '推荐', '影像需<b>同时满足</b>：① 站立位正位 X 线冠状面 <span class="r">Cobb 角 ≥ 10°</span>；② CT/MRI/X 线显示<mark>至少两项退变特征</mark>。并结合临床症状共同判定。')}
{cols(fig(1, 'x_cobb2', 'Cobb 角测量：找到顶椎上、下方倾斜角度极大的端椎，沿上端椎上终板、下端椎下终板各画一条线，再各作垂线，两垂线的夹角即 Cobb 角。', '', '50% 50%', 'cobb'),
      key('四类退变特征（满足 ≥2 项）', '<ol class="ol"><li>椎间隙高度<b>两侧不对称</b></li><li>关节突<b>不对称增生/退变</b></li><li>终板 <b>Modic 改变</b>（Ⅰ~Ⅲ型）</li><li>椎体间<b>侧方滑移</b></li></ol><p class="small" style="margin-top:10px">症状才是区分"单纯影像退变"与"需要干预"的关键。</p><p class="cbn">单纯 Cobb 角增大而无退变证据，<b class="r">要警惕其他原因</b>：滑脱或椎间盘突出继发的代偿性侧弯、陈旧骨折畸形等。年龄并非绝对标准。</p>'), cls='cb')}
{tb(['鉴别', '退行性侧弯', '成年期进展的青少年特发性侧弯'], [
    ['起病', '<b>>50 岁</b>，成年后新发', '青少年期已存在'],
    ['顶椎', '多在<b>下腰椎 L2~4</b>', '常在胸腰段'],
    ['进展', '相对缓慢', '成年后仍可快速进展'],
    ['退变', '明显的<b>节段性不对称退变</b>', '整体侧弯，退变较轻'],
], 'fc')}
''')

# ============================ 04 排除 ============================
page('DIAGNOSIS', '诊断', '先排除，再诊断', '病因不同，方案完全不同', f'''
{rec(2, 'Ⅲ', '强推荐', '通过系统化评估<mark>排除非退行性病因</mark>：神经系统疾病、代谢性骨病、肿瘤或感染、先天及综合征型畸形，以及既往脊柱外科后继发的畸形。')}
{tb(['需要排除', '代表疾病', '提示线索 / 检查'], [
    ['神经系统疾病', '帕金森病、脊髓病变、周围神经病变', '运动迟缓、肌张力改变、静止性震颤；必要时肌电图、脊髓 MRI'],
    ['代谢性骨病', '骨软化症等', '骨密度、血钙磷等代谢指标异常'],
    ['肿瘤或感染', '脊柱结核、化脓性脊柱炎', '<span class="r">夜间痛加重、体重下降 >10%</span>、化验异常 → 影像或活检'],
    ['先天/综合征型', '半椎体、分节不良、马凡综合征、神经纤维瘤病', '全身系统性表现'],
    ['外科后继发', '既往脊柱外科史', '问清时间、术式、融合范围和内固定材料'],
], 'fc')}
{key('为什么必须排除', '结核导致的侧弯需<b>先抗感染</b>；脊髓空洞症继发的侧弯需<b>神经外科干预</b>——与退行性侧弯的思路截然不同。')}
{key('一个实用判断', '典型退行性侧弯以<mark>活动后腰背痛为主</mark>、神经根性腿痛为辅。<br>若<b>下肢症状占主导</b>，应重点排查腰椎管狭窄或椎间盘突出。', 'plain')}
''')

# ============================ 05 X线 ============================
page('IMAGING', '影像学', 'X 线：站着拍全脊柱', '初筛与动态评估的首选', f'''
{rec(3, 'Ⅲ', '强推荐', '首选<mark>站立位全脊柱正侧位 X 线 + 动力位</mark>；拟外科干预者，根据需要加拍左右侧屈位（Bending 像）。')}
<div class="side">
{fig(2, 'x_cor', '站立位全脊柱正位片：标注 C7 铅垂线（C7PL）、骶骨中垂线（CSVL）与冠状面 Cobb 角。', CU, '50% 62%', 'tall')}
<div class="plist">
<div><h5>冠状面</h5><p><b>Cobb 角</b>（≥10° 为诊断阈值）<br>CSVL、C7PL 偏移距离</p></div>
<div><h5>矢状面</h5><p><b>SVA</b> 矢状面垂直轴<br>LL 腰椎前凸角 · TK 胸椎后凸角</p></div>
<div><h5>骨盆</h5><p><b>PI</b> 骨盆入射角<br>PT 骨盆倾斜角 · SS 骶骨倾斜角</p></div>
<div><h5>动力位</h5><p>过屈/过伸位，发现<b>隐匿性节段不稳</b></p></div>
<div><h5>Bending 像</h5><p>评估主弯<b>柔韧性与可矫正程度</b></p></div>
</div></div>
{key('为什么要"站着拍"', '负重状态才能反映真实畸形，<span class="wave">仰卧位会出现"假性代偿矫正"</span>。无法站立的高龄体弱者，可改拍卧位全长片。合并退行性滑脱者，X 线还能量化滑脱程度（Meyerding 分级）。', 'plain')}
''')

# ============================ 06 SRS-Schwab ============================
page('CLASSIFICATION', '分型', 'SRS‑Schwab 分型：看形态', '冠状面弯型 + 三个矢状面修正参数', f'''
{rec(6, 'Ⅲ', '推荐', '采用 <b>SRS‑Schwab 分型</b>评估畸形特征和严重程度，为方案制定提供<mark>影像学参考</mark>。')}
<div class="side">
{fig(3, 'x_sag', '全脊柱侧位片：SVA 与骨盆参数，PI = PT + SS。', CU, '50% 78%', 'tall')}
<div>
{tb(['弯型', '特点'], [
    ['<b>T</b>', '胸弯为主，腰弯 Cobb <30°'],
    ['<b>L</b>', '胸腰弯/腰弯为主，胸弯 <30°'],
    ['<b>D</b>', '双主弯，均 ≥30°'],
    ['<b>N</b>', '无冠状面畸形或均 <30°'],
], 'fc')}
{tb(['修正参数', '0', '+', '++'], [
    ['PI‑LL', '<10°', '10°~20°', '<span class="r">>20°</span>'],
    ['SVA', '<4 cm', '4~9.5 cm', '<span class="r">>9.5 cm</span>'],
    ['PT', '<20°', '20°~30°', '<span class="r">>30°</span>'],
], 'fc ctr')}
</div></div>
{key('要记住', '分型只是参考，<span class="wave">是否外科干预，主要看症状严重程度和功能障碍</span>，而不是分型结果。<br><span class="small">局限：未充分考虑年龄、种族差异；对椎间隙丢失、关节突增生、椎管狭窄等退变病因考虑不足；以矫形为导向，对"以缓解症状为主"的退行性侧弯指导有限。</span>')}
''')

# ============================ 07 MRI & CT ============================
page('IMAGING', '影像学', 'MRI 看神经，CT 做规划', '不同检查，回答不同问题', f'''
{rec(4, 'Ⅲ', '推荐', '<b>MRI</b> 是评估椎管狭窄、神经损害和软组织退变的首选；有 MRI 禁忌（磁性金属植入物、幽闭恐惧、心脏起搏器）时，用<b>三维薄层 CT 软组织窗</b>替代。')}
{tb(['MRI 重点看', '解读要点'], [
    ['椎管狭窄', '中央、侧隐窝及<b>凹侧椎间孔</b>狭窄，明确受压节段与程度'],
    ['椎间盘 Pfirrmann', '4 级：支撑功能明显受损，不稳风险↑；5 级：完全塌陷，多伴自发融合'],
    ['小关节积液', 'T2 积液宽度 <span class="r">>1.77 mm</span> 提示节段动态不稳'],
    ['终板 Modic', 'Ⅰ型炎性水肿（与腰背痛密切相关）· Ⅱ型脂肪变 · Ⅲ型骨质硬化'],
    ['椎旁肌', '面积减小、脂肪浸润增加 → 失稳和预后不良的<b>独立危险因素</b>'],
], 'fc')}
{rec(5, 'Ⅱ', '推荐', '拟矫形者术前做<mark>薄层 CT 三维重建</mark>：')}
<div class="trio"><div><b>① 骨性结构</b><span>椎弓根直径、进钉角度、椎体旋转、解剖变异</span></div><div><b>② 融合节段</b><span>识别"退变‑旋转‑侧弯"责任节段与自发骨性融合，确定 UIV/LIV</span></div><div><b>③ 骨质量</b><span>测椎体 <b>HU 值</b>，定量评估骨质疏松</span></div></div>
''')

# ============================ 08 Berjano / 鼓楼 ============================
page('CLASSIFICATION', '分型', '定术式：Berjano 与南京鼓楼分型', '一个看"责任节段与平衡"，一个看"冠状面偏移"', f'''
{rec(7, 'Ⅲ', '推荐', '采用 <b>Berjano 分型</b>与<b>南京鼓楼分型</b>指导外科策略制定。')}
{tb(['Berjano', '特点', '术式导向'], [
    ['Ⅰ', '责任节段未累及顶椎区，无矢状位失衡', '选择性减压，必要时短节段融合'],
    ['Ⅱ', '累及顶椎区，无整体失衡', '融合顶椎区'],
    ['Ⅲ', '跨顶椎/非顶椎区，脊柱整体平衡', '融合全主弯并延伸至腰骶'],
    ['Ⅳ', '脊柱失平衡（Ⅳa 无冠状失衡 / Ⅳb 合并）', '截骨矫形或松解，<b>长节段融合至胸椎</b>'],
], 'fc')}
{tb(['鼓楼', 'C7PL 与 CSVL', '策略'], [
    ['A', '偏距 <b><3 cm</b>，冠状失衡轻微', '主弯凸侧截骨矫形'],
    ['B', '偏向腰椎主弯<b>凹侧</b> >3 cm', '同 A 型，优先矫正胸腰段主弯'],
    ['C', '偏向腰椎主弯<b>凸侧</b> >3 cm，L4 上终板重度倾斜', '<span class="r">先</span>腰骶代偿弯松解 + TLIF，使 L4~5 水平化（转为 A 型），<span class="r">再</span>主弯凹侧截骨'],
], 'fc')}
{key('', '分型是框架，不是公式：需结合症状、功能状态和本人意愿，<span class="wave">避免因过度依赖分型而扩大干预范围</span>。', 'plain')}
''')

# ============================ 09 MISDEF ============================
page('CLASSIFICATION', '分型', '微创还是开放：MISDEF 算法', 'MISDEF（2014）→ MISDEF2（2019），扩大了微创适用范围', f'''
{rec(8, 'Ⅲ', '推荐', '应用 <b>MISDEF/MISDEF2</b> 算法，辅助入路与术式的<mark>分层选择</mark>。')}
{tb(['分型', '影像特征', '推荐策略'], [
    ['Ⅰ 轻度', 'SVA <6 cm、PT <25°、PI‑LL <10°、Cobb <20°', '单纯微创减压，或融合侧方滑移节段'],
    ['Ⅱ 轻中度', 'SVA <6 cm（或柔韧性 >6 cm）、PT <25°、PI‑LL <30°、Cobb >20° 或 TK <60°', '多节段微创减压 + 椎间融合'],
    ['Ⅲ 明显矢状面畸形', '僵硬性 SVA >6 cm、PI‑LL ≥30° 和/或 TK ≥60°', 'MISDEF：三柱截骨并延至胸椎，通常不适合微创<br><b>MISDEF2</b>：条件允许可尝试前后路微创（ACR、小切口 PSO）'],
    ['Ⅳ（MISDEF2 新增）', '僵硬畸形、大范围融合需求或既往有内植物', '传统开放截骨矫形'],
], 'fc')}
{cols(key('优先考虑微创', '<ul class="ul"><li>高龄、基础疾病多，难耐受开放</li><li>单/双节段神经压迫</li><li>无脊柱整体失衡</li><li>无复杂脊柱外科史</li></ul>'),
      key('优先考虑开放', '<ul class="ul"><li>多节段严重畸形伴广泛压迫</li><li>重度脊柱整体失衡</li><li>需要截骨矫形</li><li>多次外科干预致解剖紊乱</li></ul>'))}
<p class="note">微创优势在于创伤小、卧床短、早期恢复快；但<span class="wave">远期功能和神经并发症是否优于开放，尚缺乏高质量证据</span>。</p>
''')

# ============================ 10 保守 ============================
page('NONOPERATIVE', '保守管理', '保守管理：核心训练打底', '早期无症状/轻症的首选，也是无法耐受外科干预者的替代方案', f'''
{rec(9, 'Ⅲ', '推荐', '个体化联合方案：<mark>核心肌训练为基础</mark>，药物或传统医学缓解症状，辅助器具按需支持；合并骨质疏松者，<b>抗骨质疏松贯穿全程</b>。')}
{cols(key('核心训练', '强化<b>腹横肌、多裂肌、腰大肌</b>等深层稳定肌，重建脊柱"内源性支撑"，打断"肌力失衡 → 载荷异常 → 畸形加重"的循环。肌力严重不足者，可用功能性电刺激补充。'),
      key('药物', '<b>非甾体抗炎药</b>缓解炎性疼痛；合并骨质疏松者，规范使用双膦酸盐、特立帕肽等，延缓骨量丢失、降低椎体骨折风险。'))}
{cols(key('传统医学', '推拿、针灸在缓解症状方面有一定价值，但疗效存在流派差异，需在<b>专业人员指导下</b>个体化应用。'),
      key('支具与助行', '传统支具：<span class="r">Cobb >40° 或合并胸前凸者不推荐</span>，反而可能加剧失代偿。新型矢状面支撑支具可缓解腰背痛。行走困难者用拐杖/助行器，降低跌倒风险。'))}
{key('边界要清楚', '所有保守方法都<span class="wave">无法逆转椎间盘不对称塌陷</span>，目标是缓解症状、改善功能、延缓进展。<br>保守无效、症状进行性加重时，应<b>及时评估外科指征</b>。', 'red')}
''')

# ============================ 11 外科指征 ============================
page('INDICATIONS', '外科指征', '什么时候考虑外科干预', '两条路径：保守无效，或出现进展/失代偿', f'''
{rec(10, 'Ⅲ', '推荐', '规范保守 <span class="r">≥ 3 个月</span>仍无效，且症状<mark>显著影响生活质量</mark>（如穿衣、如厕不能自理，丧失工作能力）时，行外科干预。')}
{rec(11, 'Ⅲ', '强推荐', '影像学出现<b>进展性畸形或失代偿征象</b>，且有相应临床症状体征时，推荐考虑外科干预。')}
{tb(['信号', '具体阈值'], [
    ['畸形进展', 'Cobb 角<b>年增幅 >10°</b>；椎体侧方滑移年增量 >3 mm（动力位证实不稳）'],
    ['进展高危因素', '腰弯 Cobb >30°、侧方滑移 >6 mm'],
    ['矢状面失代偿', '<span class="r">SVA >9.5 cm、PT >30° 或 PI‑LL >20°</span>'],
    ['力学结构破坏', 'CT 示椎体旋转 ≥ <b>Nash‑Moe Ⅲ 度</b>（旋转侧椎弓根完全消失）'],
], 'fc')}
{key('目标是什么', '老年患者外科干预的主要目标是<mark>缓解症状、改善功能和生活质量</mark>，而非单纯阻止畸形发展。<br>影像表现与症状要"对得上"，<span class="wave">避免过度干预</span>。', 'red')}
''')

# ============================ 12 术前评估 ============================
page('PREOPERATIVE', '术前评估', '术前评估：影像三件套 + 骨质量', '骨质疏松直接决定内固定的稳定性', f'''
{rec(12, 'Ⅲ', '推荐', '术前完善影像三件套，并参考<b>国人脊柱‑骨盆正常值</b>制定矫形目标：')}
<div class="trio"><div><b>全脊柱 X 线</b><span>含过伸/过屈位：冠状/矢状平衡、节段稳定性</span></div><div><b>MRI</b><span>腰段或胸腰段：明确减压范围</span></div><div><b>薄层 CT 三维重建</b><span>指导椎弓根螺钉置入与融合节段</span></div></div>
{rec(13, 'Ⅱ', '强推荐', '术前进行<mark>系统性骨质疏松评估与干预</mark>。骨质疏松是内固定松动、融合器移位和邻近椎体骨折的独立危险因素。')}
{tb(['评估', '判读'], [
    ['DXA', 'T ≤ −2.5 SD 诊断骨质疏松；但退变会使结果偏高，<span class="r">易假阴性</span>'],
    ['CT HU 值（L1）', '<b><160 HU</b> 骨量减少 · <b>≤110 HU</b> 高度提示骨质疏松；与 DXA 联用可降低漏诊'],
    ['25‑羟维生素 D', '<20 ng/ml 提示钙吸收障碍'],
], 'fc')}
{tb(['分层', '干预'], [
    ['骨量减少', '钙剂 1 000~1 200 mg/d + 维生素 D 800~1 200 U/d，每年复查骨密度'],
    ['骨质疏松', '在基础上加<b>双膦酸盐或地舒单抗</b>'],
    ['严重骨质疏松', '术前联用促骨形成药（特立帕肽、罗莫佐单抗）+ 抗骨吸收药；优先微创，骨水泥增强螺钉、皮质骨轨迹螺钉、S2AI、多棒结构'],
], 'fc')}
<p class="note">全身评估同样重要：心肺储备、血糖、营养状态和<b>肌少症</b>，尤其是长节段融合或截骨的高风险者。</p>
''')

# ============================ 13 减压/融合 ============================
page('SURGERY', '术式选择', '减压，还是融合？', '先分清：主要问题是"神经受压"，还是"整体失衡"', f'''
{rec(14, 'Ⅱ', '推荐', '以<b>局部神经压迫</b>为主、<b>无明显整体失衡</b> → 症状导向的<mark>神经减压</mark>。目标是解除压迫，而非矫正畸形。')}
{key('', '可选显微镜辅助微创通道、单通道内镜或单侧双通道内镜。<br>仅当<b>节段动态不稳</b>（过屈/过伸位滑移 ≥3 mm）或减压严重破坏后柱时，才联合短节段微创融合（如 MIS‑TLIF，适用 L3~4 以下）。', 'plain')}
{rec(15, 'Ⅲ', '推荐', '<b>显著结构性畸形</b>（Cobb ≥30° 伴局部后凸）、多节段压迫且<b>整体失衡</b> → <mark>减压 + 多节段椎间融合</mark>，必要时截骨矫形。')}
{tb(['术式', '特点'], [
    ['OLIF', '避免后方肌肉损伤，保留后方韧带复合体'],
    ['D/XLIF', '直接椎体间融合，但有<span class="r">腰丛神经损伤</span>风险'],
    ['TLIF / PLIF', '适合需同时后路减压者，技术成熟，但创伤较大'],
], 'fc')}
''')

# ============================ 14 截骨/多棒 ============================
page('SURGERY', '术式选择', '截骨矫形："宁小勿大"', '僵硬性畸形才需要截骨，级别越高风险越大', f'''
{rec(16, 'Ⅲ', '推荐', '<b>僵硬性畸形</b>伴胸椎后凸或整体严重失平衡 → 截骨矫形，必要时固定延伸至胸椎。')}
{tb(['分级', '截骨方式', '适用与风险'], [
    ['1', 'SPO', '轻度僵硬畸形，矫正能力有限'],
    ['2', 'Ponte', '中度后凸，<b>退行性侧弯常用</b>'],
    ['3', 'PSO', '严重矢状面失衡，单节段矫正 30°~40°，神经损伤风险较高'],
    ['4', 'BDBO', '陈旧胸腰椎骨折伴后凸，技术要求高'],
    ['5', 'VCR', '严重僵硬侧后凸，<span class="r">并发症风险显著增加</span>'],
    ['6', '多节段 VCR', '极重度畸形，需多学科协作'],
], 'fc ctr1')}
{key('原则', '<mark>"宁小勿大"</mark>：优先选择能达成矫形目标的低级别截骨；<b>3 级及以上</b>需充分术前准备与应急预案，由经验丰富的团队在多学科协作下实施。', 'red')}
{rec(17, 'Ⅲ', '推荐', '长节段固定推荐<mark>多棒结构</mark>（辅助棒、卫星棒、支撑棒、Delta 棒等），把应力分散到多个固定点，降低断棒、螺钉松动和相邻节段退变风险；<b>横向连接</b>按术中情况酌情使用，并非常规必需。')}
''')

# ============================ 15 固定融合范围 ============================
page('FUSION', '固定融合范围', '融合从哪到哪：UIV 与 LIV', '近端怕 PJK，远端怕 DJK', f'''
{rec(18, 'Ⅲ', '强推荐', '<b>近端固定椎（UIV）</b>综合矢状面平衡、冠状面稳定区和邻近节段退变个体化选择，优先<mark>中立椎或稳定椎</mark>。')}
{key('理想的 UIV', '位于稳定区（<b>CSVL ±2 cm</b>）· 上终板与相邻椎间隙水平 · 无明显旋转 · 邻近无明显退变 · 后柱完整。<br>临床多选在 <span class="r">T10~L2</span>；有矢状面失衡者，融合需跨越后凸区，<span class="wave">不要止于后凸顶椎</span>。', 'plain')}
{rec(19, 'Ⅲ', '推荐', '<b>远端固定椎（LIV）</b>综合年龄、腰骶退变、整体平衡、冠状位腰骶角与代偿、骨质条件个体化选择。')}
{tb(['LIV', '情形'], [
    ['<b>融合至 S1</b>', 'L5~S1 滑脱或不稳；椎间盘重度退变（Pfirrmann ≥3 级）；僵硬远端代偿弯、腰骶角倾斜显著；既往椎板切除；L5 在侧弯内或需减压'],
    ['<b>可止于 L5</b>', 'L5~S1 退变轻（Pfirrmann ≤2 级）且骨盆代偿良好；年轻、功能需求高者优先保留 L5~S1'],
    ['<span class="r">慎止于 L4</span>', '忽略腰骶评估导致 LIV 止于 L4，DJK 和 DJF 发生率显著升高'],
], 'fc')}
{rec(20, 'Ⅲ', '推荐', '长节段融合至 S1、且脊柱‑骨盆不稳定高风险者，加用<mark>骶髂螺钉</mark>（髂骨螺钉或 S2AI）：严重骨质疏松 · 严重冠状/矢状失衡 · 骶骨外科史或发育不良 · 翻修需延至骶骨 · 骨盆后倾代偿明显。')}
''')

# ============================ 16 术后 ============================
page('POSTOPERATIVE', '术后管理', '术后：四个阶段，循序渐进', '影像好看不等于效果好，功能也要评', f'''
{rec(21, 'Ⅲ', '强推荐', '术后执行<mark>阶梯式管理方案</mark>，涵盖早期并发症防控、中期监测与干预、功能恢复期强化训练和长期生活干预。')}
<div class="steps">
<div><b>0~2 周</b><h5>早期</h5><p>切口与感染监测；踝泵、弹力袜；支具保护下渐进离床；多模式镇痛。VTE 极高危者早期低分子肝素，监测 D‑二聚体</p></div>
<div><b>2 周~3 月</b><h5>中期</h5><p>定期影像，早期识别 PJK、DJK、PJF、DJF；先试定制支具 + 椎旁肌训练，<span class="r">3 个月无效或恶化 → 评估翻修</span></p></div>
<div><b>3~6 月</b><h5>功能恢复期</h5><p>支具保护下强化椎旁肌与核心肌；<b>严格限制过度屈曲和旋转</b></p></div>
<div><b>6 月以上</b><h5>长期</h5><p>进阶运动训练；骨代谢调控（钙剂、维生素 D、特立帕肽）；心理支持</p></div>
</div>
<p class="note"><b>差异化：</b>高龄/严重骨质疏松者延长支具、推迟高强度训练；合并糖尿病者严控血糖、加强切口护理，避免糖皮质类固醇。</p>
{rec(22, 'Ⅲ', '强推荐', '疗效评估 = <b>影像学 + 功能学</b>，<span class="wave">不能只看影像矫正了多少</span>。')}
{cols(key('影像学', '站立位全脊柱 X 线：平衡参数、交界后凸角、融合质量；CT 看骨融合与内固定位置；有神经症状者查 MRI。'),
      key('功能学', '<b>ODI</b> 功能障碍指数 · <b>SRS‑22</b> 生活质量 · <b>VAS</b> 疼痛评分 · <b>SF‑36</b> 健康调查，识别影像看不到的生活质量损害。'))}
''')

# ============================ 17 随访/预防 ============================
page('FOLLOW-UP', '随访与预防', '随访按风险分层，预防靠三件事', '预防措施是全篇证据等级较高的一条（Ⅰ级）', f'''
{rec(23, 'Ⅲ', '强推荐', '随访计划基于<b>外科强度和残留风险</b>分层制定，保守/轻症患者也要有完整时间轴。')}
{tb(['分层', '随访节奏'], [
    ['低风险<br><span class="small">单纯减压/短节段融合</span>', '术后 3、6、12 个月，之后每年 1 次'],
    ['中高风险<br><span class="small">长节段融合/截骨矫形</span>', '第 1 年 3、6、12 个月；第 2~3 年每 6 个月；第 4~5 年每年。截骨者另加术后第 1、2 个月'],
    ['高危<br><span class="small">骨质疏松控制差、内固定松动/断裂、翻修史</span>', '<span class="r">终身每 6~12 个月</span>，评估内固定与脊柱平衡'],
    ['保守/无症状轻度', '每 6~12 个月：全脊柱 X 线、VAS、ODI；评估核心肌功能和骨代谢'],
], 'fc')}
{rec(24, 'Ⅰ', '强推荐', '预防采取<mark>姿势管理 + 核心肌强化 + 规范抗骨质疏松</mark>的综合策略。')}
<div class="trio"><div><b>姿势管理</b><span>避免长期不对称负荷；久坐保持脊柱中立位，少斜躺</span></div><div><b>核心训练</b><span>平板支撑、侧桥等静态训练，辅以游泳等低冲击运动</span></div><div><b>骨骼健康</b><span>补充钙剂和维生素 D；T ≤ −2.5 或脆性骨折者启动抗骨质疏松药物</span></div></div>
<p class="note">可用 MRI 评估椎旁肌：<b>脂肪浸润率 >15%</b> 提示肌肉质量下降，据此个性化调整训练。</p>
''')

# ============================ 18 总结 ============================
SUM = [('诊断', 'Cobb ≥10° + ≥2 项退变特征 + 临床症状；先排除非退行性病因'),
       ('影像', '站立位全脊柱 X 线 + 动力位首选；MRI 看神经；CT 三维重建做规划'),
       ('分型', 'SRS‑Schwab 看形态；Berjano、南京鼓楼、MISDEF 定术式'),
       ('保守', '核心训练打底，抗骨质疏松贯穿全程；无法逆转退变'),
       ('指征', '保守 ≥3 个月无效且影响生活质量；或进展/失代偿'),
       ('术前', '影像三件套 + 骨质量评估（DXA 联合 HU 值）'),
       ('术式', '局部压迫 → 减压；整体失衡 → 融合 ± 截骨，"宁小勿大"'),
       ('范围', 'UIV 选稳定椎（多在 T10~L2）；LIV 慎止于 L4；高风险加骶髂固定'),
       ('术后', '四阶段阶梯管理；影像 + 功能双维评估'),
       ('随访', '按风险分层，高危者终身每 6~12 个月'),
       ('预防', '姿势管理 + 核心训练 + 抗骨质疏松（Ⅰ级证据）')]
page('SUMMARY', '总结', '一张卡记住全篇', '收藏这一张就够了', '<div class="sum">' + ''.join(
    f'<div><em>{a}</em><p>{b}</p></div>' for a, b in SUM) + '</div>')

CSS = '''
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Regular.otf);font-weight:400}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Medium.otf);font-weight:500}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Bold.otf);font-weight:700}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Black.otf);font-weight:900}
@font-face{font-family:R;src:url(file://{FONTS}/NotoSerifSC-Regular.otf);font-weight:400}
@font-face{font-family:R;src:url(file://{FONTS}/NotoSerifSC-SemiBold.otf);font-weight:600}
@font-face{font-family:R;src:url(file://{FONTS}/NotoSerifSC-Bold.otf);font-weight:700}
@font-face{font-family:R;src:url(file://{FONTS}/NotoSerifSC-Black.otf);font-weight:900}
:root{--ink:#1a1a1a;--sub:#5d5a55;--red:#a6192e;--tan:#f3eee4;--hair:#d6cfc2;--zeb:#faf7f1}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#ccc;font-family:S,sans-serif;color:var(--ink)}
.card{width:1080px;height:1440px;background:#fff;display:flex;flex-direction:column;padding:54px 68px 38px;overflow:hidden;position:relative;font-size:calc(28px*var(--fs,1));line-height:1.6;--fs:1}
.top{display:flex;justify-content:space-between;align-items:flex-end;font-size:21px;color:var(--sub);letter-spacing:1px;padding-bottom:12px;border-bottom:3px solid var(--ink);box-shadow:0 5px 0 -4px var(--ink)}
.top:after{content:"";}
.pg{font-family:R;font-variant-numeric:tabular-nums}
.eye{margin-top:40px;display:flex;align-items:baseline;gap:14px}
.eye b{font-size:21px;font-weight:700;letter-spacing:4px;color:var(--red)}
.eye span{font-size:21px;color:var(--sub);padding-left:14px;border-left:1px solid var(--hair)}
h1{font-family:R;font-weight:900;font-size:60px;line-height:1.22;margin-top:10px;white-space:nowrap;letter-spacing:-.5px}
.dek{font-family:R;font-size:28px;color:var(--sub);margin-top:10px;line-height:1.45}
main{flex:1;display:flex;flex-direction:column;gap:18px;margin-top:28px;min-height:0}
footer{font-size:17px;color:#98928a;margin-top:16px;border-top:1px solid var(--hair);padding-top:12px;line-height:1.5}
b{font-weight:700}
mark{background:linear-gradient(transparent 56%,#f4cfd2 56%);color:inherit;font-weight:700;padding:0 2px}
.r{color:var(--red);font-weight:700}
.wave{text-decoration:underline wavy var(--red);text-decoration-thickness:2px;text-underline-offset:8px}
.small{font-size:.8em;color:var(--sub);font-weight:400}
.note{font-size:.86em;color:#3e3b37;padding:2px 2px;line-height:1.6}
/* 推荐意见 */
.rec{border-top:2px solid var(--ink);padding-top:12px}
.rh{display:flex;align-items:center;gap:12px;margin-bottom:6px}
.rh b{font-family:R;font-weight:900;color:var(--red);font-size:.95em;margin-right:4px}
.lv{font-size:.66em;border:1px solid var(--hair);color:var(--sub);padding:1px 10px;line-height:1.5}
.st{font-size:.66em;font-weight:700;padding:2px 12px;line-height:1.5;display:inline-block}
.s1{background:var(--red);color:#fff}.s2{background:var(--ink);color:#fff}.s3{border:1px solid var(--ink);color:var(--ink)}
.rec p{font-family:R;font-size:1.02em;line-height:1.62}
/* 要点框（期刊 Key points 风格）*/
.key{background:var(--tan);padding:20px 26px}
.key h4{font-size:.74em;letter-spacing:3px;color:var(--red);font-weight:700;margin-bottom:6px}
.key.plain{background:none;border-left:4px solid var(--hair);padding:4px 0 4px 22px}
.key.red{background:none;border:1.5px solid var(--red);padding:18px 24px}
.ol{padding-left:1.4em}.ol li{margin:2px 0}
.ul{list-style:none}.ul li{position:relative;padding-left:20px;margin:3px 0}.ul li:before{content:"";position:absolute;left:2px;top:.7em;width:7px;height:7px;background:var(--red)}
/* 表格 */
.tb{width:100%;border-collapse:collapse;font-size:.88em;line-height:1.5;border-top:2px solid var(--ink);border-bottom:2px solid var(--ink)}
.tb th{text-align:left;font-weight:700;font-size:.86em;padding:9px 12px;border-bottom:1px solid var(--ink);letter-spacing:1px}
.tb td{padding:9px 12px;vertical-align:top;border-bottom:1px solid #ebe5da}
.tb tbody tr:nth-child(odd) td{background:var(--zeb)}
.tb tr:last-child td{border-bottom:0}
.tb.fc td:first-child{font-weight:700;white-space:nowrap}
.tb.ctr td:not(:first-child),.tb.ctr th:not(:first-child){text-align:center}
.tb.ctr1 td:first-child,.tb.ctr1 th:first-child{text-align:center;font-family:R;color:var(--red);font-size:1.1em}
/* 图 */
.fig{flex:none}
.fig .fi{background:#111;overflow:hidden}
.fig img{width:100%;height:100%;object-fit:cover;display:block}
.fig figcaption{font-size:.74em;color:#3e3b37;line-height:1.5;margin-top:8px}
.fig figcaption b{color:var(--red);font-family:R}
.fig figcaption i{display:block;font-style:normal;color:#98928a;font-size:.86em}
.cols.c2.cb{grid-template-columns:370px 1fr}.cbn{font-size:.82em;margin-top:14px;padding-top:12px;border-top:1px solid var(--hair);line-height:1.55}.fig.cobb .fi{height:370px}.fig.cobb img{object-fit:contain;background:#111}
.fig.flex .fi{height:var(--fh,300px)}
.side{display:grid;grid-template-columns:360px 1fr;gap:28px;align-items:start}
.fig.tall .fi{height:calc(var(--fh,600px) * .9);min-height:420px;max-height:720px}
.side .tb{font-size:.86em}.side>div>.tb+.tb{margin-top:16px}
.plist{display:flex;flex-direction:column}
.plist>div{padding:12px 0;border-bottom:1px solid #ebe5da}.plist>div:first-child{border-top:2px solid var(--ink)}
.plist h5{font-size:.72em;letter-spacing:3px;color:var(--red);font-weight:700}
.plist p{font-size:.92em;line-height:1.5}
/* 数字 */
.stats{display:grid;grid-template-columns:repeat(3,1fr);border-top:2px solid var(--ink);border-bottom:1px solid var(--hair)}
.stats>div{padding:16px 18px 14px 0}
.stats>div+div{padding-left:22px;border-left:1px solid var(--hair)}
.stats b{display:block;font-family:R;font-weight:900;font-size:72px;line-height:1.05;color:var(--red)}
.stats small{font-size:26px;margin-left:4px;font-weight:700}
.stats span{font-size:.82em;color:var(--sub)}
.chain h4{font-size:.74em;letter-spacing:3px;color:var(--red);font-weight:700;margin-bottom:8px}
.cyc{display:flex;align-items:center;gap:8px}.cyc>div{flex:1;border:1px solid var(--hair);padding:12px 6px;text-align:center;font-size:.82em;line-height:1.45}
.cyc i{font-style:normal;color:var(--red);font-size:30px}
.cols{display:grid;gap:18px}.cols.c2{grid-template-columns:1fr 1fr}.cols>div>.key{height:100%}
.svgbox{border-top:2px solid var(--ink);padding-top:8px}.svg{width:100%;height:auto;display:block;max-height:360px}
.cap{font-size:.72em;color:var(--sub);margin-top:4px}.cap b{color:var(--red);font-family:R}
.trio{display:grid;grid-template-columns:repeat(3,1fr);border-top:2px solid var(--ink);border-bottom:1px solid var(--hair)}
.trio>div{padding:14px 16px 14px 0}.trio>div+div{padding-left:18px;border-left:1px solid var(--hair)}
.trio b{display:block;font-family:R;font-size:1em;color:var(--red)}.trio span{font-size:.82em;line-height:1.5;display:block;margin-top:4px}
.steps{display:grid;grid-template-columns:repeat(4,1fr);border-top:2px solid var(--ink)}
.steps>div{padding:12px 14px 12px 0;position:relative}.steps>div+div{padding-left:16px;border-left:1px solid var(--hair)}
.steps b{font-family:R;font-size:1.05em;color:var(--red);display:block}
.steps h5{font-size:.76em;letter-spacing:2px;margin:2px 0 6px}
.steps p{font-size:.76em;line-height:1.5}
.sum{display:flex;flex-direction:column;border-top:2px solid var(--ink);border-bottom:2px solid var(--ink)}
.sum>div{display:flex;gap:22px;align-items:baseline;padding:13px 4px;border-bottom:1px solid #ebe5da}
.sum>div:nth-child(odd){background:var(--zeb)}.sum>div:last-child{border-bottom:0}
.sum em{font-style:normal;font-family:R;font-weight:900;color:var(--red);flex:none;width:76px;font-size:1.02em}
.sum p{font-size:.95em;line-height:1.5}
/* 封面 */
.cover{padding:56px 68px 40px}
.mast{display:flex;justify-content:space-between;font-size:22px;letter-spacing:2px;color:var(--ink);padding-bottom:14px;border-bottom:3px solid var(--ink);box-shadow:0 6px 0 -5px var(--ink)}
.mast span:first-child{font-weight:700;letter-spacing:6px}
.cv-cat{margin-top:38px;font-size:24px;font-weight:700;letter-spacing:6px;color:var(--red);display:flex;gap:18px;align-items:center}
.cv-cat span{font-family:R;letter-spacing:2px;color:var(--ink);font-weight:600;padding-left:18px;border-left:1px solid var(--hair)}
.cv-t{font-family:R;font-weight:900;font-size:108px;line-height:1.14;margin-top:10px;letter-spacing:-1px;white-space:normal}
.cv-ed{font-family:R;font-size:34px;color:var(--sub);margin-top:16px;padding-bottom:30px;border-bottom:1px solid var(--hair)}
.cv-body{display:grid;grid-template-columns:400px 1fr;gap:36px;margin-top:30px}
.cv-fig .fi{height:510px;background:#111;overflow:hidden}
.cv-fig img{width:100%;height:100%;object-fit:cover;object-position:50% 66%;display:block}
.cv-fig figcaption{font-size:18px;color:#3e3b37;line-height:1.5;margin-top:8px}
.cv-fig figcaption b{color:var(--red);font-family:R}.cv-fig figcaption i{display:block;font-style:normal;color:#98928a;font-size:15px}
.cv-toc h4{font-size:20px;letter-spacing:4px;color:var(--red);font-weight:700;padding-bottom:10px;border-bottom:2px solid var(--ink)}
.cv-toc ol{list-style:none;display:grid;grid-template-columns:1fr 1fr;column-gap:22px}
.cv-toc li{font-size:27px;padding:12px 0;border-bottom:1px solid #ebe5da;display:flex;align-items:baseline;gap:12px;font-weight:500}
.cv-toc li b{font-family:R;font-weight:900;color:var(--red);font-size:24px;width:32px}
.cv-stat{display:grid;grid-template-columns:repeat(4,1fr);margin-top:24px;border-top:2px solid var(--ink);border-bottom:1px solid var(--hair)}
.cv-stat>div{padding:14px 0 12px}.cv-stat>div+div{padding-left:20px;border-left:1px solid var(--hair)}
.cv-stat b{display:block;font-family:R;font-weight:900;font-size:52px;line-height:1.05;color:var(--red)}
.cv-stat span{font-size:19px;color:var(--sub)}
.cv-foot{position:absolute;left:68px;right:68px;bottom:32px;font-size:16px;color:#98928a;line-height:1.5;border-top:1px solid var(--hair);padding-top:10px}
'''.replace('{FONTS}', FONTS)
total = len(CARDS)
html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, (cls, b) in enumerate(CARDS, 1):
    html += f'<section class="card {cls}">' + b.replace('{N}', f'{i:02d} / {total:02d}') + '</section>'
open(os.path.join(OUT, 'cards.html'), 'w').write(html + '</body></html>')
print('cards', total)
