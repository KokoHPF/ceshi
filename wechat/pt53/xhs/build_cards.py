#!/usr/bin/env python3
"""前十字韧带重建术后膝关节感染诊疗专家共识（2026 版）要点解读 —— 图文卡片（1080×1440，期刊学术风）。
内容依据：中华骨科杂志，2026，46(21)：1393-1400。非原文转载。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []
XR = 'J Am Acad Orthop Surg Glob Res Rev 2021;5:e00089 · CC BY'
SIN = 'BMC Infect Dis 2019;19:887 · CC BY'
BIO = 'Medicine 2025;104:e46433 · CC BY'
CRO = 'Case Rep Orthop 2020;2020:2813134 · CC BY'
KSR = 'Knee Surg Relat Res 2019;31:10 · CC BY'
SMA = 'Sports Med Arthrosc Rehabil Ther Technol 2012;4:36 · CC BY'


def img(n):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(WORK, n + '.jpg'), 'rb').read()).decode()


def rec(no, html):
    return (f'<div class="rec"><div class="rh"><b>推荐意见 {no}</b><span class="st s1">高度共识</span>'
            f'<span class="lv">专家全体赞同</span></div><p>{html}</p></div>')


def key(label, html, cls=''):
    return f'<div class="key {cls}">{f"<h4>{label}</h4>" if label else ""}{html}</div>'


def tb(head, rows, cls=''):
    h = ''.join(f'<th>{x}</th>' for x in head) if head else ''
    r = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    return f'<table class="tb {cls}">{f"<thead><tr>{h}</tr></thead>" if h else ""}<tbody>{r}</tbody></table>'


def fig(no, n, cap, credit, pos='50% 50%', cls='flex'):
    return (f'<figure class="fig {cls}"><div class="fi"><img src="{img(n)}" style="object-position:{pos}"></div>'
            f'<figcaption><b>图 {no}</b>　{cap}<i>{credit}</i></figcaption></figure>')


def pair(no, a, b, la, lb, cap, credit):
    return (f'<figure class="fig pair"><div class="pp"><div class="fi"><img src="{img(a)}"><em>{la}</em></div>'
            f'<div class="fi"><img src="{img(b)}"><em>{lb}</em></div></div>'
            f'<figcaption><b>图 {no}</b>　{cap}<i>{credit}</i></figcaption></figure>')


def stats(*items):
    return '<div class="stats">' + ''.join(f'<div><b>{v}<small>{u}</small></b><span>{t}</span></div>' for v, u, t in items) + '</div>'


def cols(*cs, cls=''):
    return f'<div class="cols c{len(cs)} {cls}">' + ''.join(f'<div>{c}</div>' for c in cs) + '</div>'


def page(eng, zh, title, dek, inner):
    CARDS.append(('', f'''
<header class="top"><span>ACL 重建术后膝关节感染专家共识 · 2026 解读</span><span class="pg">{{N}}</span></header>
<div class="eye"><b>{eng}</b><span>{zh}</span></div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer>解读依据：前十字韧带重建术后膝关节感染诊疗专家共识（2026 版）. 中华骨科杂志, 2026, 46(21): 1393-1400 · 非原文转载，仅供交流参考，如有侵权请联系删除</footer>'''))


# ============================ 01 封面 ============================
QS = ['感染定义', '临床表现', '炎症指标', '关节穿刺', '确诊标准', '初始方案',
      '再次清理', '移植物去留', '二期翻修', '愈合标准', '功能恢复', '围术期预防']
TOC = ''.join(f'<li><b>{i + 1:02d}</b>{q}</li>' for i, q in enumerate(QS))
CARDS.append(('cover', f'''
<div class="mast"><span>专家共识解读</span><span>中华骨科杂志 · 2026 年第 46 卷第 21 期</span></div>
<div class="cv-cat">EXPERT CONSENSUS<span>2026 版</span></div>
<h1 class="cv-t">ACL 重建术后<br>膝关节感染</h1>
<div class="cv-ed">诊疗专家共识要点解读 · 12 条推荐意见逐条看懂</div>
<div class="cv-body">
  <figure class="cv-fig"><div class="fi"><img src="{img('xr_ap')}"></div>
  <figcaption><b>图</b>　ACL 重建术后膝关节正位片：股骨与胫骨隧道内可见界面螺钉。<i>{XR}</i></figcaption></figure>
  <div class="cv-toc"><h4>本文覆盖的 12 个临床问题</h4><ol>{TOC}</ol></div>
</div>
<div class="cv-stat"><div><b>12</b><span>条推荐意见</span></div><div><b>0.14~1.7<small>%</small></b><span>文献报道发生率</span></div><div><b>90<small>d</small></b><span>感染监测窗口</span></div><div><b>4~6<small>周</small></b><span>抗菌药物总疗程</span></div></div>
<div class="cv-foot">内容依据：前十字韧带重建术后膝关节感染诊疗专家共识（2026 版）. 中华骨科杂志, 2026, 46(21): 1393-1400. DOI: 10.3760/cma.j.cn121113-20260408-00299 · 非原文转载，仅供交流参考，如有侵权请联系删除</div>'''))

# ============================ 02 背景 ============================
page('BACKGROUND', '背景', '少见，但后果很重', '移植物和内固定物表面一旦形成生物膜，处理就难了', f'''
{stats(('0.14~1.7', '%', '文献报道的发生率'), ('36→12', '', '临床问题经两轮筛选'), ('12', '条', '推荐意见全部为高度共识'))}
{key('为什么难', '<ol class="ol"><li><b>早期难识别</b>：ACL 重建术后本身就有生理性炎症反应，<mark>常掩盖早期感染征象</mark>。</li><li><b>处理有争议</b>：移植物保不保留、关节镜清理的时机与次数、抗菌药物方案，此前缺少统一规范。</li><li><b>后果严重</b>：延误可致<span class="r">关节软骨不可逆破坏、移植物失效</span>，甚至功能障碍。</li></ol>')}
{tb(['共识强度', '末轮投票赞同率'], [
    ['高度共识', '≥95.0%'],
    ['普遍共识', '90.0%~94.9%'],
    ['基本共识', '85.0%~89.9%'],
], 'fc')}
{key('怎么制订的', '改良德尔菲法：系统检索中英文数据库（建库至 2026 年 4 月），9 分 Likert 量表筛选临床问题，<b>两轮问卷 + 一轮专家集中讨论</b>。<br>由中华医学会运动医疗分会等三家学术组织联合发起。', 'plain')}
''')

# ============================ 03 定义 ============================
TL = '''<div class="tl"><div class="tlbar"><div class="e">早期感染<small>术后 ≤30 d</small></div><div class="l">晚期感染<small>术后 31~90 d</small></div></div>
<div class="tlx"><span style="left:0">0 d</span><span style="left:33.3%">30 d</span><span style="left:100%">90 d</span></div>
<div class="tlpk" style="left:15.5%;width:15.5%">多数在 2~4 周起病</div></div>'''
page('DEFINITION', '定义与分型', '90 天内，深部的感染都算', '按时间分早晚，按深度分切口与关节', f'''
{rec(1, 'ACL 重建术后膝关节感染定义为术后 <span class="r">90 d 内</span>发生在<mark>深部切口、关节腔及骨隧道</mark>的感染。按发病时间分为早期（≤30 d）和晚期（31~90 d）；按病灶深度分为切口感染和关节感染。')}
<div class="chain"><h4>时间轴</h4>{TL}</div>
{tb(['类型', '常见来源与特点'], [
    ['早期感染', '占<b>大多数</b>，多在术后 2~4 周起病；常与术中污染、皮肤或体内定植菌移位有关'],
    ['晚期感染', '少数，术后 1 个月以上发病；常与<b>低度感染和生物膜形成</b>有关'],
], 'fc')}
{key('为什么是 90 天', 'ACL 重建属于<b>使用植入物的关节镜术式</b>。美国疾病控制与预防中心将其归入外科部位感染（切口、器官、腔隙），对多数使用植入物的骨科术式，深部感染<mark>推荐监测 90 d</mark>。感染常累及移植物、内置物和关节软骨。', 'plain')}
''')

# ============================ 04 临床表现 ============================
page('PRESENTATION', '临床表现', '五个信号，出现就要警惕', '不明原因出现以下表现，应高度怀疑术后感染', f'''
{rec(2, '出现以下<b>不明原因</b>的症状体征，应<mark>高度怀疑术后感染</mark>：膝关节疼痛与肿胀 · 体温升高 · 局部皮温升高 · 切口持续渗液或窦道 · 主动/被动活动障碍。')}
<div class="side">
{fig(1, 'sinus', '关节镜术后 2 个月，前外侧入路处出现窦道。', SIN, '50% 55%', 'tall')}
<div class="plist">
<div><h5>01 疼痛 + 肿胀</h5><p><b>出现早、很常见</b>，几乎所有患者都有不同程度的疼痛和积液</p></div>
<div><h5>02 体温升高</h5><p>一项 20 例队列中 <b>80%</b> 出现发热</p></div>
<div><h5>03 局部皮温升高</h5><p>典型体征之一</p></div>
<div><h5>04 渗液 / 窦道</h5><p>黄色或脓性渗出、取腱口或隧道区包块，提示<span class="r">深部或骨隧道受累</span></p></div>
<div><h5>05 活动受限</h5><p>确诊时普遍存在明显屈伸受限</p></div>
</div></div>
{key('不典型也要想到', '<b>表皮葡萄球菌</b>感染全身症状常较轻，可能只是持续或缓慢加重的膝痛、轻中度肿胀和活动受限。<br><span class="wave">症状不典型、但恢复"卡住了"的患者</span>，同样要警惕感染。', 'red')}
''')

# ============================ 05 炎症指标 ============================
def X(d): return 70 + d * 30.4
CHART = f'''<svg class="svg" viewBox="0 0 940 330" xmlns="http://www.w3.org/2000/svg" font-family="S">
<rect x="{X(3)}" y="30" width="{X(5) - X(3)}" height="240" fill="#f3eee4"/>
<text x="{(X(3) + X(5)) / 2}" y="24" font-size="17" text-anchor="middle" fill="#5d5a55">3~5 d 达峰</text>
<line x1="70" y1="270" x2="925" y2="270" stroke="#1a1a1a" stroke-width="2"/>
<line x1="70" y1="30" x2="70" y2="270" stroke="#1a1a1a" stroke-width="2"/>
<text x="58" y="44" font-size="17" text-anchor="end" fill="#5d5a55">高</text><text x="58" y="268" font-size="17" text-anchor="end" fill="#5d5a55">正常</text>
{''.join(f'<line x1="{X(d)}" y1="270" x2="{X(d)}" y2="277" stroke="#1a1a1a" stroke-width="2"/><text x="{X(d)}" y="300" font-size="19" text-anchor="middle">{d}</text>' for d in (0, 3, 5, 7, 14, 21, 28))}
<text x="925" y="325" font-size="17" text-anchor="end" fill="#5d5a55">术后天数（d）</text>
<path d="M70,262 C{X(5)},230 {X(9)},120 {X(11)},116 C{X(15)},112 {X(20)},230 {X(26)},258 L{X(28)},260" fill="none" stroke="#8d877f" stroke-width="4" stroke-dasharray="10 8"/>
<path d="M70,262 C{X(1.6)},140 {X(2.8)},52 {X(4)},52 C{X(5.6)},52 {X(9)},214 {X(14)},250 L{X(28)},258" fill="none" stroke="#1a1a1a" stroke-width="5"/>
<path d="M{X(4)},52 C{X(5.4)},52 {X(6.6)},120 {X(8)},138 C{X(9.4)},152 {X(10.4)},132 {X(12)},100 C{X(13.6)},70 {X(15)},62 {X(17)},60 L{X(28)},64" fill="none" stroke="#a6192e" stroke-width="5"/>
<text x="{X(17.6)}" y="52" font-size="20" font-weight="700" fill="#a6192e">CRP 感染：下降慢 / 二次升高</text>
<text x="{X(14.6)}" y="236" font-size="20" font-weight="700" fill="#1a1a1a">CRP 正常：1~2 周回落</text>
<text x="{X(15.6)}" y="150" font-size="20" fill="#5d5a55">ESR：达峰更晚，2~4 周恢复</text>
</svg>'''
page('LABORATORY', '炎症指标', 'CRP 看走势，不看单次', '正常是"冲高后回落"，感染是"降不下来"或"再升起来"', f'''
{rec(3, '怀疑感染时，血常规、<b>C 反应蛋白（CRP）</b>和<b>红细胞沉降率（ESR）</b>可作重要参考。CRP 常用且敏感，通常术后 3~5 d 达峰后逐渐下降；若<mark>持续升高、下降缓慢或二次升高</mark>，应高度怀疑感染。')}
<div class="svgbox">{CHART}<p class="cap"><b>图 2</b>　术后 CRP / ESR 变化示意（依据共识文字绘制，非实测数据）</p></div>
{tb(['指标', '怎么用'], [
    ['CRP', '急性感染中<b>敏感性高</b>；正常 1~2 周内接近或回到正常'],
    ['ESR', '敏感性较高但<span class="r">特异性差</span>，术后创伤反应也会让它升高数周；<b>动态趋势比单次值更有意义</b>'],
    ['外周血白细胞', '受创伤、出血和应激影响大，单独使用价值有限'],
    ['降钙素原、IL‑6', '辅助确诊的检测方法'],
], 'fc')}
''')

# ============================ 06 关节穿刺 ============================
page('ASPIRATION', '关节穿刺', '先穿刺，再用抗菌药物', '顺序反了，培养阳性率会明显下降', f'''
{rec(4, '怀疑感染时，应在<mark>使用抗菌药物之前</mark>进行膝关节穿刺，关节液做常规、生化及微生物学检查，同时做需氧菌、厌氧菌培养。')}
<div class="flow">
<div><b>01</b><h5>抗菌药物前穿刺</h5><p>留取<b>足量、高质量</b>的关节液和组织标本</p></div>
<div><b>02</b><h5>常规 + 生化</h5><p>白细胞计数、中性粒细胞比例；关节液 / 血糖比值</p></div>
<div><b>03</b><h5>需氧 + 厌氧培养</h5><p>常规同时进行</p></div>
<div><b>04</b><h5>按需扩展</h5><p>表现不典型或<b>免疫功能低下</b>：加真菌及特殊病原体培养</p></div>
<div><b>05</b><h5>mNGS</h5><p>反复常规培养阴性、但临床<b>高度怀疑</b>：宏基因组二代测序辅助</p></div>
</div>
{stats(('63', '%', '关节液培养灵敏度'), ('96', '%', '关节内组织培养灵敏度'), ('<0.55', '', '关节液/血糖比值有提示意义'))}
{key('关键细节', '已经用过抗菌药物再穿刺，<span class="wave">关节液和组织培养的灵敏度都会进一步降低</span>。<br>白细胞计数和中性粒细胞比例，是区分感染与非感染<b>价值较高</b>的指标。', 'red')}
''')

# ============================ 07 确诊 ============================
page('DIAGNOSIS', '确诊标准', '有症状 + 任一项，即可确诊', '关节液数字有阈值，也有需要综合判断的灰区', f'''
{rec(5, '出现体温升高、膝关节疼痛、肿胀等症状，并符合以下<b>任一项</b>可确诊：① 关节液白细胞 <span class="r">>20×10⁹/L</span> 且中性粒细胞 <span class="r">>90%</span>；② 关节液或组织培养出病原菌；③ 组织病理提示化脓性感染。')}
{tb(['关节液', '白细胞计数', '中性粒细胞比例', '判读'], [
    ['提示感染', '<span class="r">>20×10⁹/L</span>', '<span class="r">>90%</span>', '支持诊断'],
    ['灰区', '(10~20)×10⁹/L', '70%~90%', '结合症状、体征、血清炎症指标和影像<b>综合判断</b>'],
], 'fc ctr')}
{stats(('79.2', '%', '确诊者关节液白细胞 >20×10⁹/L'), ('85.7', '%', '确诊者中性粒细胞 >90%'), ('≥2', '份', '低毒力菌需独立标本检出同一菌'))}
{cols(key('低毒力菌怎么看', '以<b>凝固酶阴性葡萄球菌</b>为代表的低毒力菌，至少两份独立标本检出同一病原菌，更支持感染诊断。'),
      key('需要鉴别', '<b>术后血肿</b>与<b>非感染性关节炎</b>：看关节液透明度、颜色，结合白细胞计数、中性粒细胞比例和关节液/血糖比值。'))}
<p class="note">数据来自一项纳入 65 例 ACL 重建术后感染患者的研究（共识引用）。</p>
''')

# ============================ 08 初始方案 ============================
page('MANAGEMENT', '初始方案', '抗菌药物要足量、足疗程', '效果不好就尽早关节镜清理，两者必须联合', f'''
{rec(6, '确诊或高度怀疑后，可尝试<mark>足量、足疗程的敏感抗菌药物</mark>；若疗效不佳，应<b>尽早关节镜下清理</b>，且外科干预须与抗菌药物联合实施。')}
<div class="chain"><h4>抗菌药物疗程：总计 4~6 周</h4>
<div class="abx"><div class="iv"><b>静脉给药 ≥2 周</b><span>直到症状缓解、炎症指标基本正常</span></div><div class="po"><b>口服巩固 2~4 周</b><span>改为敏感口服药物</span></div></div></div>
{tb(['环节', '要点'], [
    ['经验性用药', '穿刺取样后开始；覆盖<b>葡萄球菌及常见革兰阴性杆菌</b>，建议<b>万古霉素联合广谱抗菌药物</b>'],
    ['调整', '病原体和药敏结果回报后，按结果调整'],
    ['初始配合', '可联合<b>关节腔灌洗</b>'],
    ['无效时', '<span class="r">尽快关节镜下充分冲洗清理</span>'],
], 'fc')}
{cols(key('保留移植物', '多项研究：<b>保留移植物 + 关节镜清理 + 全身抗菌药物</b>，在非晚期感染中感染控制率较高。严格把握适应证时，与移除后二期重建的长期主观功能无明显差异。'),
      key('早期移除', '<b>严重感染、延迟诊断或骨隧道明显受累</b>者，早期移除移植物可显著降低复发率和再次清理次数。', 'red'))}
''')

# ============================ 09 再次清理 ============================
page('REPEAT DEBRIDEMENT', '再次清理', '一次没控制住，立即再清理', '20%~30% 的患者需要多次清理，但次数不是越多越好', f'''
{rec(7, '初次关节镜清理后感染控制不佳，应<mark>立即再次清理</mark>，并根据病原学结果动态调整抗菌药物。多次清理 + 敏感抗菌药物仍无法控制，且 MRI 或关节镜发现<b>移植物相关感染</b>时，应移除移植物及所有内固定物，感染控制后择期重建。')}
{fig(3, 'biofilm', '另一例关节镜术后膝关节化脓性感染：A 内侧间室生物膜堆积（*）；B 清理后。M.C. 股骨内髁，M.T. 胫骨内侧平台，M.M. 内侧半月板。', BIO, '50% 50%', 'bio')}
{tb(['情形', '处理'], [
    ['症状反复、炎症指标<b>反弹</b>', '再次清理'],
    ['短期内症状与指标<b>无明显好转</b>', '及时二次关节镜清理'],
    ['<span class="r">≥3 次</span>清理 + 骨隧道炎症明显、移植物被<b>脓苔和纤维素广泛包裹</b>', '移植物和固定物已成持续感染源 → <b>尽早移除</b>，不主张继续增加清理次数'],
], 'fc')}
''')

# ============================ 10 移除指征 ============================
page('GRAFT REMOVAL', '移植物去留', '移植物什么时候必须拿掉', '满足以下任一条，即移除移植物及内固定物', f'''
{rec(8, '移除指征满足其一：① <b>持续感染</b>：多次清理 + 敏感抗菌药物后仍有关节感染表现或炎症标志物异常；② <b>移植物结构性失效</b>：肉眼可见溶解、失活或严重松弛；③ <b>晚期慢性感染伴骨破坏</b>：隧道明显扩大、骨质破坏或骨髓炎。')}
{pair(4, 'graft', 'as2', '重建时移植物：结构完整', '感染病例首次冲洗清理时所见', '关节镜下移植物外观对比。左图来自常规解剖双束重建；右图来自一例 ACL 重建术后感染。', SMA + '；' + CRO)}
{tb(['所见', '处理'], [
    ['表面附着少量纤维蛋白渗出，<b>结构完好</b>', '<b>保留</b>'],
    ['肉眼可见溶解、失活或严重松弛；肌腱呈<span class="r">灰白或黄褐色</span>', '已丧失力学功能 → <b>移除</b>'],
    ['MRI、CT 或术中证实隧道骨髓炎、明显扩大或节段性骨缺损', '移除 + 骨隧道清理、植骨或骨段切除'],
], 'fc')}
<p class="note"><b>高毒力或特殊病原体</b>（MRSA、分枝杆菌、真菌）与保留移植物失败显著相关。</p>
''')

# ============================ 11 二期翻修 ============================
page('REVISION', '二期翻修', '二期翻修：三个前提，间隔 ≥3 个月', '核心前提只有一个：感染真正控制住', f'''
{rec(9, '满足以下条件方可二期翻修重建：① 病原体完全清除、炎症指标正常；② 膝关节<b>伸直 0°、屈曲 ≥120°</b>；③ 影像学无活动性骨髓炎，骨与软组织条件满足重建要求。移除移植物到翻修的间歇期一般<mark>不少于 3 个月</mark>。')}
{fig(5, 'ct', 'ACL 重建失败病例的 CT 冠状位（A）与矢状位（B），测量胫骨隧道增宽。翻修前需评估隧道与骨质条件。', KSR, '50% 50%', 'ctw')}
{cols(tb(['情形', '文献报道的间歇期'], [
    ['总体范围', '6 周至 9 个月'],
    ['控制良好、无骨髓炎', '6~12 周'],
    ['合并骨髓炎', '3~6 个月'],
    ['MRSA、真菌等难治菌', '<span class="r">应延长</span>'],
], 'fc'), key('共识的选择', '三个前提都满足后，间歇期<b>不少于 3 个月</b>；再按感染控制与骨、软组织恢复情况<b>个体化决策</b>。'))}
''')

# ============================ 12 愈合标准 ============================
page('OUTCOME', '临床愈合', '感染控制的"达标线"', '四条同时满足，才算临床愈合', f'''
{rec(10, 'ACL 重建术后感染临床愈合标准：① 体温持续正常；② 切口愈合良好，无红、肿、热、痛、渗出或窦道，无自发痛、压痛及积液；③ 血清 CRP、ESR 回到参考范围；④ 膝关节<b>伸直 0°、屈曲 ≥120°</b>。')}
<div class="quad"><div><b>01</b><h5>体温</h5><p>持续正常</p></div><div><b>02</b><h5>局部</h5><p>切口愈合，无红、肿、热、痛、渗出、窦道；无积液</p></div><div><b>03</b><h5>化验</h5><p>CRP、ESR 回到参考范围</p></div><div><b>04</b><h5>活动度</h5><p>伸直 0°<br>屈曲 ≥120°</p></div></div>
{stats(('≥1', '项', '所有患者恢复至少一项运动'), ('全部', '', '患者重返工作'), ('83.8', '%', '恢复原有工作强度'))}
{key('不只看化验单', 'Themessl 等的长期随访：Lysholm 评分和 IKDC 评分虽较未感染者<b>略有下降</b>，但整体处于临床可接受范围。<br>所以定义"愈合"时，除了体温、切口和化验，还要看<mark>活动度和主观功能是否恢复到可接受水平</mark>。', 'plain')}
''')

# ============================ 13 功能恢复 ============================
page('REHABILITATION', '功能恢复', '保住移植物后，分三段练回来', '保护性、分阶段、个体化', f'''
{rec(11, '对成功保留移植物者，术后功能恢复分三个阶段：<b>急性感染期</b>控制炎症与疼痛、维持活动度、防止肌肉失用；<b>感染控制期</b>恢复全范围活动度和初步肌力、过渡到完全负重；<b>功能恢复期</b>强化肌力耐力与神经肌肉控制。')}
<div class="steps s3c">
<div><b>阶段一</b><h5>急性感染期 · 清理后早期</h5><p><b>等长肌力训练</b>，可先部分负重；病情稳定后开始关节活动度训练，以<b>被动或辅助主动</b>为主</p></div>
<div><b>阶段二</b><h5>感染控制期 · 指标改善后</h5><p>逐渐开展<b>主动关节活动</b>，必要时在专业人员指导下被动牵伸；疼痛和肿胀允许时逐步加负重，直至<b>完全负重</b></p></div>
<div><b>阶段三</b><h5>功能恢复期 · 感染愈合后</h5><p>高强度抗阻、平衡、本体感觉及耐力训练；逐步引入<b>跑、跳、变向</b>等进阶技能，为重返运动做准备</p></div>
</div>
{key('原则', '在<b>感染有效控制</b>的前提下开始，并根据感染严重程度、清理次数和关节局部反应<span class="wave">动态调整</span>，目标是防止关节僵硬和肌肉萎缩。')}
{key('移植物已移除、尚未翻修的人', '重点放在<b>控制炎症反应、恢复关节活动度、维持肌力</b>和改善基本日常功能，为二期翻修打基础。', 'red')}
''')

# ============================ 14 预防 ============================
page('PREVENTION', '围术期预防', '预防：去定植、预防用药、无菌规范', '多数风险在切皮前就可以干预', f'''
{rec(12, '术中严格执行<b>无菌规范</b>（皮肤消毒、术野保护、移植物处理）。术前<mark>皮肤去定植</mark>；切皮前 <span class="r">30~60 min</span> 静脉预防性应用<b>一代或二代头孢菌素</b>；MRSA 定植或 β‑内酰胺类过敏者，建议用<b>万古霉素</b>。')}
<div class="trio"><div><b>术前去定植</b><span>金黄色葡萄球菌定植或高风险者，术前 5 d：<b>2% 莫匹罗星</b>鼻前庭每日 2 次 + <b>2%~4% 氯己定</b>全身清洁每日 1 次</span></div><div><b>预防用药</b><span>切皮前 30~60 min 静脉给予一代或二代头孢菌素；MRSA 定植或过敏者换万古霉素</span></div><div><b>移植物处理</b><span>无菌管理是基础；<b>万古霉素溶液浸泡移植物</b>对预防感染有一定意义</span></div></div>
{tb(['风险来源', '相关因素'], [
    ['患者自身', '男性、肥胖、吸烟、糖尿病、糖皮质类固醇使用史、既往膝关节术史'],
    ['局部皮肤', '切口区域有<span class="r">活动性皮肤感染或皮肤病变</span>时，不宜进行'],
    ['术式因素', '同期软骨、半月板或其他韧带术式：时间延长、器械反复进出关节腔'],
    ['翻修', 'ACL 翻修重建的感染率<b>显著高于</b>初次重建'],
], 'fc')}
<p class="note">围术期还应评估并优化全身状况及可干预的危险因素。</p>
''')

# ============================ 15 流程 ============================
FL = [('怀疑', '五个信号 + CRP 降不下来或二次升高'),
      ('穿刺', '抗菌药物前取关节液：常规、生化、需氧/厌氧培养，必要时 mNGS'),
      ('确诊', '症状 + 任一项：白细胞 >20×10⁹/L 且中性粒 >90% · 培养阳性 · 病理化脓'),
      ('起始', '经验性万古霉素 + 广谱，可配合关节腔灌洗；按药敏调整'),
      ('清理', '疗效不佳 → 尽早关节镜清理，联合敏感抗菌药物'),
      ('再清理', '症状反复 / 指标反弹 / 短期无好转 → 立即再次清理'),
      ('移除', '多次清理仍不控、移植物失效或骨破坏 → 移除移植物与内固定'),
      ('翻修', '感染控制、伸 0° 屈 ≥120°、无活动性骨髓炎，间隔 ≥3 个月')]
page('ALGORITHM', '诊疗流程', '一张图串起全流程', '从怀疑到翻修，每一步的触发条件', '<div class="fl">' + ''.join(
    f'<div><em>{a}</em><p>{b}</p></div>' for a, b in FL) + '</div>' +
    key('', '感染控制后：抗菌药物总疗程 4~6 周 → 达到四条愈合标准 → 三阶段功能恢复。', 'red'))

# ============================ 16 总结 ============================
SUM = [('定义', '术后 90 d 内，深部切口、关节腔及骨隧道的感染；≤30 d 早期，31~90 d 晚期'),
       ('表现', '疼痛肿胀、发热、皮温高、渗液或窦道、活动受限；表皮葡萄球菌可不典型'),
       ('指标', 'CRP 3~5 d 达峰后应回落；持续高、降得慢或二次升高要警惕'),
       ('穿刺', '先穿刺再用药；需氧 + 厌氧培养，反复阴性考虑 mNGS'),
       ('确诊', '症状 + 白细胞 >20×10⁹/L 且中性粒 >90%，或培养阳性，或病理化脓'),
       ('用药', '万古霉素 + 广谱起步；静脉 ≥2 周 + 口服 2~4 周，共 4~6 周'),
       ('清理', '疗效不佳尽早关节镜清理；控制不佳立即再清理'),
       ('移除', '持续感染、移植物失效、骨破坏，满足其一即移除'),
       ('翻修', '三个前提 + 间隔不少于 3 个月'),
       ('愈合', '体温、切口、CRP/ESR、伸 0° 屈 ≥120°，四条都达标'),
       ('预防', '去定植 + 切皮前 30~60 min 头孢 + 无菌规范 + 万古霉素浸泡移植物')]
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

.cover .cv-stat small{font-size:24px;margin-left:2px}
.cv-fig img{object-position:50% 50%!important}
.fig.flex .fi{height:min(var(--fh,300px),560px)}
.fig.wide img,.fig.ct img{object-fit:contain;background:#000}
.fig.ct .fi{background:#000}
.pair .pp{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.pair .fi{position:relative;height:min(var(--fh,300px),420px);background:#111}
.pair img{width:100%;height:100%;object-fit:cover;display:block}
.pair em{position:absolute;left:0;bottom:0;background:rgba(0,0,0,.66);color:#fff;font-style:normal;font-size:.72em;padding:4px 12px}
.tl{position:relative;padding:44px 0 34px}
.tlbar{display:flex;height:64px}
.tlbar>div{display:flex;flex-direction:column;justify-content:center;padding-left:16px;font-weight:700;font-size:.9em;line-height:1.2}
.tlbar small{font-weight:400;font-size:.78em;margin-top:4px}
.tlbar .e{width:33.3%;background:var(--red);color:#fff}.tlbar .l{flex:1;background:var(--tan);color:var(--ink)}
.tlx span{position:absolute;bottom:0;transform:translateX(-50%);font-size:.7em;color:var(--sub);font-family:R}
.tlx span:first-child{transform:none}.tlx span:last-child{transform:translateX(-100%)}
.tlpk{position:absolute;top:0;font-size:.7em;color:var(--red);font-weight:700;white-space:nowrap;border-bottom:2px solid var(--red);padding-bottom:4px}
.flow{display:grid;grid-template-columns:repeat(5,1fr);border-top:2px solid var(--ink);border-bottom:1px solid var(--hair)}
.flow>div{padding:12px 12px 14px 0}.flow>div+div{padding-left:14px;border-left:1px solid var(--hair)}
.flow b{font-family:R;font-weight:900;color:var(--red);font-size:1.1em;display:block}
.flow h5{font-size:.78em;margin:2px 0 6px;line-height:1.35}.flow p{font-size:.72em;line-height:1.5}
.abx{display:flex;height:96px;margin-top:4px}
.abx>div{display:flex;flex-direction:column;justify-content:center;padding:0 20px;line-height:1.35}
.abx b{font-size:.92em}.abx span{font-size:.72em;margin-top:4px}
.abx .iv{width:42%;background:var(--red);color:#fff}.abx .po{flex:1;background:var(--tan)}
.quad{display:grid;grid-template-columns:repeat(4,1fr);border-top:2px solid var(--ink);border-bottom:1px solid var(--hair)}
.quad>div{padding:14px 14px 16px 0}.quad>div+div{padding-left:16px;border-left:1px solid var(--hair)}
.quad b{font-family:R;font-weight:900;color:var(--red);font-size:1.1em;display:block}
.quad h5{font-size:.86em;margin:2px 0 6px}.quad p{font-size:.8em;line-height:1.5}
.steps.s3c{grid-template-columns:repeat(3,1fr)}.steps.s3c p{font-size:.8em}
.stats small{font-size:26px}
.fl{display:flex;flex-direction:column;border-top:2px solid var(--ink)}
.fl>div{display:flex;gap:22px;align-items:baseline;padding:13px 4px 13px 0;border-bottom:1px solid #ebe5da;position:relative}
.fl>div:nth-child(odd){background:var(--zeb)}
.fl em{font-style:normal;font-family:R;font-weight:900;color:#fff;background:var(--red);flex:none;width:104px;text-align:center;font-size:.92em;padding:2px 0}
.fl>div:not(:last-child) em:after{content:"↓";position:absolute;left:44px;bottom:-15px;color:var(--red);font-size:20px;line-height:1;font-family:S;z-index:2}
.fl p{font-size:.92em;line-height:1.5}
.steps p b,.trio span b,.flow p b,.quad p b{display:inline;font-family:S;color:inherit;font-size:inherit;font-weight:700}
.tlx span{white-space:nowrap}
.fig.bio .fi{height:340px;background:#fff}.fig.bio img{object-fit:contain;background:#fff}
.fig.ctw .fi{height:380px;background:#000}.fig.ctw img{object-fit:contain}
'''.replace('{FONTS}', FONTS)
total = len(CARDS)
html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, (cls, b) in enumerate(CARDS, 1):
    html += f'<section class="card {cls}">' + b.replace('{N}', f'{i:02d} / {total:02d}') + '</section>'
open(os.path.join(OUT, 'cards.html'), 'w').write(html + '</body></html>')
print('cards', total)
