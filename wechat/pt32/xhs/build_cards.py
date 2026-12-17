#!/usr/bin/env python3
"""肌骨查体④ 肩周神经卡压、冻结肩与投掷肩 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 9、10、11 章。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64
from PIL import Image

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []


def src(n): return os.path.join(WORK, f'fig{n}.png')


def b64(n): return 'data:image/png;base64,' + base64.b64encode(open(src(n), 'rb').read()).decode()


def asp(n):
    w, h = Image.open(src(n)).size; return w / h


def F(n, cap, no=None):
    return (n, cap, no or n.replace('zh', '').replace('_', '.'))


def row(*figs, cls=''):
    sa = sum(asp(f[0]) for f in figs); gaps = 22 * (len(figs) - 1)
    inner = ''.join(f'<figure style="flex:{asp(f[0]):.4f} 1 0"><img src="{b64(f[0])}"><figcaption><b>图 {f[2]}</b><i>｜</i>{f[1]}</figcaption></figure>' for f in figs)
    return f'<div class="frow {cls}" style="--sa:{sa:.4f};--gp:{gaps}px">{inner}</div>'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><span>{i+1}</span><div>{t}</div></li>' for i, t in enumerate(items)) + '</ol>'


def box(label, html, kind=''):
    return f'<div class="box {kind}"><b class="lab">{label}</b>{html}</div>'


def side(fig_html, text_html, rev=False):
    return f'<div class="side{" rev" if rev else ""}">{fig_html}<div class="txt">{text_html}</div></div>'


def two(a, b): return f'<div class="two"><div class="col">{a}</div><div class="col">{b}</div></div>'


SECS = ['肩周神经卡压','僵硬肩','投掷肩']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>④</em></span><span class="issue">神经卡压、冻结肩、投掷肩</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 9–11 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>4<small>期</small></div></div>
  <div class="cv-topic">肩　·　神经卡压、冻结肩与投掷肩</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('9_6')}"><img src="{b64('9_17')}"></div>
  <div class="cv-row3"><img src="{b64('9_14')}"><img src="{b64('11_3')}"><img src="{b64('9_4')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>肩胛上神经</div><div><b>02</b>肌皮、肩胛下神经</div><div><b>03</b>腋神经与三角肌</div>
    <div><b>04</b>僵硬肩与冻结肩</div><div><b>05</b>投掷肩的适应</div><div><b>06</b>投掷肩查体</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、肩周神经卡压 =================
page(0, '肩部的神经问题，先定位', '疼痛、烧灼感、麻木、无力，可能来自神经，也可能来自肌腱', f'''
<table class="tbl"><tr><th style="width:22%">神经</th><th style="width:40%">支配的肌肉</th><th>常见受累原因</th></tr>
<tr><td>肩胛上神经</td><td>冈上肌、冈下肌</td><td>切迹处卡压、盂唇旁囊肿、过顶运动</td></tr>
<tr><td>肌皮神经</td><td>喙肱肌、肱二头肌、肱肌；前臂外侧感觉</td><td>过度牵拉、负重、术中牵开</td></tr>
<tr><td>肩胛下神经</td><td>肩胛下肌（上、下部）</td><td>位置深，很少受伤</td></tr>
<tr><td>腋神经</td><td>三角肌、小圆肌；肩外侧感觉</td><td>肩前脱位、肱骨骨折、四边孔卡压</td></tr></table>
<h3>肩胛上神经：看哪块肌肉没劲</h3>
<div class="three">
{box('只有冈下肌弱', '卡压在<b>冈盂切迹</b>。')}
{box('冈上、冈下都弱', '卡压位置更高，在<b>肩胛上切迹</b>。')}
{box('只有冈上肌弱', '更像冈上肌本身的问题。')}
</div>
{two(box('确认靠组合', '单个试验只能起支持作用，通常要<b>两个以上阳性</b>，再加上影像和病史。疼痛程度取决于卡压部位和感觉支走向，有时<b>可以不痛</b>。'), box('别拖', '受累轻微时诊断难，却正是干预的好时机；拖到神经肌肉单元走向不可逆就晚了。神经阻滞这类短时抑制试验可帮助快速判断。'))}''')

page(0, '肩胛上神经：两个卡压点', '肩胛上切迹多见，冈盂切迹其次', f'''
{side(row(F('9_3', '肩胛骨后面观，箭头示肩胛上切迹'), cls='v w420'),
      box('肩胛上切迹', '大部分由骨构成，像一个孔；Rengachary 把它分成 <b>6 型</b>，宽窄深浅不一，可被横韧带盖住，甚至完全骨化，对神经形成“吊索”样压迫。') +
      box('冈盂切迹', '位于肩胛冈外 1/3 与关节盂之间，连通冈上窝与冈下窝。其上的冈盂韧带出现率报道不一，<b>低则 14%，高则人人都有</b>，<mark>手臂内收时绷紧</mark>。'))}
{two(box('其他原因', '脂肪瘤、骨内腱鞘囊肿；有盂肱关节不稳病史者，要想到<b>盂唇旁囊肿</b>。过顶运动员可能没有明显解剖因素，单纯是动态卡压。'),
     box('辅助检查', 'X 线、CT、磁共振看骨折后遗、肿物和<b>肌肉萎缩</b>；肌电图和神经传导常能确诊。在切迹处做神经阻滞，疼痛缓解也有诊断价值。'))}''')

page(0, '冈上肌：Jobe 试验与 Yocum 征', '既要区分肩袖病变，也要看肩峰下间隙', f'''
{row(F('9_4', 'Jobe 试验（空罐试验）'), F('9_5', 'Yocum 征'))}
<table class="tbl"><tr><th style="width:34%">Jobe 试验以什么算阳性</th><th style="width:22%">敏感度</th><th>特异度</th></tr>
<tr><td>疼痛</td><td>94%</td><td>46%</td></tr>
<tr><td>无力</td><td>78%</td><td>71%</td></tr>
<tr><td>疼痛或无力</td><td>99%</td><td>43%</td></tr></table>
{two(box('满罐试验', '肩胛平面外展 90°、<b>外旋 45°</b>，对抗向下的压力，以无力为阳性；以疼痛为阳性时，准确度与 Jobe 试验相近。'),
     box('Yocum 征', '手搭对侧肩，抗阻抬肘、<b>不耸肩</b>；疼痛提示前内侧撞击。敏感度 79%，特异度 40%。还要查 <b>Codman 点</b>（冈上肌腱止点）：手背贴腰、肩稍后伸内旋后按压。'))}''')

page(0, '冈下肌：重点查外旋', '单纯冈盂切迹卡压时，受累的只有这块肌肉', f'''
{row(F('9_6', 'Patte 征'), F('9_7', '冈下肌抗阻外旋试验'))}
{two(box('Patte 征', '外展 90°、屈肘 90°，对抗检查者阻力<b>外旋</b>。敏感度高、特异度低。'),
     box('抗阻外旋', '坐位，上臂贴身，屈肘 90°，前臂中立；抗阻外旋，以疼痛为阳性时敏感度 42–98%、特异度 54–98%；以<b>无力</b>为阳性，敏感度更高。'))}
<div class="stats"><div class="hot"><b>肌电图</b><span>潜伏期延长、纤颤电位提示冈上、冈下肌失神经</span></div><div><b>吹号征</b><span>双手送到嘴边，患侧需外展代偿</span></div><div><b>先保守</b><span>首选在专业人员指导下复健</span></div></div>''')

page(0, '肌皮神经：屈肘看两次', '前臂旋后、旋前各测一次', f'''
{row(F('9_9', '前臂旋前位测屈肘'), F('9_10', 'Speed 征'))}
{two(box('解剖', '来自臂丛外侧束（C5、C6，部分 C7）；支配喙肱肌、肱二头肌、肱肌，感觉管<b>前臂外侧</b>。通常在喙突下 <b>5–8 厘米</b>穿入喙肱肌，近的只有 3 厘米。'),
     box('怎么测', '看上臂前侧有无萎缩，与健侧比较。旋后位还能屈肘（<b>肱桡肌</b>代偿），但明显弱于健侧；<mark>旋前位</mark>去掉肱桡肌的作用，才能看清真正的屈肘力量。'))}
{two(box('长头腱', 'Speed 征：伸肘、掌心向上，抗阻前屈，敏感度 40–80%、特异度 35–97%。Yergason 征：屈肘 80°，抗阻旋后，结节间沟痛为阳性。'),
     box('原因与转归', '长时间过度牵拉、过顶投掷、举重、提重物，或突然被拉到后伸位；肩部开刀中也可能被牵开器压伤。多数在 <b>4 个月内</b>自行恢复。'))}''')

page(0, '肩胛下神经：查内旋', '上、下肩胛下神经分别支配肌肉上、下部', f'''
{row(F('9_11', '压腹试验'), F('9_12', 'Gerber 试验'), F('9_13', '熊抱试验'))}
<table class="tbl"><tr><th style="width:22%">试验</th><th>做法</th></tr>
<tr><td>压腹</td><td>屈肘、手放腹前，用力压腹，检查者从肘部施加相反的力</td></tr>
<tr><td>Gerber</td><td>肩后伸内旋、屈肘，手背贴腰，抗阻把手推离后背</td></tr>
<tr><td>熊抱</td><td>手掌搭对侧肩、肘在身前，保持内旋，检查者向外旋方向拉</td></tr></table>
{box('解剖', '上、下肩胛下神经多起自臂丛后束，下肩胛下神经也可来自腋神经（约 25%）；分别在肌腱交界内侧约 <b>38.5 mm</b>、<b>31.9 mm</b> 处入肌。肩胛下肌负责内旋，下部纤维还能压低肱骨头、对抗前脱位。')}
{two(box('受累时', '主动内旋时痛；被动外旋略增大，末端隐痛。'),
     box('少见', '走行深，受伤少见；可见于关节镜后方入路或关节囊松解时热损伤。'))}''')

page(0, '腋神经：肩部常受伤的神经', '运动损伤中约占周围神经损伤的 10%', f'''
<div class="stats"><div class="hot"><b>10%</b><span>运动相关周围神经损伤中腋神经所占比例</span></div><div><b>3.56 cm</b><span>到喙突前内侧尖的平均距离</span></div><div><b>7.4 cm</b><span>到肩峰后外侧的平均距离</span></div></div>
{two(box('走行', '来自臂丛后束（C5、C6），与旋肱后血管一起穿过<b>四边孔</b>，紧贴下方关节囊，再绕肱骨外科颈，支配三角肌和小圆肌，感觉管肩外侧皮肤。'),
     box('四边孔的边界', '上：肩胛下肌前缘、小圆肌；下：大圆肌上缘；内：肱三头肌长头；外：肱骨外科颈。外展超过 45° 时，神经离关节更近。'))}
<table class="tbl"><tr><th style="width:26%">三角肌</th><th>由哪支支配</th></tr>
<tr><td>前部</td><td>始终由<b>前支</b>支配</td></tr>
<tr><td>中部</td><td>前支 56%，后支 44%</td></tr>
<tr><td>后部</td><td>后支 92%</td></tr></table>
{box('常见原因', '<b>肩前脱位</b>、肱骨骨折、直接撞击、四边孔卡压；三角肌肌内注射也有风险。越早发现越好，拖久了可能无法修复。', 'warn')}''')

page(0, '三角肌分三部分测', '冈上肌和肱二头肌能代偿外展，只看能不能抬手不够', f'''
{row(F('9_14', '前部：仰卧'), F('9_15', '中部：坐位'))}
{row(F('9_16', '后部：俯卧'), F('9_17', 'Akimbo 试验'))}
<table class="tbl"><tr><th style="width:16%">部分</th><th>姿势与做法</th></tr>
<tr><td>前部</td><td>仰卧，外展 90°、屈肘 90°、内旋，向上抬臂，摸锁骨部收缩</td></tr>
<tr><td>中部</td><td>坐位，同样姿势向侧方抬臂，摸肩峰部收缩</td></tr>
<tr><td>后部</td><td>俯卧，肘前面搭在床沿、前臂自然下垂，抬臂离床，摸肩胛冈部；同姿势<b>外旋</b>测小圆肌</td></tr>
<tr><td>Akimbo</td><td>双手叉腰、前臂旋前、屈肘，冠状面外展；做不到提示三角肌单独无力</td></tr></table>
<p class="note">再查肩外上方感觉；肌电图失神经改变 7–10 天才出现</p>
''')

# ================= 二、僵硬肩 =================
page(1, '僵硬肩：丢的是被动活动度', '因为痛不敢动，不等于僵硬', f'''
<div class="stats"><div class="hot"><b>&lt;100°</b><span>前屈</span></div><div><b>&lt;10°</b><span>外旋</span></div><div><b>L5</b><span>内旋够不到 L5 水平</span></div></div>
<p class="note">Diercks 等给出的参考：三项同时达到，提示僵硬肩。真正的僵硬几乎都来自肩关节内部</p>
{box('名称', 'Codman 首先称之为“<b>冻结肩</b>”，Neviaser 称“<b>粘连性关节囊炎</b>”。ISAKOS 建议用“僵硬肩”统称活动度受限，再分原发和继发。')}
{two(box('常见原因', '特发性（粘连性关节囊炎，即冻结肩）、肩袖病变、盂肱关节骨关节炎、外伤后、开刀后。'),
     box('要问的病史', '起病是慢还是急，有无外伤；<b>糖尿病</b>等代谢内分泌疾病、肿瘤、神经和心脑血管病、高血脂、掌腱膜挛缩；有无无力和麻木；夜间痛；之前做过哪些处理、效果如何。'))}
{two(box('看', '脱到腰部，从前、侧、后三面看，<b>与健侧对比</b>：静息姿势、萎缩分布（提示病程长短和受累结构）、旧伤或开刀瘢痕。'),
     box('先排除颈部', '有无力或感觉减退，就做完整的神经查体；<span class="red">一定要排除颈源性牵涉痛</span>。'))}''')

page(1, '冻结肩：各个方向都丢', '主动、被动对比，分清是肌肉问题还是关节问题', f'''
{two(box('全方位 vs 单一平面', '特发性冻结肩<b>被动活动全方位丢失</b>；外伤、痉挛等引起的挛缩，可能只在一个平面受限，其他平面相对保留。记录没受限的方向，可避免日后不必要的松解。'),
     box('怎么测', '前屈、外展、内旋、外旋四个方向，与健侧比较。怕痛时可<b>仰卧</b>测前屈、外展、外旋；外展 90° 位内外旋有助于发现 GIRD。<mark>一手固定肩胛</mark>，排除肩胛胸壁代偿。'))}
{two(box('还要查', '主动活动时看三角肌和肩胛周围肌肉控制；被动活动时留意<b>痉挛</b>；所有肩袖肌力和迟滞征，疼痛弧、Jobe、落臂、压腹、熊抱试验。'),
     box('化验', '冻结肩没有特异指标。空腹血糖、糖化血红蛋白看糖代谢；甘油三酯；白细胞、C 反应蛋白、血沉帮助发现隐匿感染。'))}
{box('X 线必须拍', '正位（Grashey）和腋位。特发性冻结肩和肩袖撕裂 X 线应正常；骨关节炎、钙化性肌腱炎一拍便知。文献中有保守观察很久后才发现原发或转移肿瘤的病例。', 'warn')}''')

page(1, '磁共振怎么看冻结肩', '不是诊断必需，主要用来排除其他原因', f'''
{row(F('10_3zh', '喙肱韧带增厚', '10.3'), F('10_4', 'a 正常盂肱下韧带约 2 mm b、c 增厚至 4–7 mm'))}
{two(box('提示冻结肩', '肩袖间隙软组织增厚、纤维化，可包绕喙肱韧带和盂肱上韧带；结节间沟旁软组织增厚。<b>喙肱韧带 &gt;3 mm</b> 强烈提示冻结肩；冻结期盂肱下韧带和关节囊可增厚到 4–7 mm。'),
     box('别被片子带偏', '临床已明确的冻结肩，磁共振<b>假阳性</b>不少；常被报“肩袖部分撕裂”，实为滑膜炎引起的水肿。临床表现一致时，片子不该左右处理方向。'))}
<table class="tbl"><tr><th style="width:30%">Bain 分类</th><th>举例</th></tr>
<tr><td>关节内</td><td>关节面缺损、退变、骨折；滑膜炎症、晶体性疾病</td></tr>
<tr><td>关节囊</td><td>盂唇、韧带撕裂；关节囊炎、挛缩</td></tr>
<tr><td>关节外</td><td>肌肉病变、脂肪浸润；肌腱撕裂、钙化；骨折畸形愈合、皮肤挛缩</td></tr></table>''')

# ================= 三、投掷肩 =================
page(2, '投掷的六个时相', '整个动作约 2 秒，前三个时相占 75%', f'''
<table class="tbl"><tr><th style="width:20%">时相</th><th style="width:28%">起止</th><th>肩在做什么</th></tr>
<tr><td>挥臂准备</td><td>开始 → 前腿抬到高点</td><td>轻度外展内旋，受力小</td></tr>
<tr><td>早期上举</td><td>前腿高点 → 前脚着地</td><td>三角肌、冈上肌、冈下肌带肩外展外旋</td></tr>
<tr><td>晚期上举</td><td>前脚着地 → 肩外旋极限</td><td>肩胛后缩；肩胛下肌、胸大肌、背阔肌<b>离心收缩</b>稳住关节</td></tr>
<tr><td>加速</td><td>外旋极限 → 出手</td><td>肩胛前伸，肱骨水平外展并内旋</td></tr>
<tr><td>减速</td><td>出手 → 内旋、伸肘极限</td><td><span class="red">冲击大</span>，后方肩袖离心收缩刹车</td></tr>
<tr><td>随挥</td><td>到动作结束</td><td>前锯肌、斜方肌、菱形肌离心减速肩胛</td></tr></table>
<p class="note">减速期：没传到球上的能量全要由肩来消化，盂肱关节承受很大的牵拉和剪切力，被视为冲击和风险都大的时相</p>
<div class="stats"><div class="hot"><b>1200</b><span>牛顿：减速期让手臂停下来所需的力</span></div><div><b>2 秒</b><span>一次投掷的时长</span></div><div><b>75%</b><span>前三个时相所占时间</span></div></div>''')

page(2, '投掷肩的适应：外旋多、内旋少', '是高水平投掷所需，但管理不好会变成病', f'''
<div class="stats"><div class="hot"><b>&gt;20°</b><span>投掷侧内旋比对侧少，称 GIRD</span></div><div><b>141°</b><span>职业投手外展 90° 位平均外旋</span></div><div><b>61%</b><span>职业投手投掷侧沟槽征阳性</span></div></div>
{side(row(F('11_3', '右利手投手：投掷侧肩胛略低，下内缘更突出'), cls='v w300'),
      box('软组织', '后下方关节囊<b>肥厚、挛缩</b>，内旋减少；前方关节囊反复牵拉而松弛，形成“微不稳”。总活动弧与对侧相差仅 7–9°。') +
      box('骨性', '投掷侧肱骨后倾比对侧多 <b>10–17°</b>：反复投掷让生长期的肱骨近端没能正常“转回来”。') +
      box('SICK 肩胛', '肩胛位置异常、下内缘突出、喙突痛、运动障碍；肩胛前伸、胸小肌挛缩。'))}
<p class="note">GIRD 与 SLAP 损伤、肩袖关节面侧部分撕裂、内撞击和外撞击都有关；内撞击指后上盂唇与肩袖关节面、大结节之间的异常接触</p>''')

page(2, '投掷肩查体：先查整条动力链', '下肢、骨盆、躯干出问题，压力都会传到肩', f'''
{side(row(F('11_2', '12 岁棒球运动员单腿蹲时躯干失衡'), cls='v w300'),
      box('要问', '疼痛部位、频率、诱因；神经症状；出现在哪个投掷时相；先发还是后援、局数、场次、过去一年休息多久；<b>球速、控球下降</b>；手臂发沉无力（“dead arm”）。') +
      box('核心与髋', '抗阻卷腹、单腿站立看 Trendelenburg 征、<b>单腿蹲</b>看骨盆倾斜或旋转代偿；仰卧查髋活动度和撞击。'))}
{two(box('看和摸', '脱上衣看淤青、萎缩、肿胀、手指颜色、翼状肩胛；摸肱骨头、大结节、后方关节线、结节间沟、喙突、肩锁关节。'),
     box('量', '站立和仰卧位，测<b>外展 90° 位内外旋</b>和总活动弧，两侧对比，不让肩胛代偿；再用测力计测各肌力量。'))}''')

page(2, '投掷肩的特殊试验', '运动员身上，单个试验常不够可靠，要几个一起看', f'''
{row(F('11_4', '外展 90° 位内旋：左为非投掷侧，右为投掷侧'))}
<table class="tbl"><tr><th style="width:22%">看什么</th><th style="width:48%">试验与做法</th><th>数据</th></tr>
<tr><td>SLAP</td><td>O'Brien：前屈 90°、水平内收 20°、拇指向下抗阻，再拇指向上重复；内旋痛、外旋痛减为阳性</td><td>运动员中敏感度 78%，特异度仅 11%</td></tr>
<tr><td>SLAP</td><td>Mayo 剪切试验：仰卧、屈肘 90°，外旋位被动上举；外展 90–120° 深部痛或弹响为阳性</td><td>敏感度 78%</td></tr>
<tr><td>前方盂唇</td><td>仰卧外展 90°、外旋 90° 恐惧试验 + 复位试验</td><td>敏感度 90%，特异度 85%</td></tr>
<tr><td>后方盂唇</td><td>Kim 试验、Jerk 试验（Jerk 可有弹响）</td><td>特异度 94%、98%；联合敏感度 97%</td></tr>
<tr><td>下方</td><td>沟槽征：下移 1、2、3 厘米分别为 1、2、3 度</td><td></td></tr></table>
''')

page(2, '别漏了胸廓出口综合征', '投掷运动员容易被忽略', f'''
{two(box('胸廓出口综合征', '投掷运动员容易漏掉。看手指有无<b>瘀点</b>；Wright（过度外展外旋、头转向对侧）、Adson（后伸、头转向患侧、深吸气）看桡动脉搏动减弱；Roos：外展 90°、屈肘 90°，双手开合 3 分钟。Adson + Roos 联合特异度 82%。'),
     box('“三件套”', 'O’Brien 试验、投掷试验、肱二头肌腱隧道压痛，联合查肱二头肌—盂唇复合体，敏感度很好。'))}
<p class="note">投掷肩的所有查体结果，都要结合它本身的适应性改变来解读，并与对侧比较</p>
{box('来源与说明', '整理自 Lane、Gobbi 等主编《肌骨体格检查的艺术》（Springer/ISAKOS，2023）第 9、10、11 章。图片为原书插图，图 10.3 英文标注已改为中文。读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体检查请在专业人员指导下进行。')}''')

EXTRA = '''
.cv-no{font-size:170px}
.cv-title{white-space:nowrap}
.side>.frow.v.w300{width:300px}
.side>.frow.v.w420{width:420px}
.side .txt>.frow{margin:0}
.cv-mid2{padding:28px 68px 0;display:flex;flex-direction:column;gap:16px}
.cv-main2{height:400px;background:#fff;border:1px solid var(--line);display:flex;align-items:center;justify-content:center;gap:8px;padding:10px}
.cv-main2 img{height:100%;min-width:0;object-fit:contain}
.cv-row3{display:flex;gap:16px;height:290px}
.cv-row3 img{flex:1;min-width:0;height:100%;object-fit:cover;border:1px solid var(--line)}
'''
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cards.css')).read().replace('{FONTS}', FONTS) + EXTRA
total = len(CARDS)
html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, (cls, b) in enumerate(CARDS, 1):
    html += f'<section class="card {cls}">' + b.replace('{N}', f'{i:02d} / {total:02d}') + '</section>'
open(os.path.join(OUT, 'cards.html'), 'w').write(html + '</body></html>')
print('cards', total)
