#!/usr/bin/env python3
"""常见肌肉问题的手法处理 ⑥ 髋部力量 —— 图文卡片（1080×1440）。
内容整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（Soft Tissue Therapy for the Lower Limb, Human Kinetics 2025）第三部分导言与第 7 章。
照片为原书图按图框裁切、未改动（本章图中无英文标注）。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64
from PIL import Image

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []


def src(n): return os.path.join(WORK, f'fig7_{n}.png')


def b64(n): return 'data:image/png;base64,' + base64.b64encode(open(src(n), 'rb').read()).decode()


def asp(n):
    w, h = Image.open(src(n)).size; return w / h


def F(n, cap, no=None):
    return (n, cap, no or n.replace('zh', ''))


def row(*figs, cls=''):
    sa = sum(asp(f[0]) for f in figs); gaps = 22 * (len(figs) - 1)
    inner = ''.join(f'<figure style="flex:{asp(f[0]):.4f} 1 0"><img src="{b64(f[0])}"><figcaption><b>图 7.{f[2]}</b><i>｜</i>{f[1]}</figcaption></figure>' for f in figs)
    return f'<div class="frow {cls}" style="--sa:{sa:.4f};--gp:{gaps}px">{inner}</div>'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><span>{i+1}</span><div>{t}</div></li>' for i, t in enumerate(items)) + '</ol>'


def box(label, html, kind=''):
    return f'<div class="box {kind}"><b class="lab">{label}</b>{html}</div>'


def side(fig_html, text_html, rev=False):
    return f'<div class="side{" rev" if rev else ""}">{fig_html}<div class="txt">{text_html}</div></div>'


def two(a, b): return f'<div class="two"><div class="col">{a}</div><div class="col">{b}</div></div>'


SECS = ['力量训练入门', '伸髋肌', '髋外展肌', '髋内收肌', '屈髋肌']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">常见肌肉问题的手法处理<em>⑥</em></span><span class="issue">髋部力量</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 约翰逊《下肢软组织疗法》第 7 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">下肢软组织疗法 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">常见肌肉问题的<br>手法处理</div><div class="cv-no"><small>第</small>6<small>期</small></div></div>
  <div class="cv-topic">手法之外　·　髋部力量训练</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('1a')}"><img src="{b64('3c')}"></div>
  <div class="cv-row3"><img src="{b64('2a')}"><img src="{b64('4a')}"><img src="{b64('6d')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>力量训练入门</div><div><b>02</b>伸髋肌</div><div><b>03</b>髋外展肌</div>
    <div><b>04</b>髋内收肌</div><div><b>05</b>屈髋肌</div><div><b>06</b>水中训练与自测</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 约翰逊《下肢软组织疗法》2025 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、入门 =================
page(0, '为什么做手法的人也要懂力量训练', '不必亲自带训练，但要知道练什么、为什么练', f'''
{two(box('原书的考虑', '推揉、软组织课程里通常<b>不讲力量训练</b>，而多数从业者身边也没有体能教练配合。知道几组简单动作，就是手法很好的<mark>补充</mark>。'),
     box('坚持是难点', '大家普遍<b>坚持不下来</b>；光是聊一聊“为什么要坚持”，就可能让人练得更认真、恢复更快。'))}
<h3>力量训练分两类</h3>
<table class="tbl"><tr><th></th><th>纯力量 / 增肌</th><th>耐力型</th></tr>
<tr><td>做法</td><td>单次举起能承受的大重量</td><td>同一动作重复，如 3 组 × 8–12 次，组间歇 1 分钟</td></tr>
<tr><td>常见对象</td><td>举重、健美</td><td>足球、跑步</td></tr>
<tr><td>本书选择</td><td>—</td><td><mark>偏这一类</mark>：为了找回日常功能</td></tr></table>
<h3>真正的目标：日常动作</h3>
<div class="flow"><span>起床</span><i>→</i><span>站立</span><i>→</i><span>走路</span><i>→</i><span>坐下 / 起身</span><i>→</i><span>洗漱穿衣</span></div>
<p class="tight">骨折、严重扭伤后不能负重，站和走都做不了，但<b>仍有很多稳妥的动作可以做</b>。</p>''')

page(0, '非功能训练，也有它的位置', '很多人看不上“孤立动作”，但不能负重时它很有用', f'''
{two(box('非功能训练', '单独屈伸膝、绕踝、侧卧反复抬腿，都<b>不像真实生活</b>里用腿的方式。'),
     box('功能训练', '负重、走路、上下台阶、爬楼、下蹲、开车……这些才是腿每天要干的活。'))}
{box('例子：严重崴脚', '早期脚不能着地，要拄拐。不练的话，整条腿的肌肉会<b>萎缩、变弱</b>；不少人还因走路姿势改变、过度依赖另一条腿，出现<span class="red">腰痛或对侧腿痛</span>。这时练<mark>髋、大腿和膝</mark>，就能把力量保住。', 'warn')}
<div class="stats"><div><b>自重</b><span>不需要器械</span></div><div><b>弹力带</b><span>轻、中、重三档，便宜好收纳</span></div><div class="hot"><b>在家</b><span>不需要健身房</span></div></div>
{two(box('平衡别落下', '下肢受伤后平衡几乎都会变差，<b>停练越久越差</b>。平衡板要留到后期，<span class="red">用得太早容易再受伤</span>。'),
     box('拉伸在哪', '这一部分不讲拉伸；拉伸动作在前面几期，和对应问题放在一起。'))}''')

page(0, '练多少、怎么加量', '姿势和次数取决于耐受度、恢复阶段和整体体能', f'''
<div class="stages">
 <div class="st t"><b>起步</b><p>2–3 组，每组 <b>5–7 次</b></p></div>
 <div class="st k"><b>逐步增加</b><p>每组加到 <b>12 次</b></p></div>
 <div class="st r"><b>变难</b><p>适应后换成<mark>更需要力量</mark>的动作</p></div>
</div>
{two(box('别贪多', '不少人被要求每天练，甚至一天 3 次。原书作者的经验：这样容易<b>疲劳、肌肉酸痛</b>，反而打击积极性。<mark>少做几组、做标准</mark>，好过累了、烦了以后动作走样。', 'warn'),
     box('不能负重时', '坐位、仰卧、俯卧、侧卧都有对应动作，先用这些。'))}
{two(box('进阶顺序', '每个肌肉的动作大致按<b>从易到难</b>排列；但对一个人容易的，对另一个人可能很难。目标要<b>现实</b>，太难容易泄气或再伤。'),
     box('适用范围', '这些是<b>恢复早期</b>的基础动作，不针对回到赛场；运动员需要更系统的方案，并由运动专业人员带。'))}
<p class="tight">本期动作照片承蒙 Rehab My Patient 网站的 Tim Allardyce 授权原书使用。</p>''')

page(0, '训练计划为什么会失败', '原书表格：常见原因与对策', f'''
<table class="tbl"><tr><th style="width:44%">原因</th><th>对策</th></tr>
<tr><td>觉得非得别人“上手”才能好：“他都没碰我，就给了张动作单”</td><td>讲清楚：多数情况下，<b>布置的动作就是更可能帮到恢复的那部分</b></td></tr>
<tr><td>不明白动作的目的</td><td>解释原因。比如膝、踝有问题也要做<mark>臀桥</mark>：制动期间髋的力量和稳定会下降</td></tr>
<tr><td>翻来覆去同几个动作，太无聊</td><td>准备稳妥的替代动作；进步了就换动作或换姿势</td></tr>
<tr><td>太难；同一种伤给所有人同一套方案</td><td>个体化：<b>有点费劲，但做得到</b></td></tr>
<tr><td>以为训练必须完全不痛</td><td>不该剧痛，但<b>有些不适很正常</b>，是变强的一部分</td></tr>
<tr><td>动作太多或太少</td><td>容易累的人少做几组；容易烦的人多换花样、隔天轮换</td></tr>
<tr><td>动作不标准</td><td>专心做；尽量看着对方做，给具体反馈</td></tr>
<tr><td>坚持了却不见进步</td><td>按时进阶，<mark>逐步过渡到功能训练</mark>；记训练日记</td></tr></table>''')

# ================= 二、伸髋肌 =================
page(1, '伸髋肌：用臀桥看有没有力', '先双腿，再单腿，左右对比', f'''
{row(F('1a', 'a 仰卧臀桥', '1'), F('1b', 'b 单腿臀桥', '1'))}
<h3>看三件事</h3>
<ol class="steps grid">
<li><span>1</span><div><b>难不难：</b>做起来看着轻松还是吃力</div></li>
<li><span>2</span><div><b>骨盆平不平：</b>能保持水平说明有力；抬起那侧往下掉，提示<b>无力</b></div></li>
<li><span>3</span><div><b>抖不抖：</b>出现颤抖提示力量不足</div></li>
<li><span>4</span><div><b>问感受：</b>抬左腿和右腿，哪边更轻松</div></li>
</ol>
{two(box('不能负重的人', '膝、踝不能受力时，不做臀桥，改为<b>俯卧或侧卧</b>伸髋（下页），同样问哪边更弱。这些测试动作本身就能拿来做<mark>力量训练</mark>。'),
     box('哪些情况用得上', '内收肌紧、腹股沟拉伤后、梨状肌综合征；<b>屈髋肌紧</b>时加强伸髋肌，能降低屈髋肌张力。腘绳肌拉伤或发紧后，伸髋也常偏弱。'))}''')

page(1, '伸髋肌：俯卧、侧卧、站立', '仰卧抬臀起步，不要塌腰、拱背', f'''
{row(F('1c', 'c 俯卧后抬腿', '1'), F('1d', 'd 侧卧伸髋', '1'))}
{side(row(F('1e', 'e 站立后伸，可加弹力带', '1'), cls='v w420'),
      box('怎么变难', '单腿臀桥时双臂抱胸；或让伸直的腿<b>在空中画圈</b>，增加稳定难度；或把一只脚搭在支撑腿膝上加重量。') +
      box('俯卧 vs 侧卧', '俯卧要<b>对抗重力</b>抬腿，更费力；侧卧不太稳，但适合很弱的人。口令可以是：<mark>“在天花板上踩个脚印”</mark>。') +
      box('站立', '更接近功能动作，但需要对侧腿稳；<span class="red">胸口要挺直，别弯腰</span>。'))}''')

page(1, '伸髋肌：做成功能动作', '坐站转换、上楼，同样离不开臀肌', f'''
{row(F('2a', 'a 从椅子上站起', '2'), F('2b', 'b 上楼梯', '2'))}
<div class="stages">
 <div class="st k"><b>更容易</b><p>用手撑着从椅子上站起</p></div>
 <div class="st t"><b>更难</b><p>把更多重量放到<b>患侧腿</b></p></div>
 <div class="st r"><b>再难</b><p><mark>单腿</mark>坐站</p></div>
</div>
{two(box('髋的角度不一样', '图 7.1：髋从<b>中立位到后伸</b>；图 7.2：髋从<b>屈曲位回到中立位</b>。不同动作用不同方式练伸髋肌，所以<mark>动作要多样</mark>。'),
     box('顺带练了股四头肌', '这两个动作也需要股四头肌出力，因此<b>膝有问题的人</b>也常用。膝、踝打石膏<b>暂时不能动</b>时，就躺着或坐着收紧臀部，减少臀肌力量流失。'))}''')

# ================= 三、髋外展肌 =================
page(2, '髋外展肌：怎么测有没有力', '坐或仰卧，屈髋屈膝，双膝并拢后向外打开', f'''
{row(F('3a', 'a 仰卧弹力带外展', '3'), F('3b', 'b 仰卧直腿外展', '3'))}
{two(box('a：手或弹力带给阻力', '对方向外打开双膝，你用手或弹力带给阻力，问<b>哪边更弱</b>。坚持不了带子，可以先不用带，或坐着做。'),
     box('b：直腿外展', '无力时很难把腿打开；但<span class="red">毛巾、床单的摩擦</span>也会影响结果。'))}
{box('仰卧并不轻松', '整条腿很重，外展时还得<b>稍微屈髋</b>把腿抬离地面，腹肌弱、腰有问题的人会吃力。<b>对侧屈髋屈膝</b>能让骨盆后倾、减少腰部后伸，更舒服；腿下垫塑料布之类的光滑面，会更容易。')}
{two(box('限制常在内侧', '仰卧外展做不开，往往是<b>腹股沟肌肉紧</b>，而不是外展肌无力，所以加弹力带更有效。'),
     box('不只是不活动的人', '制动、受伤后会变弱，但<mark>常运动的人也可能臀中肌无力</mark>。'))}''')

page(2, '髋外展肌：侧卧和站立', '对抗重力的姿势更难，适合基础较好的人', f'''
{row(F('3c', 'c 侧卧直腿抬起', '3'), F('3d', 'd 侧卧屈膝抬骨盆', '3'))}
{side(row(F('3e', 'e 站立外展', '3'), cls='v w420'),
      box('c 侧卧直腿', '要抬起整条腿，是<b>难度更高</b>的动作之一，适合其他姿势做过以后再练。身体要直，<span class="red">别前倾或后仰</span>。站立做时支撑腿要稳，<b>别往另一侧歪</b>。') +
      box('不用带子也能加难度', '让抬起的腿在空中<b>画小圈</b>，打破稳定，需要更多力量来平衡。'))}
</div>
{two(box('弹力带放哪里', '不加带是基础版；套在<b>膝上方 / 大腿</b>更难；套在<b>踝部</b>再难一级。'),
     box('膝有问题的人', '弹力带<span class="red">别套在踝上</span>：外展时膝外侧受力更大；膝健康的人一般没问题，但要心里有数。', 'warn'))}''')

page(2, '髋外展肌：做成功能动作', '侧向移步，同时练到外展肌和内收肌', f'''
{row(F('4a', 'a 扶桌侧向移步', '4'), F('4b', 'b 侧向上台阶', '4'))}
{two(box('a 侧向移步', '可以在房间里横着走。早期或平衡差的人，<b>扶着桌子</b>做。外展肌和<mark>内收肌</mark>都能练到。'),
     box('b 侧向上台阶', '先屈髋抬腿，再靠外展肌和伸髋肌把<b>身体抬到台阶上</b>。家里楼梯的<mark>底下那一级</mark>就能做。'))}
<div class="flow"><span>屈髋抬腿</span><i>→</i><span>外展跨上</span><i>→</i><span>伸髋把身体抬上去</span></div>
{two(box('和图 7.3 的区别', '图 7.3 多是躺着、单独做外展；这里是<b>站着、负重</b>时用外展肌，更接近走路时<mark>横跨一步</mark>的真实动作。'),
     box('先易后难', '平衡差的人先<b>扶着</b>横走，再过渡到不扶；台阶从<b>低</b>的开始。'))}''')

# ================= 四、髋内收肌 =================
page(3, '髋内收肌：怎么测有没有力', '仰卧“青蛙腿”，再把双膝并回来', f'''
{row(F('5a', 'a 双腿同时并拢', '5'), F('5b', 'b 单腿并拢', '5'))}
{two(box('双腿测的好处', '可以<b>左右对比</b>。看有没有发抖，问哪边更好并。'),
     box('单腿测的不足', '对侧髋有问题时只能单侧做，但<span class="red">没法对比</span>，不知道这算不算对方正常水平。', 'warn'))}
{two(box('坐位', '可以教对方坐着<b>自己对比</b>两侧（下页图 c）。'),
     box('侧卧', '要对抗重力内收，是<b>更费力</b>的测法。用力程度、抬多高、能撑多久，都能反映内收肌力量。'))}''')

page(3, '髋内收肌：从夹膝开始', '腹股沟拉伤后尤其重要，慢性的更要练', f'''
{row(F('5c', 'c 坐位，双手顶膝加阻力', '5'), F('5d', 'd 侧卧，抬起下方整条腿', '5'))}
<div class="stats"><div class="hot"><b>16 周</b><span>内收肌拉伤可能需要的愈合时间</span></div><div><b>尽早</b><span>开始力量训练</span></div></div>
{two(box('起步：夹膝', '试着把两膝<b>夹紧</b>，是等长收缩，坐、躺、侧卧都能做。仰卧时很多人内收肌紧、膝盖<b>落不到地</b>，没关系，这里练的是力量不是柔韧。'),
     box('加难度', '并拢时停在<mark>中间位置</mark>不动，让内收肌托住腿的重量；能撑多久就是耐力的进步。坐位用手顶膝加阻力；侧卧抬起整条腿。'))}
{box('走路就是练内收肌', '走路时内收肌会收缩，帮你<b>走直线</b>，所以<mark>走路本身就是很好的髋部训练</mark>；侧向移步、侧上台阶（图 7.4）同样有用。')}''')

# ================= 五、屈髋肌 =================
page(4, '屈髋肌：坐位抬膝和仰卧', '坐着一次抬一侧膝，对抗阻力', f'''
{side(row(F('6a', 'a 坐位抬膝，手给阻力', '6'), cls='v w420'),
      box('测试', '坐位抬膝加阻力，问<b>哪边更难</b>；也可以用手给阻力，或仰卧做。') +
      box('训练', '对着阻力按住不动，就是<b>等长训练</b>。') +
      row(F('6b', 'b 仰卧屈髋屈膝', '6')))}
{two(box('更容易：仰卧', '不用对抗重力抬膝，适合<mark>恢复早期</mark>。'),
     box('紧不等于有力', '很多人拉伸时觉得屈髋肌“紧”。肌肉<b>变短和被拉长一样可能无力</b>，加强屈髋肌可以纳入整体下肢训练。'))}''')

page(4, '屈髋肌：站立抬腿和直腿抬高', '能看到腿抬多高，比主观感受更客观', f'''
{side(row(F('6c', 'c 靠墙站立抬膝', '6'), cls='v w300'),
      row(F('6d', 'd 仰卧直腿抬高', '6')) +
      box('膝伸直更难', '同样是屈髋，<b>膝伸直</b>抬腿比屈膝更需要力量：仰卧直腿抬高（d）难于屈膝（b）。'))}
{two(box('抬得越高越费力', '每次抬腿都要用屈髋肌；除了<b>爬楼梯</b>，日常生活很少需要很大的屈髋力量。'),
     box('爱运动的人', '需要更大屈髋力量，应转给能带专项训练的专业人员。'))}
{box('水中训练', '水能给运动提供阻力，<b>恢复很早期</b>就能用来改善髋的活动度和力量。在泳池里<mark>向前、向后、横着走</mark>，就能练到髋部主要肌肉；仰卧在水里做直腿外展、内收，分别练外展肌和内收肌。')}''')

# ================= 小结 =================
page(None, '本期回顾', '原书章末 5 个问题，看看能不能答上来', f'''
<ol class="steps">
<li><span>1</span><div>用臀桥测伸髋肌时看哪三件事？<br><b>难不难；骨盆能否保持水平；有没有发抖。</b></div></li>
<li><span>2</span><div>加强外展肌的两个功能动作？<br><b>侧向移步；侧向上台阶。</b></div></li>
<li><span>3</span><div>仰卧“青蛙腿”双侧测内收肌的好处？<br><b>能左右对比。</b></div></li>
<li><span>4</span><div>屈髋时屈膝和伸膝，哪个更费力？<br><b>伸膝。</b></div></li>
<li><span>5</span><div>为什么髋有问题适合水中训练？<br><b>水提供阻力，恢复早期就能做。</b></div></li>
</ol>
<div class="redlines">
<div><b>伸髋肌</b><p>臀桥塌腰拱背；站立后伸时弯腰</p></div>
<div><b>外展肌</b><p>膝有问题还把带子套在踝上；侧卧前倾后仰</p></div>
<div><b>内收肌</b><p>硬把膝压到地面；拉伤后拖着不练</p></div>
<div><b>训练量</b><p>一天练三遍练到酸痛；动作走样还硬做</p></div>
</div>
{box('来源与说明', '整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（人体运动出版社，2025）第三部分导言与第 7 章。照片按原书图框裁切、未改动，原书注明由 Rehabmypatient.com 的 Tim Allardyce 提供。原书受版权保护，本卡片为读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体动作请在专业人员指导下进行。')}''')

EXTRA_ADD = '''
.side>.frow.v.w300{width:300px}
.cv-toc-g.g3{grid-template-columns:repeat(3,1fr)}
'''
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
