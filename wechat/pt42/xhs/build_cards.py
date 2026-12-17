#!/usr/bin/env python3
"""肌骨查体⑭ 膝的解剖、活动度与功能测试 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 44–47 章。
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


SECS = ['解剖与生物力学','活动度测量','功能测试']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑭</em></span><span class="issue">膝的解剖、活动度与功能测试</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 44–47 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>14<small>期</small></div></div>
  <div class="cv-topic">膝　·　解剖、活动度与功能测试</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('47_9')}"><img src="{b64('47_15')}"><img src="{b64('47_19')}"></div>
  <div class="cv-row3"><img src="{b64('44_1')}"><img src="{b64('46_2')}"><img src="{b64('44_2')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>韧带解剖</div><div><b>02</b>半月板怎么动</div><div><b>03</b>髌股关节</div>
    <div><b>04</b>活动度怎么量</div><div><b>05</b>坐站与上下楼</div><div><b>06</b>单腿跳与 Y 平衡</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、解剖与生物力学 =================
page(0, '前交叉韧带：中央轴的一半', '防胫骨前移，也管内旋', f'''
{side(row(F('44_1', '前交叉韧带走行：探针示股骨和胫骨止点（MFC 股骨内髁，LFC 股骨外髁，Trochlea 滑车）'), cls='v w420'),
      box('膝的结构', '胫股关节（内、外侧间室）负责传递负重，髌股关节负责伸膝。胫骨内侧平台大、外侧平台小，两者都有约 <b>10° 后倾</b>。骨性结构本身不稳，靠半月板、韧带和肌肉补足。') +
      box('走行', '起于髁间窝外侧壁后部，向前下止于胫骨髁间隆起前方。分前内束、后外束，<b>26%</b> 只有单束。'))}
<div class="stats"><div><b>33 mm</b><span>平均长度</span></div><div><b>11 mm</b><span>平均宽度</span></div><div class="hot"><b>20–30°</b><span>屈膝时对抗前移作用突出</span></div></div>
{two(box('两束分工', '<b>前内束</b>伸直时紧，<b>后外束</b>屈曲和内旋时紧。次要作用：侧副韧带缺失时对抗内外翻，对抗胫骨内旋；伸直时抵在髁间窝顶，防过伸；还有重要的本体感觉作用。'),
     box('为什么难自愈', '血供来自膝下内外侧动脉经脂肪垫的吻合和膝中动脉。实质部断裂会破坏血供，自身愈合能力有限。'))}''')

page(0, '后交叉韧带和侧副韧带', '膝里强度高的韧带是后交叉韧带', f'''
<table class="tbl"><tr><th style="width:20%">结构</th><th style="width:40%">走行</th><th>作用</th></tr>
<tr><td>后交叉韧带</td><td>髁间窝内侧壁 → 胫骨后方髁间区；前外束、后内束，另有板股韧带（Wrisberg、Humphry）</td><td>对抗胫骨后移（前外束在屈 30–90° 时为主）；使屈膝时股骨能够后滚；控制屈膝时胫骨外旋</td></tr>
<tr><td>内侧副韧带</td><td>股骨内上髁 → 鹅足深面胫骨；浅层、深层</td><td>主要对抗<b>外翻</b>，其次控制外旋；伸直紧、屈曲松</td></tr>
<tr><td>外侧副韧带</td><td>关节囊外，股骨外上髁 → 腓骨头，与股二头肌腱汇合</td><td>对抗<b>内翻</b>，也对抗内旋</td></tr>
<tr><td>后方关节囊</td><td>腘斜韧带（与半膜肌相连）、弓状韧带、内外侧髁囊</td><td>被动限制伸直</td></tr></table>
<div class="stats"><div><b>36 mm</b><span>后交叉韧带平均长度</span></div><div><b>9.9 mm</b><span>中段直径</span></div><div class="hot"><b>血供</b><span>实质部断裂不会完全丢失</span></div></div>
{two(box('旋转稳定才是关键', '走路和运动时，膝在“外翻—外旋—屈曲”和“内翻—内旋—屈曲”两个极端之间摆动。交叉韧带维持股胫贴合、防前后移；旋转稳定更多靠周围的韧带和肌肉。'),
     box('锁扣机制', '伸膝末段胫骨外旋，把膝“锁”在伸直位；屈膝开始时胫骨先“解锁”。外侧胫骨髁在屈膝前 20° 滚动更多。'))}''')

page(0, '半月板：C 形和 O 形', '屈膝时向后走，外侧走得更多', f'''
{side(row(F('44_2', '内、外侧半月板及前后角附着（Posterior horn 后角，Anterior horns 前角）'), cls='v w420'),
      box('形态', '<b>内侧</b>半月板呈开口较大的 C 形，周缘与关节囊连续相连，相对固定；<b>外侧</b>接近 O 形，覆盖面积更大，活动度大。腘肌腱在外侧半月板后外方走行并发出纤维附着。') +
      box('血供', '周缘约 1/4 由关节囊韧带层供血；内侧约 3/4 基本是纤维软骨。'))}
<div class="stats"><div class="hot"><b>12 mm</b><span>屈膝时外侧半月板后移</span></div><div><b>6 mm</b><span>内侧半月板后移</span></div><div><b>45°</b><span>髌股接触面积在此达到峰值</span></div></div>
{two(box('谁在拉它们', '伸膝时由半月板髌骨束和膝横韧带向前拉；屈膝时内侧半月板被半膜肌扩张部向后拉，外侧被腘肌扩张部向后拉。'),
     box('旋转时', '胫骨外旋：外侧半月板前移、内侧后移；内旋时相反。骨与软组织运动不协调时，异常应力可致撕裂。半月板失效与骨性结构异常密切相关，久之可发展为骨关节炎。'))}''')

page(0, '髌股关节：内侧靠 MPFL 拉住', '外侧支持带更强', f'''
{two(box('髌骨', '人体大的籽骨。关节面分 7 个小面：内外侧各纵分 3 份，内缘另有“奇面”。外侧面约占 2/3。屈 90° 时接触在内外侧面上部，伸直时在下部。'),
     box('内侧稳定结构', '<b>MPFL</b>（内侧髌股韧带）：从收肌结节附近（Schöttle 点）到股内侧斜肌在髌骨的止点，是对抗髌骨外移的主要结构。MPTL（髌胫韧带）、MPML（髌半月板韧带）为次要，主要在伸直末段和屈曲时发挥作用。'))}
<table class="tbl"><tr><th style="width:22%">肌肉</th><th>作用</th></tr>
<tr><td>股四头肌</td><td>股直肌、股内侧肌、股外侧肌、股中间肌合成肌腱止于髌骨上缘，经髌腱止于胫骨结节，主要伸膝</td></tr>
<tr><td>腘绳肌</td><td>主要屈膝；股二头肌另使胫骨外旋，半腱肌、半膜肌另使胫骨内旋</td></tr>
<tr><td>其他</td><td>缝匠肌、股薄肌参与屈膝和内旋；腘肌在非负重时内旋膝；腓肠肌、跖肌参与屈膝</td></tr></table>
<p class="note">关节镜下超过 60% 的人可见软骨损伤；软骨与软骨下骨共同构成“软骨下单元”</p>''')

page(0, '膝怎么动：比铰链复杂', '6 个自由度，内侧稳、外侧活', f'''
<div class="stats"><div><b>0–140°</b><span>常见屈伸范围</span></div><div class="hot"><b>110°</b><span>左右已够走路、上下楼和起坐</span></div><div><b>≤5°</b><span>过伸并不少见</span></div></div>
<table class="tbl"><tr><th style="width:30%">屈伸的三段弧</th><th>特点</th></tr>
<tr><td>伸直末段（−5° 到 10°）</td><td>被动伸直极限；锁扣机制，胫骨外旋约 9°</td></tr>
<tr><td>主动功能弧（10–120°）</td><td>日常活动都在这里完成；旋转可独立于屈伸</td></tr>
<tr><td>被动屈曲弧（120–160°）</td><td>不靠肌肉主动支持；常跪坐、深蹲的人可达 160°</td></tr></table>
{two(box('内外侧不对称', '内侧平台凹、半月板坡度陡，前后移位约 <b>4 mm</b> 以内；外侧平台平或凸，负重时前后移位可达 <b>13–25 mm</b>。内侧像轴，外侧股骨髁绕它转。步态中内外翻各约 3°。'),
     box('负荷分配', '行走时内侧间室在足跟着地时受力约 <b>2.37 倍体重</b>，外侧约 1.30 倍；粗略可按内 55%、外 45% 估计。下肢力线改变力臂，<b>内翻</b>膝的后果往往比外翻更重。'))}
<p class="note">上胫腓关节分散踝部的扭转力和胫骨的侧弯力矩，屈膝超过 30° 时向前移</p>''')

# ================= 二、活动度 =================
page(1, '目测活动度：可靠，但别混用方法', '同一个人复查，尽量用同一种方法', f'''
{row(F('46_1', 'a 查伸直：一手放膝上，一手托足跟抬起至有阻力 b 查屈曲：固定大腿，另一手在踝前轻压至终点'))}
{two(box('做法', '半卧位，骨盆摆正，两腿伸直。查伸直：一手放在膝上方，另一手托起足跟直到有阻力。查屈曲：先让受检者主动屈膝，检查者一手固定大腿，另一手在踝前轻推到终点。'),
     box('正常值', '伸直 0° 到 −5°（关节松弛的女性可过伸），过伸仰卧不易看出，<b>俯卧位</b>更好量。深屈 130–140°。'))}
<div class="stats"><div class="hot"><b>0.8</b><span>目测同一检查者信度（ICC）</span></div><div><b>−6°</b><span>量角器比 X 线测得少</span></div><div><b>−8°</b><span>量角器比目测少</span></div></div>
<p class="note">ICC &gt;0.70 可接受，&gt;0.90 为优。不同检查者之间目测准确性差，而多数人复查时会遇到不同的检查者</p>''')

page(1, '量角器、倾角仪和手机', '工具越来越多，关键是骨性标志对准', f'''
{row(F('46_2', '短臂量角器：近端臂指向大转子，远端臂指向外踝'), F('46_3', '电子倾角仪'))}
{row(F('46_4', '手机测角应用界面'), F('46_5', '手机测屈膝角度：a 起始 0° b 终末位置'))}
<table class="tbl"><tr><th style="width:24%">工具</th><th>特点</th></tr>
<tr><td>通用量角器</td><td>长臂 50 cm、短臂 30 cm；便宜易得，熟练者信度好；软组织厚时标志难找</td></tr>
<tr><td>电子倾角仪</td><td>贴在骨性标志上，原理同手机重力传感；有研究认为其可测出的差异更小</td></tr>
<tr><td>拍照 / 手机测角</td><td>可存档，日后他人复核；手机应用与量角器相关性 r ≥0.90</td></tr></table>''')

# ================= 三、功能测试 =================
page(2, '功能测试之前：问诊和视诊', '饮食、压力和睡眠，也会影响膝痛', f'''
{side(row(F('47_1', '步态评估'), cls='v w300'),
      box('要问清', '外伤机制（直接撞击、扭转还是用力过度）；功能受限程度（能否走、要不要拐杖）；急性还是隐匿起病；既往用药、锻炼、固定或外科处理；目前运动水平和期望；痛风、血清阴性关节炎等全身炎症病。') +
      box('容易被忽略的', '<b>饮食</b>（促炎饮食可能加速退变）、<b>代谢综合征</b>（高血压、糖尿病、腹围增加、血脂异常与软骨下骨质量有关）、<b>抑郁或高压力</b>（影响疼痛阈值和疗效）、<b>睡眠质量</b>（与膝骨关节炎疼痛相关）。'))}
{two(box('视诊', '进门就看步态和是否用支具；暴露双下肢后再看一次。站立位看膝内外翻、髌骨位置、足过度旋前或旋后；皮肤有无水肿、发红、淤青、瘢痕；肌肉不对称；腘窝有无包块。'),
     box('活动度与触诊', '坐位先查主动活动，受限再查被动，屈曲约 140°，<b>一定和对侧比较</b>。按顺序触诊多能定位病变；局部热、痛、发红提示炎症活跃，可加做化验。'))}''')

page(2, '坐站、步行和上下台阶', '五次坐站、5 米步行、上下 4 级台阶，不需要场地和设备', f'''
{row(F('47_2', '五次坐站：双臂交叉'), F('47_4', '站直'), F('47_5', '上 4 级台阶'), F('47_7', '转身下楼'))}
<table class="tbl"><tr><th style="width:24%">测试</th><th>做法与意义</th></tr>
<tr><td>五次坐站</td><td>坐在椅上双臂交叉，不用手撑尽快完成 5 次站起、坐下，计时。反映活动能力和独立程度；成绩差与老年人跌倒、骨折风险增加有关</td></tr>
<tr><td>5 米步行</td><td>地面标出 5 米，前后留加速和减速区，记录全速通过时间；5 m ÷ 时间 = 步速</td></tr>
<tr><td>上下 4 级台阶</td><td>稳固、光线好的楼梯，上 4 级后转身尽快下来，计时并留作对比</td></tr></table>''')

page(2, '单腿跳远和控制性跨跳', '运动员回归前常用', f'''
{row(F('47_8', '单腿跳远：起始'), F('47_9', '单腿跳远：落地'), F('47_10', '控制性跨跳：起始'), F('47_11', '控制性跨跳：落地'))}
{two(box('单腿跳远', '单脚站稳，对侧髋膝屈约 90°，双手叉腰，尽量向前跳，<b>同一只脚落地</b>。不能借对侧腿和手臂摆动。落地后可双脚着地保持平衡。量起点到终点距离，留作对比。'),
     box('控制性跨跳', '姿势同上，用支撑腿发力向前，<b>用另一只脚落地</b>。接近落地时才伸膝，落地后约 <b>1 秒</b>内保持完全平衡。这一动作在多数运动中都有。'))}
<p class="note">功能测试给出时间、距离、高度等量化指标，弥补常规查体看不到的“动态负荷”信息；前交叉韧带重建后约 24 周可开始积极生活，回归前需要这些客观数据</p>''')

page(2, '单腿落地和 Y 平衡', '看控制，也看两侧差多少', f'''
{row(F('47_13', '单腿落地后稳住'), F('47_14', 'Y 平衡：向前'), F('47_15', '向后外'), F('47_16', '向后内'))}
{two(box('单腿落地试验', '站在约 <b>20 cm</b> 高的台阶上，双脚轻跳起，<b>单脚落地</b>后尽量少动、保持平衡。全程双手叉腰，眼睛盯住墙上一点。'),
     box('Y 平衡试验', '单脚站在三条线交点（前、后外、后内），双手叉腰，用另一只脚尖沿每条线尽量远地点地，全程单腿保持平衡。与对侧比较，差值 <b>≥4 cm</b> 视为神经肌肉控制不足。'))}''')

page(2, '改良 T 形跑和 90° 内旋跳', '加入变向和旋转', f'''
{side(row(F('47_17', '改良 T 形跑的锥桶摆放（A 为起点，AB 9.14 m，BC、BD 各 4.57 m）'), cls='v w420'),
      box('改良 T 形跑', '从 A 全速跑到 B，右手摸锥底；面朝前、<b>不交叉腿</b>侧移到左侧 C，左手摸；再侧移到 D，右手摸；回到 B 右手摸，再面朝前回到 A。看向别处或交叉腿则重做。'))}
{row(F('47_18', '90° 内旋跳：起始'), F('47_19', '腾空转体'), F('47_20', '落地脚朝前'))}
{box('90° 内旋跳远', '测试腿单脚站，<b>足内侧</b>朝向跳的方向；单腿跳尽量远，空中躯干向内转 90°，落地时脚朝前。足方向偏差允许约 10°，超过需重做。')}
<p class="note">选择哪些测试，要看受检者的神经肌肉能力和希望回归的运动动作</p>''')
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
