#!/usr/bin/env python3
"""常见肌肉问题的手法处理 ⑫ 怎么判断有没有效 —— 图文卡片（1080×1440）。
内容整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（Soft Tissue Therapy for the Lower Limb, Human Kinetics 2025）第 2 章。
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
    inner = ''.join(f'<figure style="flex:{asp(f[0]):.4f} 1 0"><img src="{b64(f[0])}"><figcaption><b>图 2.{f[2]}</b><i>｜</i>{f[1]}</figcaption></figure>' for f in figs)
    return f'<div class="frow {cls}" style="--sa:{sa:.4f};--gp:{gaps}px">{inner}</div>'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><span>{i+1}</span><div>{t}</div></li>' for i, t in enumerate(items)) + '</ol>'


def box(label, html, kind=''):
    return f'<div class="box {kind}"><b class="lab">{label}</b>{html}</div>'


def side(fig_html, text_html, rev=False):
    return f'<div class="side{" rev" if rev else ""}">{fig_html}<div class="txt">{text_html}</div></div>'


def two(a, b): return f'<div class="two"><div class="col">{a}</div><div class="col">{b}</div></div>'


SECS = ['目标怎么定', '怎么测疼痛', '怎么测长度和活动度', '怎么测功能']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">常见肌肉问题的手法处理<em>⑫</em></span><span class="issue">怎么判断有没有效</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 约翰逊《下肢软组织疗法》第 2 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


def nprs(mark=None):
    cols = ['#e9efe6','#dfe9d6','#e9eac9','#f1e6b8','#f3d9a4','#efc08c','#e9a47a','#de8566','#cf6352','#bd4141','#a3192b']
    return '<div class="nprs">' + ''.join(f'<span style="background:{c};color:{"#fff" if i>5 else "#333"}"{" class=on" if mark==i else ""}>{i}</span>' for i, c in enumerate(cols)) + '</div>'

# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">下肢软组织疗法 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">常见肌肉问题的<br>手法处理</div><div class="cv-no"><small>第</small>12<small>期</small></div></div>
  <div class="cv-topic">怎么判断有没有效</div>
</div>
<div class="cv-panel">
  <div class="cv-q"><b>做完手法，</b>怎么知道<mark>有没有用</mark>？</div>
  <div class="flow big"><span>总体目标<br><small>想达到什么</small></span><i>→</i><span>具体目标<br><small>多久、到什么程度</small></span><i>→</i><span>选对测量<br><small>前后对比</small></span></div>
  <div><div class="lab2">数字疼痛评分（0–10）</div>{nprs(6)}<div class="ends"><span>不痛</span><span>想象中极致的痛</span></div></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>三个问题</div><div><b>02</b>目标怎么定</div><div><b>03</b>因人而异</div>
    <div><b>04</b>疼痛怎么测</div><div><b>05</b>长度与活动度</div><div><b>06</b>功能怎么测</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 约翰逊《下肢软组织疗法》2025 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、目标 =================
page(0, '有没有效，先回答三个问题', '手法、训练、建议都一样：做了，就要知道有没有帮上忙', f'''
<ol class="steps">
<li><span>1</span><div><b>总体目标</b>是什么？</div></li>
<li><span>2</span><div>实际做了<b>什么</b>处理？</div></li>
<li><span>3</span><div>打算<b>怎么测</b>效果？</div></li>
</ol>
{two(box('为什么要测', '测出来有效，才知道下一步怎么安排、<b>什么时候可以停</b>；没效果，也能及时换思路。'),
     box('失败也要认', '不仅要看到“有用”，也要承认“没用”。<mark>承认失败</mark>，才能找到妨碍恢复的障碍。'))}
<div class="stats"><div class="hot"><b>目标</b><span>靶心：想达到的状态</span></div><div><b>步骤</b><span>具体目标：通往靶心的每一步</span></div><div><b>测量</b><span>每一步走到了没有</span></div></div>
{box('目标会变', '同一个人处理几周、几个月后，总体目标很可能<b>已经变了</b>。定期回头看一遍，具体目标也要跟着改。')}''')

page(0, '先定总体目标：原书列了 11 种', '每个人的目标都不一样', f'''
<div class="chips">
<span>减轻疼痛</span><span>消除肿胀</span><span>改善平衡</span><span>缓解肌肉僵硬感</span><span>减少或预防抽筋</span><span>恢复关节正常活动</span><span>改善下肢负重</span><span>增强下肢力量</span><span>恢复日常下肢功能</span><span>给对方讲清楚</span><span>帮助改善体态失衡</span>
</div>
<h3>同样是“腿的问题”，目标大不同</h3>
<table class="tbl"><tr><th style="width:42%">对象</th><th>更可能的总体目标</th></tr>
<tr><td>刚受伤：疼、肿、走不了路</td><td>减轻<b>疼痛</b>、消除<b>肿胀</b>、改善负重</td></tr>
<tr><td>没受伤，但小腿<b>老抽筋</b></td><td>减少或预防抽筋</td></tr>
<tr><td>长期膝骨关节炎</td><td>维持<b>日常功能</b></td></tr>
<tr><td>等待开刀，被建议先练腿</td><td>增强下肢<b>力量</b></td></tr></table>
{box('怎么用这张清单', '先从清单里挑出<b>主要目标</b>，再把它拆成具体目标。比如“腘绳肌拉伤恢复”太笼统，拆开后才有东西可测。')}''')

page(0, '具体目标：带时间、带数字', '原书表 2.1 节选', f'''
<table class="tbl"><tr><th style="width:24%">总体目标</th><th>具体目标举例</th></tr>
<tr><td>减轻疼痛</td><td>未来 <b>2 周</b>内，让左膝每天 <b>8/10</b> 的疼痛（数字评分）减轻、发作减少</td></tr>
<tr><td>消除肿胀</td><td>未来 <b>24 小时</b>内，让右踝围度从 <b>35.5 cm</b> 减小</td></tr>
<tr><td>改善平衡</td><td>10 天内，从右腿静止单腿站，进步到右腿站着<b>刷牙、梳头</b></td></tr>
<tr><td>缓解僵硬感</td><td>14 天内，让左侧腘绳肌每天 <b>9/10</b> 的僵硬感减轻、次数减少</td></tr>
<tr><td>减少抽筋</td><td>7 天内，减少右小腿和脚趾<b>夜间</b>抽筋的次数</td></tr>
<tr><td>恢复活动</td><td>3 个月内，左膝恢复<b>完全伸直</b></td></tr>
<tr><td>改善负重</td><td>2 周内，能<b>双脚着地</b>坐在椅子上</td></tr>
<tr><td>日常功能</td><td>4 周内，能无痛走 <b>9 米</b>；2 周内能交替坐下、站起</td></tr>
<tr><td>讲清楚</td><td>下次见面，用足部模型讲解<b>足底筋膜炎</b></td></tr>
<tr><td>改善体态</td><td>每天 3 次、每次 5 下站立位<b>骨盆后倾</b>；每天有意识用中立足姿走 3 分钟，避免内八</td></tr></table>
{two(box('注意开头', '每个具体目标都以<b>时间</b>开头。可以是下次见面前，也可以是对方在意的日子：度假、回去上班、生日。'),
     box('一起商量', '具体目标通常和对方<b>一起定</b>，定下来再决定怎么做。有个期限，对很多人是一种督促。'))}''')

page(0, '同样是崴脚，三个人大不同', '原书表 2.2：都是中度踝外侧韧带扭伤', f'''
<table class="tbl"><tr><th style="width:20%">谁</th><th style="width:38%">健康</th><th>生活与心态</th></tr>
<tr><td><b>86 岁</b><br>公园里被滑板撞到</td><td>自觉健康、不吸烟；双膝骨关节炎，冬天稍重；以前没崴过</td><td>每天上瑜伽课 5 年、走 40 分钟；独居、乐观。“就是扭了一下”，急着回去上瑜伽，问能不能学太极</td></tr>
<tr><td><b>51 岁</b><br>超市里踩到液体滑倒</td><td>高血压、糖尿病前期；同一侧踝 4 年崴了 <b>4 次</b>：“这是我的坏脚”</td><td>久坐工作、从不运动；想减重、想和家人骑车；想学游泳但在意身材；<mark>觉得还会再崴</mark></td></tr>
<tr><td><b>45 岁</b><br>上班时绊倒</td><td>吸烟、高血压、高血脂；慢性腰痛，膝和双踝痛</td><td>体力劳动；认为是工作害的，打算索赔；觉得运动“浪费时间”，要拍片才知道哪里坏了</td></tr></table>
<div class="three">
{box('想一想', '只看这张表，你觉得三个人对同样的处理会有<b>一样的反应</b>吗？')}
{box('障碍在哪', '哪些话透露出对方<b>不太会坚持</b>训练？哪些是心态上的坎？')}
{box('所以', '恢复或维持方案必须<mark>因人而异</mark>，不能一套方案用到底。')}
</div>''')

# ================= 二、疼痛 =================
page(1, '疼痛怎么测：两把常用的尺子', '都是让对方自己评', f'''
<h3>视觉模拟评分（VAS）</h3>
<div class="vas"><div class="bar"><i style="left:50%"></i></div><div class="ends"><span>不痛</span><span>想象中极致的痛</span></div></div>
{box('怎么用', '一条<b>没有刻度</b>的横线，左端不痛、右端是想象中极致的痛，请对方在线上画个记号。线长定为 <b>10 cm</b> 就能换算成数字：画在正中 ≈ 5，靠近右端 ≈ 9，靠近左端 ≈ 2。')}
<h3>数字疼痛评分（NPRS）</h3>
{nprs(6)}
<div class="ends"><span>0 不痛</span><span>10 想象中极致的痛</span></div>
{two(box('怎么用', '同样一条横线，但等距标好 <b>0–10</b>。对方圈出代表自己疼痛的数字，比如圈 6，就记作 <b>6/10</b>。'),
     box('两个小提示', 'VAS 可以改成测<b>僵硬、酸胀、不适</b>。很多功能量表里已经带疼痛分，用了它就<mark>不必再单独</mark>测 VAS 或 NPRS。'))}''')

# ================= 三、长度与活动度 =================
page(2, '肌肉长度怎么测：下肢常用的 5 个', '前后各测一次，用数字说话', f'''
<table class="tbl"><tr><th style="width:36%">测试</th><th>测的是</th></tr>
<tr><td>俯卧屈膝</td><td><b>股四头肌</b>长度</td></tr>
<tr><td>直腿抬高</td><td><b>腘绳肌</b>长度</td></tr>
<tr><td>托马斯试验</td><td><b>屈髋肌</b>长度</td></tr>
<tr><td>奥伯试验</td><td><b>髂胫束</b>长度</td></tr>
<tr><td>面墙后撤步</td><td><b>小腿肌肉</b>长度</td></tr></table>
<h3>面墙后撤步怎么做</h3>
<ol class="steps grid">
<li><span>1</span><div>面对墙站，一只脚向后撤，像做<b>小腿拉伸</b></div></li>
<li><span>2</span><div>看这只脚的脚跟离墙多远（脚跟着地）</div></li>
<li><span>3</span><div>换另一条腿做一遍，<b>左右比较</b></div></li>
<li><span>4</span><div>脚跟离墙<b>越远</b>，小腿肌肉越长</div></li>
</ol>
{box('参考书', '具体测法可参考 Kendall 等《肌肉：测试与功能》，书里有各块肌肉测试的插图。')}''')

page(2, '测出来的，从来不止一块肌肉', '肌肉包在筋膜里，筋膜又连着别处', f'''
<div class="flow"><span>足底</span><i>—</i><span>小腿</span><i>—</i><span>腘绳肌</span><i>—</i><span>臀部</span><i>—</i><span>下背</span></div>
<p class="note">身体后侧的筋膜，从足底一路连到下背</p>
<div class="flow"><span>小腿前侧</span><i>—</i><span>屈髋肌</span><i>—</i><span>腹部</span></div>
<p class="note">身体前侧的筋膜，屈髋肌向上连腹部、向下连小腿前侧</p>
{two(box('所以', '没法真正把一块肌肉<b>单独</b>拎出来测。长度受限，可能来自这块肌肉，也可能来自<b>相连的结构</b>。'),
     box('一个例子', '只放松<b>下背和小腿</b>，一下都没碰腘绳肌，直腿抬高也可能<mark>变好</mark>。'))}
<h3>关节活动度：主动、被动都要测</h3>
{two(box('被动', '由你带着动。可能发现对方其实<b>活动范围不错</b>，只是自己动不了。'),
     box('主动', '对方自己动。会受<b>疼痛</b>和<b>力量不足</b>限制。'))}
{box('哪些因素会限制活动度', '关节本身（比如<b>关节形状</b>），以及周围软组织的<b>过松或过紧</b>。量角器用法和正常范围，可参考 Greene 与 Heckman 的《关节活动的临床测量》。')}''')

# ================= 四、功能 =================
page(3, '功能怎么测：问日常能不能做', '下肢功能量表（LEFS）', f'''
{box('是什么', '1999 年 Binkley 等人编制。不管是下肢哪里的问题，都请对方给一系列日常活动的<b>困难程度</b>打分；2016 年一项系统综述认为它<mark>有效、可靠</mark>，适用于各种下肢肌肉骨骼问题。')}
<h3>量表里问的是这类事</h3>
<div class="chips big"><span>穿鞋</span><span>坐一小时</span><span>在房间之间走动</span><span>从浴缸里出来</span></div>
{two(box('为什么好用', '问的是对方<b>真正在意</b>的事，比单测角度、单测肌力更贴近生活。'),
     box('不能跳也没关系', '对方跳不了时，测<b>走路、上楼梯、从坐到站</b>也完全可以；早期甚至只问“把重心从一条腿移到另一条腿，觉得多费劲”。'))}
{box('跳跃测试', '很多足踝功能测试会用到<b>单腿跳</b>，因为它同时考验力量、平衡和协调。例如慢性踝不稳的跳跃测试，会记录<b>用时、跳的距离</b>和自觉不稳程度。')}''')

page(3, '按部位挑量表', '腘绳肌、膝、足与踝', f'''
<table class="tbl"><tr><th style="width:16%">部位</th><th style="width:34%">量表</th><th>要点</th></tr>
<tr><td>腘绳肌</td><td>腘绳肌结局评分</td><td>5 个方面：酸痛、症状、疼痛、运动、生活质量。<b>≥80%</b> 拉伤风险低，<b>&lt;80%</b> 风险高，可提示将来受伤的可能</td></tr>
<tr><td></td><td>急性腘绳肌损伤功能量表</td><td>10 个条目，急性损伤后评估功能</td></tr>
<tr><td>膝</td><td>膝损伤与骨关节炎结局评分</td><td>疼痛、症状、日常活动、运动娱乐、生活质量；<b>0–100</b>，0 极差、100 没有问题</td></tr>
<tr><td></td><td>国际膝关节文献委员会主观表</td><td>半月板、韧带、髌股问题、骨关节炎都能用</td></tr>
<tr><td></td><td>膝关节协会评分</td><td>专为<b>换膝前后</b>设计，主观加客观</td></tr>
<tr><td>足与踝</td><td>足底筋膜炎疼痛与功能障碍量表</td><td>帮助区分足底筋膜炎和<b>其他原因</b>的足跟痛</td></tr>
<tr><td></td><td>踝骨关节炎量表</td><td>日常活动时的疼痛和困难程度</td></tr></table>
{box('怎么选', '<b>目标决定测量</b>：目标是减轻疼痛，就用疼痛评分；目标是恢复日常功能，就用功能量表。')}''')

page(3, '效果没测出来，说明什么', '一个研究例子：针刺臀部扳机点，前后对比', f'''
<div class="stats"><div class="hot"><b>59</b><span>名男性跑者，随机分两组</span></div><div><b>针刺</b><span>扎入臀部外上方的扳机点</span></div><div><b>假针刺</b><span>针只碰皮肤、不刺入</span></div></div>
<h3>测了什么、什么时候测</h3>
<div class="flow"><span>处理前</span><i>→</i><span>处理后<br>马上</span><i>→</i><span>24 小时</span><i>→</i><span>72 小时</span></div>
{box('测量', '<b>直腿抬高</b>、<b>髋内旋</b>（拍照量角度），加上 VAS 评分。')}
{box('结果', 'VAS 和跑后臀部疼痛<b>没有明显变化</b>；但两组跑后的腘绳肌紧、腘绳肌痛、臀部紧都<mark>明显改善</mark>。')}
<h3>作者给了三种解释</h3>
<ol class="steps">
<li><span>1</span><div>直腿抬高、髋内旋受限，可能和症状<b>本来就没关系</b></div></li>
<li><span>2</span><div>针刺对这些肌肉的长度<b>没有作用</b></div></li>
<li><span>3</span><div>选的测量方法，<b>不适合</b>测出这种变化</div></li>
</ol>''')

page(None, '本期回顾', '原书章末问题', f'''
<ol class="steps">
<li><span>1</span><div>总体目标和具体目标有什么区别？<br><b>总体目标是靶心；具体目标带时间、带数字，是通往靶心的每一步。</b></div></li>
<li><span>2</span><div>本章介绍的两种疼痛评分？<br><b>视觉模拟评分（VAS）和数字疼痛评分（NPRS）。</b></div></li>
<li><span>3</span><div>下肢肌肉长度常用的四个测试？<br><b>俯卧屈膝、直腿抬高、托马斯试验、奥伯试验。</b></div></li>
<li><span>4</span><div>下肢功能量表怎么打分？<br><b>对方给穿鞋、久坐、走动等日常活动的困难程度打分。</b></div></li>
</ol>
{two(box('记住', '<b>先定目标，再选测量</b>。没测，就说不清有没有效；测错了，有效也可能看不出来。'),
     box('系列小结', '从臀部、大腿、小腿、膝、足踝的手法，到力量训练、体态评估、效果评估，<mark>这本书的主要内容到这里就整理完了</mark>。'))}
{box('来源与说明', '整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（人体运动出版社，2025）第 2 章。原书受版权保护，本卡片为读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体手法请在专业人员指导下进行。')}''')

EXTRA = '''
.cv-no{font-size:170px}
.cv-title{white-space:nowrap}
.cv-panel{margin:28px 68px 0;background:#fff;border:1px solid var(--line);padding:30px 40px;height:560px;display:flex;flex-direction:column;justify-content:space-between}
.cv-q{font-family:SerifSC;font-size:44px;font-weight:900;line-height:1.3}
.flow.big span{font-size:30px;padding:16px 8px}
.lab2{font-weight:700;font-size:24px;margin-bottom:10px;color:var(--gray)}
.nprs{display:flex;gap:6px}
.nprs span{flex:1;height:64px;display:flex;align-items:center;justify-content:center;font:700 28px Georgia,serif;border-radius:4px}
.nprs span.on{outline:4px solid var(--ink);outline-offset:2px;transform:scale(1.12)}
.ends{display:flex;justify-content:space-between;font-size:.8em;color:var(--gray);margin-top:8px}
.vas .bar{position:relative;height:8px;background:var(--ink);margin:26px 0 4px;border-radius:4px}
.vas .bar::before,.vas .bar::after{content:'';position:absolute;top:-14px;width:4px;height:36px;background:var(--ink)}
.vas .bar::before{left:0}.vas .bar::after{right:0}
.vas .bar i{position:absolute;top:-22px;width:6px;height:52px;background:var(--red);transform:translateX(-50%) rotate(18deg)}
.chips{display:flex;flex-wrap:wrap;gap:12px}
.chips span{border:1.5px solid var(--ink);background:#fff;padding:10px 18px;font-weight:700}
.chips span:nth-child(3n+1){background:var(--red);color:#fff;border-color:var(--red)}
.chips.big span{font-size:1.15em;padding:14px 26px}
.cv-panel .ends{font-size:22px}
.note{text-align:center;font-size:.78em;color:var(--gray);margin:-4px 0 6px}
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
