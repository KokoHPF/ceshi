#!/usr/bin/env python3
"""常见肌肉问题的手法处理 ⑦ 膝部力量 —— 图文卡片（1080×1440）。
内容整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（Soft Tissue Therapy for the Lower Limb, Human Kinetics 2025）第 8 章。
照片为原书图按图框裁切、未改动（本章图中无英文标注）。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64
from PIL import Image

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []


def src(n): return os.path.join(WORK, f'fig8_{n}.png')


def b64(n): return 'data:image/png;base64,' + base64.b64encode(open(src(n), 'rb').read()).decode()


def asp(n):
    w, h = Image.open(src(n)).size; return w / h


def F(n, cap, no=None):
    return (n, cap, no or n.replace('zh', ''))


def row(*figs, cls=''):
    sa = sum(asp(f[0]) for f in figs); gaps = 22 * (len(figs) - 1)
    inner = ''.join(f'<figure style="flex:{asp(f[0]):.4f} 1 0"><img src="{b64(f[0])}"><figcaption><b>图 8.{f[2]}</b><i>｜</i>{f[1]}</figcaption></figure>' for f in figs)
    return f'<div class="frow {cls}" style="--sa:{sa:.4f};--gp:{gaps}px">{inner}</div>'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><span>{i+1}</span><div>{t}</div></li>' for i, t in enumerate(items)) + '</ol>'


def box(label, html, kind=''):
    return f'<div class="box {kind}"><b class="lab">{label}</b>{html}</div>'


def side(fig_html, text_html, rev=False):
    return f'<div class="side{" rev" if rev else ""}">{fig_html}<div class="txt">{text_html}</div></div>'


def two(a, b): return f'<div class="two"><div class="col">{a}</div><div class="col">{b}</div></div>'


SECS = ['膝部力量怎么测', '屈膝肌', '伸膝肌', '功能训练']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">常见肌肉问题的手法处理<em>⑦</em></span><span class="issue">膝部力量</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 约翰逊《下肢软组织疗法》第 8 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">下肢软组织疗法 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">常见肌肉问题的<br>手法处理</div><div class="cv-no"><small>第</small>7<small>期</small></div></div>
  <div class="cv-topic">手法之外　·　膝部力量训练</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('8')}"><img src="{b64('11')}"></div>
  <div class="cv-row3"><img src="{b64('5')}"><img src="{b64('9')}"><img src="{b64('13')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>膝部力量怎么测</div><div><b>02</b>屈膝肌</div><div><b>03</b>伸膝肌</div>
    <div><b>04</b>坐站与下蹲</div><div><b>05</b>分腿蹲与台阶</div><div><b>06</b>水中与平衡</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 约翰逊《下肢软组织疗法》2025 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、怎么测 =================
page(0, '膝部力量：不只是屈和伸', '测的是屈膝、伸膝，但心里要想着日常动作', f'''
{two(box('这些动作适合谁', '膝骨关节炎、<b>膝关节术后</b>；腘绳肌抽筋、发紧，股四头肌紧时，练对侧肌肉也有帮助。'),
     box('改不了膝形，但能帮平衡', '对膝过伸、膝屈曲、O 型腿、X 型腿，力量训练<b>改变不了膝的形态</b>，但可能改善平衡。不少动作也适合<mark>足踝问题</mark>的人。'))}
<h3>膝每天要干的活</h3>
<div class="flow"><span>坐下 / 站起</span><i>→</i><span>上下楼</span><i>→</i><span>踩刹车</span><i>→</i><span>蹲下穿鞋、捡东西</span></div>
<p class="tight">这些不光要力量，还要<b>柔韧和平衡</b>。能不能完成这些事，本身就是判断恢复程度的标准。</p>
<div class="stages">
 <div class="st k"><b>主动屈伸</b><p>不加阻力；适合<b>恢复早期</b>、长期制动后</p></div>
 <div class="st t"><b>手给阻力</b><p>你用手抵住，左右对比</p></div>
 <div class="st r"><b>弹力带</b><p>阻力更稳定，可在家做</p></div>
</div>
{two(box('不加阻力时靠什么判断', '靠对方说<b>难不难、左右差多少</b>；你也能看出他用了多大劲、膝能屈伸到哪。'),
     box('姿势怎么选', '俯卧、坐位、仰卧、站立都行。<span class="red">平衡差的人先别站着测</span>；后期反而可以特意用站姿来练平衡。'))}''')

# ================= 二、屈膝肌 =================
page(1, '屈膝肌：脚跟往臀部收', '俯卧或仰卧，一侧一侧屈膝，问哪边更吃力', f'''
{row(F('1', '俯卧主动屈膝', '1'))}
{row(F('2', '仰卧主动屈膝', '2'))}
{two(box('俯卧不适合', '趴不下去、趴不住的人；<span class="red">膝前侧有软组织损伤</span>时也别用，膝压在床上会不舒服。', 'warn'),
     box('不同姿势，费劲点不同', '站着屈膝，<b>动作末段</b>抬脚跟更费力；俯卧时，<b>动作开头</b>更费力。所以换个姿势，结果可能不一样。'))}
<p class="tight">健康人做这个很轻松；受伤后可能很难，可以<mark>先从坐位开始</mark>。</p>''')

page(1, '屈膝做不到底，不一定是没力', '先分清是力量不够，还是关节被“卡住”', f'''
<div class="three">
{box('肿胀', '膝受伤或术后常见的水肿，会限制屈膝。')}
{box('肌肉很发达', '腘绳肌和小腿肌肉都很粗，屈膝时相互挤住，膝<b>弯不到底</b>。')}
{box('体重较大', '膝周围的脂肪也会限制屈膝。')}
</div>
{box('怎么区分', '肌肉粗、体重大造成的受限，应该是<mark>左右两侧差不多</mark>；只有一侧明显受限，就要多想想是不是力量或局部问题。')}
{row(F('3a', 'a 坐位，弹力带', '3'), F('3b', 'b 俯卧，弹力带', '3'))}
{two(box('手给阻力', '俯卧、仰卧更便于加阻力：站在床尾，手<b>托住踝部</b>，让对方“把脚跟往臀部带”。你的杠杆很长，适合测<b>本来就很有力</b>的人，比如橄榄球运动员。'),
     box('弹力带训练', '从<b>膝伸直</b>开始，对着弹力带<b>慢慢屈膝</b>。适合膝骨关节炎、膝术后，也是<mark>腘绳肌拉伤</mark>恢复的重要一环。'))}''')

page(1, '屈膝肌：站着练', '对抗重力屈膝，更接近功能动作，往往不用加阻力', f'''
{row(F('4', '扶着桌子，站立屈膝'))}
{two(box('扶着更稳', '很多人扶着<b>桌面或椅背</b>保持平衡会更好。'),
     box('腘绳肌抽筋', '腘绳肌在<b>缩短</b>时容易抽筋。快速缓解：收缩<mark>股四头肌或屈髋肌</mark>，也就是做下一节的伸膝动作。'))}
<div class="stats"><div><b>坐位</b><span>弹力带，较稳</span></div><div><b>俯卧</b><span>弹力带</span></div><div class="hot"><b>站立</b><span>对抗重力，更功能化</span></div></div>''')

# ================= 三、伸膝肌 =================
page(2, '伸膝肌：坐着把腿伸直', '简单的测试：坐位能把腿伸到多直', f'''
{side(row(F('5', '坐位伸膝测试', '5'), cls='v w420'),
      box('不加阻力也费劲', '腿要<b>对抗重力</b>抬起来，本身就需要力量。') +
      box('手给阻力', '对方俯卧、先屈膝（图 8.1），你把手放在<b>踝前侧</b>，让对方伸膝，把踝放回床面。') +
      box('什么时候加阻力', '恢复早期<b>很少需要</b>；后期再把手放在踝前侧，对方开始伸膝前就给阻力。'))}
{two(box('坐位的好处', '屈髋约 90° 时伸膝，脚要<b>抬过 90°</b>，在不能负重时是很好的进阶；屈髋伸膝还<mark>有助淋巴回流、减轻膝肿</mark>。'),
     box('坐位的要求', '需要<b>腘绳肌柔韧性</b>好，否则腿伸不直、后侧发紧。', 'warn'))}''')

page(2, '伸膝肌：从毛巾卷开始', '仰卧，膝下垫一条卷起的小毛巾，把腿伸直', f'''
{row(F('6', '仰卧，膝下毛巾卷，伸膝'))}
{two(box('为什么先做它', '伸膝肌只在<b>很小范围</b>内工作；坐不了、站不了的人也能做，所以特别适合<mark>受伤后的早期</mark>。和图 8.5 比，那里膝的活动范围大得多。'),
     box('膝屈曲的人', '膝后侧软组织挛缩引起的<b>膝屈曲</b>，垫不垫毛巾，这个动作都有帮助。'))}
<div class="three">
{box('拮抗作用', '股四头肌（和屈髋肌）是腘绳肌的拮抗肌，大腿前侧收缩能<b>降低后侧张力</b>，所以能缓解腘绳肌抽筋。')}
{box('适合谁', '膝骨关节炎、膝术后的人，伸膝训练都很重要。')}
{box('也练了踝', '本节负重动作都可以纳入踝部力量训练，前提是<span class="red">没有禁忌</span>，比如骨折还没长好。', 'warn')}
</div>''')

page(2, '伸膝肌：俯卧弹力带', '一只手要能握住弹力带', f'''
{row(F('7', '俯卧，对抗弹力带伸膝'))}
<div class="stages">
 <div class="st k"><b>仰卧毛巾卷</b><p>小范围伸膝，早期就能做</p></div>
 <div class="st t"><b>坐位伸膝</b><p>大范围，对抗重力</p></div>
 <div class="st r"><b>俯卧弹力带</b><p>对抗弹力带阻力</p></div>
</div>
{two(box('俯卧怎么做', '对方俯卧、手握弹力带，带子套在脚上；从屈膝位<b>对着阻力把膝伸直</b>。'),
     box('能俯卧再做', '趴着不舒服、膝前侧有伤的人，换仰卧或坐位。'))}
{box('屈、伸都要练', '屈膝肌和伸膝肌<b>互为拮抗</b>。膝骨关节炎、膝术后，两组都要练；腘绳肌抽筋、发紧时，多练<mark>前侧</mark>；股四头肌紧时，练练后侧。')}''')

# ================= 四、功能训练 =================
page(3, '坐站转换：常被忽略的训练', '还走不远时，先练从椅子上站起来', f'''
{row(F('8', '双臂抱胸，坐下、站起'))}
{two(box('为什么有用', '站着就需要伸膝肌把腿<b>撑直</b>，伤后这一点就可能很难。双腿负重，患侧可以<b>逐步多分一点重量</b>。'),
     box('怎么过渡', '先用手撑着站起，慢慢做到<b>不用手</b>；把双臂抱在胸前，就能逼着自己不用手。'))}
<h3>怎么加难度</h3>
<div class="stages">
 <div class="st k"><b>快起慢坐</b><p>坐下比站起更难：股四头肌要<mark>离心收缩</mark>控制下降</p></div>
 <div class="st t"><b>重心偏患侧</b><p>更多重量放到患侧膝，动作仍然稳</p></div>
 <div class="st r"><b>单腿坐站</b><p>难度更高</p></div>
</div>''')

page(3, '靠墙小蹲', '能站稳以后，靠着墙做小幅度下蹲', f'''
{row(F('9', '背靠墙，小幅下蹲', '9'))}
{two(box('比坐站更难？', '对有些人来说是，因为要<b>平衡</b>。'),
     box('好处', '重量分在<b>两条腿</b>上，比单腿动作更容易、更稳。'))}
<h3>进阶顺序</h3>
<div class="flow"><span>靠墙小蹲</span><i>→</i><span>不靠墙小蹲</span><i>→</i><span>靠墙深蹲</span><i>→</i><span>不靠墙深蹲</span></div>
{two(box('靠墙的作用', '墙给身体一个<b>依靠</b>，平衡还不太好的人也能开始蹲。'),
     box('下一步', '会做小蹲后，可以进阶到<b>分腿蹲</b>（下页），患侧腿在前。'))}''')

page(3, '分腿蹲：先小幅，再加深', '扶着椅背或桌面，一前一后站，患侧腿在前', f'''
{row(F('10', '小幅分腿蹲，扶着支撑', '10'), F('11', '完整分腿蹲', '11'))}
{two(box('先小幅', '身体只<b>往下降一点</b>；能做了，再降低、加深弓步。小幅弓步比<b>完整弓步</b>更适合起步，后者要很大的力量和平衡。'),
     box('膝不过踝', '弓步时前膝要<b>保持在踝的正上方</b>，<span class="red">别往前超过脚踝</span>。口令：<mark>让后膝往地面落</mark>，而不是往前冲。', 'warn'))}
<h3>下蹲类动作的进阶</h3>
<div class="flow"><span>坐站转换</span><i>→</i><span>靠墙小蹲</span><i>→</i><span>小幅分腿蹲</span><i>→</i><span>完整分腿蹲</span></div>''')

page(3, '单腿屈膝与走路', '全部重量压在一侧膝上，适合后期', f'''
{side(row(F('12', '单腿小幅屈膝', '12'), cls='v w420'),
      box('单腿屈膝', '对有些人太难，因为<b>全部重量</b>都在一侧膝上；但后期正需要它。') +
      box('加难度', '做得<b>更慢</b>更难；再进一步，屈得<b>更深</b>。'))}
{box('走路，加一根手杖', '走路是改善膝部平衡和力量的简单方法。<b>手杖等辅助器具</b>能提供稳定，让人走得更久，别小看它。很多人觉得拄拐“显老”不愿用——在外面不想用，至少<mark>在家里用起来</mark>：这可能就是一直坐着，还是在家里走动的区别。')}''')

page(3, '上台阶：容易的是上，难的是下', '早期扶着扶手，一次靠一侧膝把身体抬上去', f'''
{row(F('13', '扶着扶手上台阶'))}
{two(box('调难度', '台阶<b>矮</b>一点更容易，<b>高</b>一点更难。'),
     box('下台阶更难', '下台阶时支撑腿的伸膝肌要<mark>离心收缩</mark>。想加难度，就让对方<b>慢慢下</b>，用患侧腿控制。'))}''')

page(None, '水中训练、平衡与本期回顾', '水里能做陆地上还做不了的动作', f'''
{two(box('水中训练', '在水里屈伸膝、做“蹬自行车”动作；<b>不负重</b>，是早期恢复很有价值的部分。双腿、单腿下蹲在水里也<mark>比陆地上容易</mark>。'),
     box('别忘了平衡', '膝受伤后、膝骨关节炎的人，平衡常受影响。平衡训练放在下一期（足与踝）。'))}
<ol class="steps">
<li><span>1</span><div>主动屈膝受限，除了无力还可能是什么？<br><b>肿胀；肌肉很发达；体重较大。</b></div></li>
<li><span>2</span><div>坐位或俯卧测伸膝，阻力加在哪？<br><b>踝前侧。</b></div></li>
<li><span>3</span><div>屈髋约 90° 伸膝，一个好处、一个要求？<br><b>助淋巴回流、减肿；需要腘绳肌柔韧。</b></div></li>
<li><span>4</span><div>为什么坐下比站起难？<br><b>股四头肌要离心收缩控制下降。</b></div></li>
<li><span>5</span><div>会靠墙小蹲后，怎么进阶？<br><b>不靠墙小蹲；靠墙深蹲；不靠墙深蹲。</b></div></li>
</ol>
{box('来源与说明', '整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（人体运动出版社，2025）第 8 章。照片按原书图框裁切、未改动，原书注明由 Rehabmypatient.com 的 Tim Allardyce 提供。原书受版权保护，本卡片为读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体动作请在专业人员指导下进行。')}''')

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
