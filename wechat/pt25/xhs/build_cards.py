#!/usr/bin/env python3
"""常见肌肉问题的手法处理 ⑨ 体态评估·正面 —— 图文卡片（1080×1440）。
内容整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（Soft Tissue Therapy for the Lower Limb, Human Kinetics 2025）第 1 章。
照片为原书图按图框裁切、未改动（本章图中无英文标注）。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64
from PIL import Image

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []


def src(n): return os.path.join(WORK, f'fig1_{n}.png')


def b64(n): return 'data:image/png;base64,' + base64.b64encode(open(src(n), 'rb').read()).decode()


def asp(n):
    w, h = Image.open(src(n)).size; return w / h


def F(n, cap, no=None):
    return (n, cap, no or n.replace('zh', ''))


def row(*figs, cls=''):
    sa = sum(asp(f[0]) for f in figs); gaps = 22 * (len(figs) - 1)
    inner = ''.join(f'<figure style="flex:{asp(f[0]):.4f} 1 0"><img src="{b64(f[0])}"><figcaption><b>图 1.{f[2]}</b><i>｜</i>{f[1]}</figcaption></figure>' for f in figs)
    return f'<div class="frow {cls}" style="--sa:{sa:.4f};--gp:{gaps}px">{inner}</div>'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><span>{i+1}</span><div>{t}</div></li>' for i, t in enumerate(items)) + '</ol>'


def box(label, html, kind=''):
    return f'<div class="box {kind}"><b class="lab">{label}</b>{html}</div>'


def side(fig_html, text_html, rev=False):
    return f'<div class="side{" rev" if rev else ""}">{fig_html}<div class="txt">{text_html}</div></div>'


def two(a, b): return f'<div class="two"><div class="col">{a}</div><div class="col">{b}</div></div>'


SECS = ['评估怎么开始', '站姿与骨盆', '肌肉与膝形', '髌骨与下肢旋转', 'Q 角、踝与足']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">常见肌肉问题的手法处理<em>⑨</em></span><span class="issue">体态评估·正面</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 约翰逊《下肢软组织疗法》第 1 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">下肢软组织疗法 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">常见肌肉问题的<br>手法处理</div><div class="cv-no"><small>第</small>9<small>期</small></div></div>
  <div class="cv-topic">下肢体态评估　·　正面观</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('1')}"><img src="{b64('7')}"></div>
  <div class="cv-row3"><img src="{b64('11')}"><img src="{b64('13')}"><img src="{b64('15')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>评估怎么开始</div><div><b>02</b>站姿与骨盆</div><div><b>03</b>肌肉与膝形</div>
    <div><b>04</b>髌骨与下肢旋转</div><div><b>05</b>Q 角</div><div><b>06</b>踝与足</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 约翰逊《下肢软组织疗法》2025 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、开始 =================
page(0, '体态评估：看到的只是线索', '正面、背面、侧面先看哪面都行，关键是有条理、不遗漏', f'''
{two(box('别急着下结论', '把看到的<b>记下来</b>，再结合对方的病史和其他检查一起判断。体态评估告诉不了你关节活动度、肌力，也看不出问题对生活影响多大。'),
     box('但线索很有价值', '它能提示你<b>该往哪里问、该测什么</b>。书末附有下肢体态评估表，可以照着逐项记录。'))}
<h3>观察顺序</h3>
<div class="flow"><span>整体站姿</span><i>→</i><span>肌肉萎缩 / 肥大</span><i>→</i><span>骨盆</span><i>→</i><span>膝</span><i>→</i><span>踝</span><i>→</i><span>足</span></div>
<div class="three">
{box('看形态', '各部位的<b>位置和形状</b>。')}
{box('看痕迹', '瘀青（受伤）、<b>疤痕</b>（开刀）、肿胀、皮肤变色、静脉曲张。')}
{box('看辅具', '有没有拄拐、戴护膝、用<b>鞋垫</b>，都要记下。')}
</div>
{box('为什么每种体态都配一张肌肉表', '原书为每种体态列出可能<b>变短</b>和<b>被拉长</b>的肌肉：手法的目标之一，就是把变短的拉长、把拉长的收回来。')}''')

# ================= 二、站姿与骨盆 =================
page(1, '站姿：先看整体', '双脚并拢还是分开？重心是否偏向一侧？', f'''
{row(F('1', 'a 宽站姿　b 窄站姿　c 借助手杖', '1'))}
<ol class="steps grid">
<li><span>1</span><div>站得<b>舒服</b>吗？两腿受力是否均匀</div></li>
<li><span>2</span><div>偏向一侧腿？是<b>新伤</b>、术后，还是旧伤留下的姿势</div></li>
<li><span>3</span><div>需要手杖、拐杖、护膝或护踝吗</div></li>
<li><span>4</span><div>两条腿形状一样吗？有没有 <b>O 型腿、X 型腿</b></div></li>
</ol>
{box('宽站姿的人', '用宽底面给自己<b>增加稳定</b>，会不会是<mark>内收肌相对外展肌偏弱</mark>？小测试：请对方<b>双脚并拢</b>站，内收肌弱的人往往觉得不稳。')}''')

page(1, '骨盆侧倾：一侧比另一侧高', '俗称“提髋”；现实中多是细微的偏移', f'''
{row(F('2', '夸张画法：骨盆右侧抬高', '2'), F('3', '骨盆右侧抬高的来访者', '3'))}
{two(box('怎么看出来', '图 1.3 不太明显，但他的<b>左膝和左手</b>都比右侧低。'),
     box('左右别看反', '面对面看时，<mark>照片右边是对方的左侧</mark>，初学时很容易弄混。'))}
{box('自己体会', '对着镜子站，假装一条腿打着石膏不能屈膝，双手叉腰，慢慢抬起<b>右脚跟</b>、脚尖着地：能感到右侧骨盆升高，腰部也向右侧屈来适应。')}''')

page(1, '骨盆侧倾会牵动哪些肌肉', '以骨盆右侧抬高为例', f'''
<div class="stats"><div class="hot"><b>腰</b><span>向抬高一侧侧屈，那侧皮肤褶皱更多更深</span></div><div><b>髋</b><span>抬高侧内收，对侧外展</span></div><div><b>腿后侧</b><span>两侧腘绳肌不平衡</span></div></div>
<table class="tbl"><tr><th style="width:24%"></th><th>骨盆右侧抬高</th><th>骨盆左侧抬高</th></tr>
<tr><td>腰椎</td><td>向右侧屈，右侧凹</td><td>向左侧屈，左侧凹</td></tr>
<tr><td>腰部肌肉</td><td>右腰方肌、右竖脊肌<b>变短</b></td><td>左腰方肌、左竖脊肌变短</td></tr>
<tr><td>髋关节</td><td>右髋内收，左髋外展</td><td>左髋内收，右髋外展</td></tr>
<tr><td>髋部肌肉</td><td>右内收肌、左外展肌变短；两侧腘绳肌不平衡</td><td>左内收肌、右外展肌变短；两侧腘绳肌不平衡</td></tr></table>
{box('举例', '骨盆右侧抬高的人，常见<b>右侧腰方肌</b>、右侧腰部竖脊肌变短，同时<mark>右侧内收肌、左侧外展肌</mark>变短。背面观（下期）还会从骨盆边缘、髂后上棘再确认一次。')}
{box('别急着下结论', '腿长不等、足弓塌陷、一侧膝屈曲，都能让骨盆看起来一侧高。<b>先找原因</b>，再看肌肉。', 'warn')}''')

page(1, '骨盆旋转：看两侧髂前上棘', '像珠子绕着绳子转；现实中的旋转比图上细微得多', f'''
{row(F('4', 'a 顺时针旋转　b 不旋转　c 逆时针旋转', '4'))}
{two(box('怎么判断', '<b>顺时针</b>旋转：对方左侧髂前上棘离你更近、右侧更远；<b>逆时针</b>正相反。'),
     box('想象两块玻璃', '对方站在前后两块玻璃之间：哪一侧的髂前上棘<b>更靠近后面那块</b>？'))}
{box('拧麻花一样影响全身', '骨盆顺时针旋转时，<b>右腹内斜肌、左腹外斜肌</b>可能变短；逆时针则相反。膝不再朝前，<mark>足底压力也会变</mark>。')}''')

page(1, '骨盆一转，脚底压力就变', '自己左右转一下骨盆，就能感到脚底接触点在变', f'''
{row(F('5', 'a 中立　b 整个骨盆向右转　c 向左转', '5'))}
<table class="tbl"><tr><th style="width:22%">骨盆</th><th>左脚</th><th>右脚</th></tr>
<tr><td>向左转</td><td><b>旋后</b>增加；前足内翻，外侧压力大、内侧小</td><td>旋前增加；内外侧压力差不多</td></tr>
<tr><td>向右转</td><td>旋前增加；内外侧压力差不多</td><td><b>旋后</b>增加；前足内翻，外侧压力大、内侧小</td></tr></table>
{box('图 1.5 怎么看', 'a 两侧髂前上棘对齐、膝朝前、足内外侧压力相等；b、c 整个骨盆转向一侧，<b>膝不再朝前</b>，转向那一侧的脚<mark>外侧压力增大</mark>。')}''')

# ================= 三、肌肉与膝 =================
page(2, '肌肉围度：两侧一样粗吗', '比较大腿的粗细和张力', f'''
{row(F('6', 'a 比较大腿围度　b 右侧股内侧肌一带更饱满', '6'))}
{two(box('粗了说明什么', '<b>肥大</b>：那一侧用得多、承重多。<b>萎缩</b>（健康人）：那一侧用得少；常见于<mark>制动或长期卧床</mark>后，力量也随之下降。'),
     box('只有一侧萎缩', '会造成两侧不平衡，给<b>对侧腿</b>的肌肉和关节增加额外负担。'))}
{box('当心影子', '光线投下的影子会让两侧看起来不一样。拿不准时，<b>换个光源</b>或让对方稍微挪一下位置，确认是真萎缩、真肥大，还是影子。', 'warn')}''')

page(2, 'O 型腿：膝内翻', '双脚并拢、内踝尽量靠近，看两膝之间的距离', f'''
{row(F('7', 'a 评估膝内翻　b 膝外侧张开、内侧受压', '7'))}
<div class="three">
{box('膝外侧', '<b>张应力</b>增大，外侧副韧带被拉紧，可能变弱，稳定性下降。')}
{box('膝内侧', '<b>压应力</b>增大，内侧半月板受压，骨关节炎改变更可能出现在这一侧。')}
{box('踝', '踝内侧受张力、外侧受压力，和膝正好相反。')}
</div>
{two(box('力线偏到内侧', '正常站立时力量从膝<b>中央</b>传下去；膝内翻把力量移向内侧，影响平衡和步态。有研究发现力线异常与<mark>膝骨关节炎</mark>发生率较高有关。'),
     box('老年人更要留意', '膝内翻在老年人中更常见，会增加左右方向的<b>身体摆动</b>，跌倒风险更高（2012）。'))}
''')

page(2, 'X 型腿：膝外翻', '双膝内侧髁靠拢，看两侧内踝离中线多远', f'''
{row(F('8', 'a 评估膝外翻　b 膝内侧张开、外侧受压', '8'))}
<div class="three">
{box('膝内侧', '<b>张应力</b>增大，内侧副韧带可能变弱，更容易受伤。')}
{box('膝外侧', '<b>压应力</b>增大，外侧半月板受压。')}
{box('踝', '内侧受张力、外侧受压力。')}
</div>
{two(box('常和这些一起出现', '腿长不等（<b>长腿一侧</b>膝外翻角更大）；对侧腰椎旋转、髋过度内收内旋、胫骨外旋、扁平足等。'),
     box('有关角度', '正常股骨和胫骨在膝内侧形成约 <b>195°</b> 的角；膝内翻小于 180°，膝外翻大于 195°。'))}
''')

page(2, 'O 型腿、X 型腿：肌肉怎么变', '对日常影响可能不大，但可能影响运动表现', f'''
<h3>O 型腿（膝内翻）</h3>
<table class="tbl"><tr><th style="width:18%">部位</th><th>变短的肌肉</th><th>被拉长的肌肉</th></tr>
<tr><td>大腿</td><td>股四头肌、髋内旋肌、股薄肌、半腱肌和半膜肌（相对股二头肌）</td><td>髋外旋肌、股二头肌（相对半腱肌、半膜肌）</td></tr>
<tr><td>小腿</td><td>腓骨肌</td><td>腘肌、胫骨后肌、长屈趾肌</td></tr></table>
<h3>X 型腿（膝外翻）</h3>
<table class="tbl"><tr><th style="width:18%">部位</th><th>变短的肌肉</th><th>被拉长的肌肉</th></tr>
<tr><td>大腿</td><td>股二头肌（相对半膜肌、半腱肌）、阔筋膜张肌、髋内收肌</td><td>股薄肌、半膜肌和半腱肌（相对股二头肌）、缝匠肌</td></tr>
<tr><td>小腿</td><td>腓骨肌</td><td>—</td></tr></table>
{two(box('O 型腿还会', '改变股四头肌对髌骨的<b>拉力方向</b>，可能影响髌骨滑动、膝的稳定；姿势性 O 型腿来自股骨内旋加足旋前。'),
     box('X 型腿还会', '股薄肌、半腱肌、缝匠肌被拉紧；阔筋膜张肌、髂胫束和小腿外侧组织受压；<b>本体感觉</b>可能改变，影响平衡。'))}''')

# ================= 四、髌骨与旋转 =================
page(3, '髌骨位置：对准胫骨粗隆了吗', '静态位置看不出它怎么动，但能提示有没有轨迹偏移', f'''
{side(row(F('9', '右膝：a 髌骨偏外　b 髌骨偏内', '9'), cls='v w420'),
     box('看什么', '髌骨在膝中央，还是偏外、偏内？是自然贴着，还是像被<b>压扁</b>在关节上（常见于膝过伸）？'),
     box('“车灯”想象法', '把每个膝想成汽车大灯，光束落在对方前方地面哪里？髌骨受压的一侧，光束会<mark>落得更近</mark>。'))}
<table class="tbl"><tr><th>哪里软组织紧</th><th>可能的结果</th></tr>
<tr><td>膝外侧支持带、髂胫束</td><td>髌骨<b>向外</b>偏移</td></tr>
<tr><td>股内侧肌</td><td>髌骨<b>向内</b>偏移</td></tr></table>
{box('可能的后果', '髌骨轨迹异常可能带来疼痛、半脱位；髌骨倾斜、下极顶进髌下脂肪垫，也能解释一部分<b>膝前痛</b>，用力或长时间伸膝时更明显。')}''')

page(3, '下肢旋转与胫骨扭转', '先看膝朝向，再看胫骨粗隆和脚尖', f'''
{row(F('10', '圆圈代表髌骨：a 外旋　b 内旋', '10'))}
{side(row(F('11', '右腿胫骨外旋，乍看是中立', '11'), cls='v w420'),
      box('乍看是中立', '两侧胫骨粗隆都朝前，但<b>右膝没朝前</b>，说明股骨内旋；股骨内旋本该内八，她的脚却朝前，所以胫骨一定<mark>向外扭转</mark>了。'))}
<table class="tbl"><tr><th></th><th>胫骨外旋</th><th>胫骨内旋</th></tr>
<tr><td>脚尖</td><td>外八</td><td>内八，走路容易绊</td></tr>
<tr><td>足部变化</td><td>距下关节旋后、足跟内翻、内侧纵弓更高</td><td>距下关节旋前、足跟外翻、内侧纵弓降低</td></tr></table>''')

page(3, '胫骨扭转：影响整条腿', '小幅度的旋转，可能改变膝的受力', f'''
{row(F('12', '一种测真性胫骨扭转的方法（左腿）', '12'))}
{two(box('测量', '用磁共振或 CT 扫胫骨<b>上端和下端</b>的横截面，各画一条平分线，两线夹角就是扭转角。一般人可参考 <b>20–30°</b>。'),
     box('为什么差别大', '测量方法不同；同一个人<b>左右腿</b>也不一样；不同地区的人也不同，可能与<mark>坐姿</mark>有关：跪坐偏内旋，盘腿坐偏外旋。'))}
{box('后果', '走路时胫骨转动约是骨盆的 <b>3 倍</b>，扭转过度会打乱配合、更费力；半月板位置和髌骨拉力方向改变，与早发关节炎、髌股关节炎有关联。')}''')

# ================= 五、Q 角、踝与足 =================
page(4, 'Q 角怎么量', '股四头肌（股直肌）和髌腱之间的夹角', f'''
{side(row(F('13', 'Q 角', '13'), cls='v w300'),
      '<ol class="steps">' +
      '<li><span>1</span><div>找到<b>髌骨中点</b></div></li>' +
      '<li><span>2</span><div>从这一点沿股骨向上画线，到<b>髂前上棘</b></div></li>' +
      '<li><span>3</span><div>找到<b>胫骨粗隆</b></div></li>' +
      '<li><span>4</span><div>从髌骨中点画线到胫骨粗隆，<b>向上延长</b>，和头一条线形成夹角</div></li></ol>' +
      box('多少算正常', '通常约 <b>15–20°</b>，但个体差异大。<mark>站着量</mark>比躺着准：站立时髌骨承受平时的负重。'))}
{two(box('Q 角偏大', '女性骨盆较宽，Q 角比男性大。偏大时，反复用膝可能让髌骨受力更多、轨迹不顺，长期可能磨损软骨。'),
     box('别过度解读', '<b>Q 角异常不等于一定会出膝问题</b>。'))}''')

page(4, '踝与足的朝向', '内踝和内踝、外踝和外踝，应该一样高', f'''
{row(F('14', '74 岁，小时候左踝严重骨折', '14'))}
{two(box('看踝', '有没有肿胀、变色？是向内塌（内侧着地多），还是向外翻（外侧着地多、内侧离地空隙大）？图 1.14：左踝向内塌、足弓消失，<mark>童年的伤会留一辈子</mark>。'),
     box('足弓高不等于内翻', '踝内翻姿势<b>并不常见</b>。看到内侧足弓下有空隙，可能只是足弓高。'))}
{box('自己体会', '站着把重心移到脚内侧，再移到外侧，看内踝、外踝的高度怎么变；两侧不等高时，先想想是骨的形状，还是软组织在拉。')}''')

page(4, '足的朝向：外八还是内八', '先走几步再站好，看平常的站法', f'''
{side(row(F('15', '常见的足部朝向', '15'), cls='v w420'),
      box('正常朝向', '站立时双脚通常<b>外八约 6–8°</b>，两侧角度相同、离中线距离相等。') +
      box('先走几步再看', '朝向不对称时，请对方前后走几步再站好；还是一样，那就是他平常的站法。'))}
<table class="tbl"><tr><th></th><th>外八</th><th>内八</th></tr>
<tr><td>髋</td><td>外旋</td><td>内旋</td></tr>
<tr><td>胫骨</td><td>外旋</td><td>内旋</td></tr>
<tr><td>可能变短</td><td>股骨外旋肌（臀大肌、臀中肌后部）、髂胫束</td><td>股骨内旋肌</td></tr></table>
{two(box('从脚往上看', '脚尖朝向是<b>整条腿</b>旋转的结果：外八常伴随髋、胫骨外旋；内八则相反，走路时更容易<mark>绊脚</mark>。'),
     box('两侧不一样', '一侧外八、一侧朝前，回头再看骨盆有没有<b>旋转</b>、胫骨有没有扭转，把线索串起来。'))}''')

page(4, '其他观察', '关节肿胀、皮肤变色、疤痕、脚趾', f'''
{row(F('16', 'a 右侧胫骨前肌腱更紧　b 踝和足肿胀、脚趾受挤', '16'))}
{two(box('图 a', '右侧<b>胫骨前肌腱</b>明显更紧：可能拍照时正在调整身体摆动，也可能两侧确实差别很大。'),
     box('图 b', '踝和足<b>肿胀</b>，右脚第二趾被挤压，可能带来疼痛或影响走路。'))}
<h3>本期正面观清单</h3>
<table class="tbl"><tr><th style="width:30%">项目</th><th>看什么</th></tr>
<tr><td>站姿</td><td>宽窄、重心、辅具</td></tr>
<tr><td>骨盆</td><td>侧倾（谁高）、旋转（髂前上棘谁近）</td></tr>
<tr><td>肌肉</td><td>两侧围度、张力</td></tr>
<tr><td>膝</td><td>O 型腿、X 型腿、髌骨位置、旋转</td></tr>
<tr><td>胫骨与 Q 角</td><td>胫骨粗隆朝向、Q 角</td></tr>
<tr><td>踝与足</td><td>内外踝高度、塌陷、脚尖朝向、脚趾</td></tr></table>''')

page(None, '本期回顾', '原书章末问题（正面观部分）', f'''
<ol class="steps">
<li><span>1</span><div>正面观判断骨盆旋转，用哪个骨性标志？<br><b>两侧髂前上棘。</b></div></li>
<li><span>2</span><div>为什么站着量 Q 角比躺着准？<br><b>站立时髌骨承受平时的负重。</b></div></li>
<li><span>3</span><div>骨盆右侧抬高，哪侧髋内收、哪侧外展？<br><b>右髋内收，左髋外展。</b></div></li>
</ol>
{two(box('记住', '体态评估是<mark>线索</mark>，不是诊断。可疑之处还要靠肌肉长度测试、关节活动度和功能评估来确认。'),
     box('下期预告', '背面观：骨盆边缘、髂后上棘、臀横纹、髋内旋、小腿中线、跟腱和足跟。'))}
{box('来源与说明', '整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（人体运动出版社，2025）第 1 章。插图中的英文标注已原位改为中文，其余未改动；照片多由 Emma Kelly Photography 拍摄。原书受版权保护，本卡片为读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体手法请在专业人员指导下进行。')}''')
EXTRA = '''
.side>.frow.v.w300{width:300px}
.side>.frow.v.w420{width:420px}
.side .txt>.frow{margin:0}
.cv-mid2{padding:28px 68px 0;display:flex;flex-direction:column;gap:16px}
.cv-main2{height:330px;background:#fff;border:1px solid var(--line);display:flex;align-items:center;justify-content:center;gap:8px;padding:10px}
.cv-main2 img{height:100%;min-width:0;object-fit:contain}
.cv-row3{display:flex;gap:16px;height:250px}
.cv-row3 img{flex:1;min-width:0;height:100%;object-fit:cover;border:1px solid var(--line)}
'''
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cards.css')).read().replace('{FONTS}', FONTS) + EXTRA
total = len(CARDS)
html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, (cls, b) in enumerate(CARDS, 1):
    html += f'<section class="card {cls}">' + b.replace('{N}', f'{i:02d} / {total:02d}') + '</section>'
open(os.path.join(OUT, 'cards.html'), 'w').write(html + '</body></html>')
print('cards', total)
