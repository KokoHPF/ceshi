#!/usr/bin/env python3
"""肌骨查体⑮ 膝韧带与半月板怎么查 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 48–50 章。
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


SECS = ['髌股关节稳定','交叉韧带与侧副韧带','半月板']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑮</em></span><span class="issue">膝韧带与半月板怎么查</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 48–50 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>15<small>期</small></div></div>
  <div class="cv-topic">膝　·　髌骨、韧带与半月板</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('49_1')}"><img src="{b64('49_3')}"><img src="{b64('49_6')}"></div>
  <div class="cv-row3"><img src="{b64('50_3')}"><img src="{b64('50_5')}"><img src="{b64('50_1')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>髌骨不稳</div><div><b>02</b>前交叉韧带</div><div><b>03</b>后交叉韧带</div>
    <div><b>04</b>后外侧角</div><div><b>05</b>侧副韧带</div><div><b>06</b>半月板</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、髌股关节 =================
page(0, '髌骨不稳：先分清五类原因', '“髌骨痛”和“髌骨不稳”不是一回事', f'''
<div class="stats"><div><b>5.8</b><span>每 10 万人年发生髌骨不稳</span></div><div class="hot"><b>29</b><span>青春期早期每 10 万人</span></div><div><b>3 个</b><span>站、坐、躺三种姿势都要查</span></div></div>
<table class="tbl"><tr><th style="width:26%">来源</th><th>常见问题</th></tr>
<tr><td>髌骨本身</td><td>高位或低位髌骨；内侧面发育不良（Wiberg C 型）</td></tr>
<tr><td>局部稳定结构</td><td>内侧髌股韧带（MPFL）等外伤性断裂</td></tr>
<tr><td>伸膝装置</td><td>Q 角增大、肌力不平衡</td></tr>
<tr><td>下肢力线</td><td>股骨、胫骨扭转增加，膝外翻，后足姿势</td></tr>
<tr><td>软组织</td><td>整体松弛</td></tr></table>
{two(box('病史怎么问', '起病方式、有无外伤、部位、性质，以及什么情况下加重。下楼、下坡时股四头肌离心收缩，髌骨后方软骨受压增大，容易痛。'),
     box('两个数据', '“上下楼痛”敏感度 <b>90%</b>，特异度只有 15%；“明确摩擦感但走路不痛”特异度 <b>96%</b>，敏感度只有 7%（针对髌股骨关节炎）。'))}
<p class="note">表现是一条谱：轻的只是久坐屈膝后前膝痛，重的是运动中髌骨向外脱出</p>''')

page(0, '站着看：力线、Q 角和髌骨高度', 'Q 角常被提起，诊断价值有限', f'''
{two(box('目测力线（Magee 法）', '两腿并拢：<b>内踝先碰</b>为内翻，<b>膝先碰</b>为外翻，膝和内踝同时碰为中立。目测与 X 线相关 r = 0.52，倾角仪 0.8、卡尺 0.76。顺带查下肢不等长。'),
     box('侧面看', '屈膝站立提示髌股关节退变；<b>膝过伸</b>提示整体松弛，是不稳的危险因素。<b>高位髌骨</b>与不稳相关，低位髌骨与前膝痛相关。'))}
<div class="stats"><div><b>12–20°</b><span>Q 角“正常”范围</span></div><div><b>女 &gt; 男</b><span>骨盆宽，角度大</span></div><div class="hot"><b>30°</b><span>屈膝测 Q 角重复性更好</span></div></div>
{box('Q 角的局限', '站立比坐位大，足内旋、旋前时增大。个体差异很大，<b>Q 角大并不等于会痛</b>，也未证实与髌骨半脱位有明确关系。可以记录，但别靠它下结论。', 'warn')}
{box('足的姿势', '正常步态中，足跟着地时距下关节旋后，支撑期旋前，到站立中期再转回旋后。髌股痛者常停留在旋前位，影响伸膝和胫骨外旋；病例对照研究中，这类人足的活动度更大、更偏旋前。')}''')

page(0, '单腿蹲和坐位观察', '看膝有没有往里扣，看髌骨怎么走', f'''
{box('单腿蹲（Livengood 法）', '患侧单腿站，对侧屈髋约 45°、屈膝约 90°，双臂前平举、两手合拢，然后下蹲。')}
<table class="tbl"><tr><th style="width:34%">评价指标（蹲侧）</th><th>达到几条</th></tr>
<tr><td>屈髋 &gt;65°</td><td rowspan="3">3 条为优，2 条良，1 条中；一条都做不到、失去平衡为差</td></tr>
<tr><td>髋内收/外展 &gt;100°</td></tr><tr><td>膝内外翻 &gt;10°</td></tr></table>
<div class="stats"><div><b>0.58</b><span>不同检查者信度</span></div><div class="hot"><b>0.68</b><span>同一检查者信度</span></div><div><b>外翻↑</b><span>髌股痛侧单腿负重时</span></div></div>
{two(box('坐着静态看', '<b>“蚱蜢眼”</b>：髌骨向上、向外，提示高位髌骨伴外倾，双侧时更明显。股四头肌萎缩往往是<b>整体</b>的，并不只是股内侧斜肌。屈 90° 时看胫骨结节相对髌骨中心是否偏外。'),
     box('J 字征', '坐位从屈 90° 主动伸直，若髌骨在伸直末段突然偏向外侧，划出倒 J 形轨迹，为髌骨轨迹不良。不同检查者间信度中等，研究样本偏小。'))}''')

page(0, '躺着查：恐惧、滑动和压磨', '没有哪一个试验能单独下诊断', f'''
<table class="tbl"><tr><th style="width:26%">试验</th><th style="width:44%">做法</th><th>解读</th></tr>
<tr><td>恐惧试验</td><td>屈膝 30°，在髌骨内缘向外推</td><td>受检者紧张、抗拒为阳性；有脱位史者仅 <b>39%</b> 阳性</td></tr>
<tr><td>动态恐惧试验</td><td>①向外推髌骨同时屈膝 ②改向内推再屈膝</td><td>先诱发、后消失才算阳性；有报道在确诊脱位者中全部阳性</td></tr>
<tr><td>内移滑动</td><td>拇指、示指把髌骨向内推，按髌骨宽度 4 等分计</td><td>&lt;1 份提示外侧紧张，&gt;3 份为活动过度；反向可查内侧</td></tr>
<tr><td>倾斜试验</td><td>向内掀起髌骨外缘，同时防止外移</td><td>判断外侧是否过紧；主观、信度差</td></tr></table>
{two(box('摩擦感', '坐在可调高度的床边，屈膝 90°，从坐到站再坐下，检查者手放髌股关节上，感受粗糙摩擦。'),
     box('压磨与 Clarke', '半卧、膝下垫枕，向后压髌骨，不痛再向下滑。记录：不痛／压痛／滑动痛。Clarke 试验（压住髌骨让受检者收缩股四头肌）较痛，建议放在后面且只做 1 次。'))}
<p class="note">内侧支持带压痛在髌骨不稳中信度较高。荟萃分析认为单个试验均不足以确诊或排除髌股痛，要组合起来看，再用影像确认</p>''')

# ================= 二、交叉韧带与侧副韧带 =================
page(1, 'Lachman 和前抽屉', '查前交叉韧带，Lachman 敏感度更高', f'''
{row(F('49_1', 'Lachman：仰卧屈膝 30°，固定股骨远端，向前拉胫骨近端'), F('49_2', '前抽屉：屈膝 90°，可坐在足上固定，向前拉胫骨'))}
<div class="stats"><div class="hot"><b>81%</b><span>Lachman 敏感度和特异度</span></div><div><b>38%</b><span>前抽屉敏感度</span></div><div><b>81%</b><span>前抽屉特异度</span></div></div>
{two(box('Lachman 怎么判', '前移比健侧大，且缺少坚硬终点为阳性。终点分 A（硬）和 B（软或无）。前移分级：1 度 1–5 mm，2 度 6–10 mm，3 度 &gt;10 mm。'),
     box('前抽屉的细节', '还要在胫骨<b>内旋、外旋 30°</b> 各做一次：内旋位阳性提示合并后交叉韧带、后外侧角损伤；外旋位阳性（Slocum）提示后内侧角损伤。急性肿胀时可减到屈 60–80°。'))}
<p class="note">“门挡”效应：半月板（尤其外侧）卡住胫骨，模拟出硬终点，造成前抽屉假阴性</p>''')

page(1, '轴移、Jerk 和 Losee', '查旋转不稳：外侧平台半脱位再复位', f'''
{side(row(F('49_3', '轴移：伸直位内旋加外翻，再慢慢屈膝'), cls='v w300'),
      box('轴移试验', '伸膝时给胫骨<b>内旋 + 外翻</b>，前交叉韧带缺失时外侧平台向前外半脱位；继续屈膝，髂胫束由伸膝转为屈膝作用，在屈 <b>20–30°</b> 时把平台拉回，出现可见的“咯噔”复位。两侧都阳性时要想到整体松弛。') +
      box('清醒时为什么容易漏', '肌肉保护性收缩会抵消；合并内侧副韧带损伤时外翻会痛。', 'warn'))}
<div class="stats"><div class="hot"><b>98%</b><span>麻醉下特异度</span></div><div><b>73%</b><span>麻醉下敏感度</span></div><div><b>28%</b><span>清醒时敏感度</span></div></div>
{row(F('49_4', 'Losee：a 屈 45°、胫骨外旋，加外翻 b 保持外翻，伸膝同时内旋胫骨'))}
<p class="note">Jerk 试验方向相反：从屈膝位起，内旋胫骨、向前推腓骨头并外翻，伸膝时出现复位感</p>''')

page(1, '杠杆征和后沉征', '一个看足跟抬不抬，一个看胫骨塌不塌', f'''
{row(F('49_5', '杠杆征：拳头垫在小腿近 1/3 下，另一手向下压大腿远端。a 正常：足跟抬起 b 前交叉韧带缺失：足跟不抬'))}
{box('杠杆征', '仰卧伸膝，拳头当支点放在小腿近端下方，向下压股四头肌腱上方的大腿。前交叉韧带完好时，力经韧带传到胫骨，<b>足跟离床</b>；断裂时胫骨平台前滑，足跟不动。')}
{side(row(F('49_6', '后沉征：虚线箭头示观察胫骨下沉的位置'), cls='v w300'),
      box('后沉征', '屈髋 45°、屈膝 90°，足放松平放。正常时胫骨内侧平台比股骨内髁<b>靠前约 1 cm</b>；台阶消失、胫骨向后“塌”，提示后交叉韧带断裂。从侧面平视两侧膝比较。') +
      box('别被误导', '后交叉韧带缺失时，胫骨静息位已经偏后，做前抽屉会先“回到”中立位，看起来像前抽屉阳性。', 'warn'))}''')

page(1, '后抽屉：查后交叉韧带的主力', '先摸清起点，再看后移', f'''
{row(F('49_8', '后 Lachman：屈膝 30°，向后推胫骨近端'), F('49_9', '后抽屉：屈膝 90°，向后推胫骨近端'))}
<div class="stats"><div class="hot"><b>90%</b><span>后抽屉敏感度</span></div><div class="hot"><b>99%</b><span>后抽屉特异度</span></div><div><b>0.5–1</b><span>cm 正常胫骨台阶</span></div></div>
{two(box('后抽屉', '屈膝 90°，向后推胫骨近端，后移比健侧大为阳性。先摸胫骨平台与股骨内髁的位置关系，以 0.5–1 cm 的前方台阶为起点，前后抽屉一起做、一起比。'),
     box('股四头肌主动试验', '屈膝 90°、中立旋转，检查者压住足，让受检者收缩股四头肌伸膝。髌腱把胫骨结节往前拉，原本后沉的胫骨被<b>拉回</b>为阳性，对后交叉韧带缺失很敏感。'))}
<p class="note">后 Lachman 原理同前 Lachman，只是向后推；对后交叉韧带的效力不如 Lachman 对前交叉韧带</p>''')

page(1, '后外侧角：Dial 和相关试验', '查到交叉韧带问题，别漏了这里', f'''
{row(F('49_7', 'Dial 试验（俯卧）：外旋双足，比较两侧。a 屈 90° b 屈 30°'))}
<table class="tbl"><tr><th style="width:26%">试验</th><th>做法与解读</th></tr>
<tr><td>Dial 30°</td><td>外旋比健侧多 <b>&gt;15°</b>：后外侧角损伤</td></tr>
<tr><td>Dial 30° + 90°</td><td>两个角度都增加：后交叉韧带 + 后外侧角合并损伤</td></tr>
<tr><td>后外侧抽屉</td><td>屈 90°、胫骨外旋位向后推；旋转增加多提示腘肌复合体损伤</td></tr>
<tr><td>后内侧抽屉</td><td>胫骨内旋位向后推；区分单纯后交叉韧带损伤与合并内侧副韧带浅层、后斜韧带损伤</td></tr>
<tr><td>反轴移</td><td>屈约 60°、外旋 + 外翻，伸膝时外侧平台复位；<b>35%</b> 正常膝麻醉下也阳性</td></tr>
<tr><td>外旋反张</td><td>提起拇趾看过伸 + 内翻增宽 + 胫骨前移；提示前交叉韧带 + 后外侧角，敏感度仅 <b>7.5%</b></td></tr></table>
{box('为什么要一起查', '后外侧角损伤常与交叉韧带损伤同时出现，漏诊会影响后续结果。Dial 可仰卧也可俯卧，两侧同时做，大腿由助手内收固定。', 'warn')}''')

page(1, '内外翻应力：0° 和 30° 对比看', '开口程度加终点质量', f'''
{row(F('49_13', 'a 外翻应力：手在膝外侧，向外推踝 b 内翻应力：手换到膝内侧，向内推踝'), F('49_14', '“4”字试验：轻加内翻并触摸外侧副韧带'))}
<table class="tbl"><tr><th style="width:28%">结果</th><th>提示</th></tr>
<tr><td>外翻 30° 阳性、0° 阴性</td><td>局限于内侧（内侧副韧带 ± 后方关节囊）</td></tr>
<tr><td>外翻 0° 也阳性</td><td>还累及一条或两条交叉韧带</td></tr>
<tr><td>内翻 30° 阳性</td><td>外侧副韧带</td></tr>
<tr><td>内翻 0° 也阳性</td><td>外侧副韧带 + 腘肌 + 交叉韧带合并损伤</td></tr></table>
{two(box('分级', 'Ⅰ 度：几乎不开口，但沿韧带痛；Ⅱ 度：有开口，但终点清楚；Ⅲ 度：无明确终点。也可直接记开口毫米数。'),
     box('“4”字试验', '外侧副韧带完好时，可摸到从腓骨头到股骨外上髁一条紧绷的“绳”。急性期很痛，难以完成。'))}''')

# ================= 上胫腓 =================
page(1, '上胫腓关节：容易被忽略', '外侧膝痛也要摸腓骨头', f'''
{side(row(F('49_15', 'Radulescu 试验：俯卧屈膝 90°，固定大腿，内旋小腿，试图使腓骨头向前半脱位'), cls='v w420'),
      box('谁容易伤', '屈膝时剧烈扭转的项目：摔跤、柔道、跳伞、滑雪、橄榄球、足球、篮球等。合并严重创伤时常被漏掉。') +
      box('为什么屈膝时容易伤', '外侧副韧带在 0–30° 紧张。屈膝时它和股二头肌腱放松，腓骨头前移、关节囊松弛，稳定性下降。'))}
<div class="stats"><div><b>10–12%</b><span>人与膝关节腔相通</span></div><div class="hot"><b>屈膝</b><span>多在此时受伤</span></div><div><b>腓总神经</b><span>务必检查</span></div></div>
{two(box('表现与检查', '外侧疼痛、肿胀或包块；按压腓骨头、踝背伸外翻、屈膝位伸直时加重。拇指、示指捏住腓骨头前后推，看是否松动、是否诱发症状。'),
     box('要一起排查', '易与后外侧旋转不稳、半月板松动或撕裂、股二头肌腱病混淆。伸直位仍不稳时，外侧副韧带和后外侧结构损伤可能性大。'))}''')

# ================= 三、半月板 =================
page(2, '半月板：先问清病史', '多数撕裂靠病史就能怀疑', f'''
<div class="stats"><div class="hot"><b>50%</b><span>前交叉韧带断裂合并半月板伤</span></div><div><b>50%</b><span>40 岁以上 MRI 可见退变但无症状</span></div><div><b>0–135°</b><span>正常屈伸，胫骨旋转 0–15°</span></div></div>
<table class="tbl"><tr><th style="width:20%"></th><th>外伤性</th><th>退变性</th></tr>
<tr><td>年龄</td><td>多见于 40 岁以下</td><td>多见于 40 岁以上，起病隐匿</td></tr>
<tr><td>机制</td><td>过屈、扭转、足固定时膝旋转；常听到“啪”一声</td><td>轻微或反复外力即可</td></tr>
<tr><td>症状</td><td>弹响、打软腿；桶柄样撕裂可出现交锁</td><td>相似，常伴髌骨或软骨问题；蹲、跪时加重</td></tr></table>
{two(box('哪些不像半月板', '久坐后膝内侧弥漫痛、伸展后缓解，或早晨起步头几步困难，多不是有症状的半月板损伤，常见于退变膝。'),
     box('其他要查', '步态、肌萎缩、力线；远端脉搏和静脉功能；<b>闭孔神经</b>也可引起膝痛。MRI 用来确认和评估类型，不能代替查体。'))}''')

page(2, '关节线压痛', '摸准位置，先排除周围结构', f'''
{side(row(F('50_5', '沿内、外侧关节线一直摸到膝后方'), cls='v w420'),
      box('数据', '关节线压痛敏感度 <b>67%</b>，特异度 <b>77%</b>。') +
      box('关节线上下 5 mm 痛', '可能是半月板旁囊肿（有时能摸到膨出）或半月板附着处刺激。慢性根部撕裂伴半月板外突时，原本凹陷的关节线会变凸。'))}
{box('跨过关节线的结构', '<b>内侧</b>：内侧副韧带、腘绳肌腱、缝匠肌筋膜；<b>外侧</b>：髂胫束、腘肌腱。逐一沿它们摸，才能判断关节线压痛是“半月板”还是周围软组织。疼痛弥漫时，更要想到软组织。', 'warn')}
<p class="note">急性合并伤（如前交叉韧带断裂）时，半月板试验常因软组织创伤和疼痛而阳性；根部撕裂和 ramp 损伤更多表现为不稳，而不是 McMurray、Apley 痛</p>''')

page(2, 'Apley 研磨和 McMurray', '内旋痛想外侧，外旋痛想内侧', f'''
{row(F('50_1', 'Apley：外旋'), F('50_2', 'Apley：内旋'))}
{row(F('50_3', 'McMurray：外旋'), F('50_4', 'McMurray：内旋'))}
{two(box('Apley 研磨', '俯卧屈膝 90°，固定髋，旋转胫骨，同时加<b>压缩</b>或<b>牵拉</b>。牵拉时痛多为关节囊韧带问题；压缩加旋转痛提示半月板。敏感度 61%，特异度 70%。'),
     box('McMurray', '仰卧，髋膝充分屈曲，一手握足、一手扶膝，在外旋或内旋位伸膝到 90°，关节线痛为阳性。敏感度 71%，特异度 71%。'))}''')

page(2, 'Bragard 和 Thessaly', '一个躺着伸膝，一个站着转身', f'''
{row(F('50_6', 'Bragard：内旋伸膝'), F('50_7', 'Bragard：外旋伸膝'))}
{side(row(F('50_8', 'Thessaly：单腿站立屈膝 5°，内外旋 3 次，再在屈 20° 重复'), cls='v w300'),
      box('Thessaly', '患侧单腿站，检查者可扶住双手。先屈 5°，再屈 <b>20°</b>，各内外旋转身 3 次。关节线痛或卡顿感为阳性。先测健侧，让受检者学会保持屈膝角度。') +
      box('Bragard', '一手握足、一手扶膝，在内旋或外旋位完全伸膝。内旋痛提示外侧半月板，外旋痛提示内侧。'))}
<div class="stats"><div class="hot"><b>75%</b><span>Thessaly 20° 敏感度</span></div><div class="hot"><b>87%</b><span>Thessaly 20° 特异度</span></div><div><b>中等</b><span>不同检查者间信度</span></div></div>''')

page(2, '负重蹲和其他半月板试验', '名目很多，选常用的组合', f'''
{box('Ege 试验', '站立，两足相距 30–40 cm，<b>足尽量外旋</b>下蹲查内侧半月板，<b>足尽量内旋</b>下蹲查外侧（内旋位本来就蹲不深）。痛或弹响即可停止；起身时出现也算阳性。前角撕裂多在浅蹲时出现症状，后角在深蹲时。')}
<div class="stats"><div><b>67/64%</b><span>Ege 内/外侧敏感度</span></div><div class="hot"><b>81/90%</b><span>Ege 内/外侧特异度</span></div><div><b>66%</b><span>退变性撕裂被漏掉</span></div></div>
<table class="tbl"><tr><th style="width:22%">试验</th><th>做法与解读</th></tr>
<tr><td>Payr 征</td><td>盘腿坐，间断按压患侧膝（屈曲外旋位），内侧关节线痛提示后角损伤</td></tr>
<tr><td>Steinman Ⅰ</td><td>坐位屈 90°、小腿下垂，旋转胫骨：外旋时内侧痛想内侧，内旋时外侧痛想外侧</td></tr>
<tr><td>Steinman Ⅱ</td><td>压痛点随屈膝<b>后移</b>、伸膝前移为阳性；非半月板损伤压痛点不移动</td></tr>
<tr><td>Böhler</td><td>伸直位加内翻压内侧、外翻压外侧，对应关节线痛为阳性</td></tr></table>
<p class="note">没有哪一个试验能单独确诊半月板损伤，要把病史、系统查体和影像结合起来</p>''')

page(2, '本期数据一张表', '敏感度看漏诊，特异度看误判', f'''
<table class="tbl"><tr><th style="width:34%">试验</th><th style="width:22%">目标</th><th>敏感度 / 特异度</th></tr>
<tr><td>Lachman</td><td>前交叉韧带</td><td>81% / 81%</td></tr>
<tr><td>前抽屉</td><td>前交叉韧带</td><td>38% / 81%</td></tr>
<tr><td>轴移（麻醉下）</td><td>前交叉韧带</td><td>73% / 98%</td></tr>
<tr><td>轴移（清醒）</td><td>前交叉韧带</td><td>28% / 81%</td></tr>
<tr><td>后抽屉</td><td>后交叉韧带</td><td>90% / 99%</td></tr>
<tr><td>外旋反张</td><td>前交叉 + 后外侧角</td><td>7.5% / —</td></tr>
<tr><td>Apley 研磨</td><td>半月板</td><td>61% / 70%</td></tr>
<tr><td>McMurray</td><td>半月板</td><td>71% / 71%</td></tr>
<tr><td>关节线压痛</td><td>半月板</td><td>67% / 77%</td></tr>
<tr><td>Thessaly 20°</td><td>半月板</td><td>75% / 87%</td></tr>
<tr><td>Ege（内 / 外侧）</td><td>半月板</td><td>67%, 64% / 81%, 90%</td></tr></table>
{two(box('韧带', '韧带试验靠手感和经验，<b>一定和健侧比</b>。急性期肿痛、肌肉紧张会让结果偏阴性，必要时复查。'),
     box('半月板', '单个试验准确度一般，组合起来更有价值；急性合并伤时疼痛会让多数试验“假阳性”。'))}''')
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
