#!/usr/bin/env python3
"""肌骨查体① 盂肱关节活动度 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 3 章。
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


SECS = ['为什么要查','怎么查','六个方向','评分与特殊情况']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>①</em></span><span class="issue">盂肱关节活动度</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 3 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>1<small>期</small></div></div>
  <div class="cv-topic">肩　·　盂肱关节活动度</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('3_2')}"><img src="{b64('3_6')}"></div>
  <div class="cv-row3"><img src="{b64('3_4')}"><img src="{b64('3_7')}"><img src="{b64('3_5')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>稳定靠什么</div><div><b>02</b>肩痛定位</div><div><b>03</b>主动与被动</div>
    <div><b>04</b>外展、内收、前屈</div><div><b>05</b>后伸与旋转</div><div><b>06</b>GIRD 与评分</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、为什么要查 =================
page(0, '盂肱关节：活动度大，稳定性差', '球窝关节，活动范围约占球面的 65%', f'''
<div class="stats"><div class="hot"><b>65%</b><span>盂肱关节活动范围约占一个球面</span></div><div><b>3+4</b><span>肩复合体：3 个主要关节 + 4 个次要关节</span></div><div><b>肌肉</b><span>稳定主要靠肌肉控制</span></div></div>
{two(box('动态稳定结构', '肱二头肌腱、冈上肌、冈下肌、小圆肌、肩胛下肌。深层的<b>肩袖</b>把肱骨头压在关节盂里，给浅层肌肉一个稳定支点。'),
     box('静态稳定结构', '关节盂形态、<b>盂唇</b>、盂肱韧带、关节囊、关节内负压。'))}
<table class="tbl"><tr><th style="width:34%">韧带</th><th>主要作用</th></tr>
<tr><td>喙肱韧带、盂肱上韧带</td><td>内收、外旋位时防止肱骨头<b>向下</b>移位</td></tr>
<tr><td>盂肱中韧带</td><td>限制<b>外旋</b>，维持前上方稳定</td></tr>
<tr><td>盂肱下韧带复合体</td><td>对抗<b>前下方</b>移位的关键结构</td></tr></table>
{box('浅层肌肉', '三角肌、斜方肌、胸大肌：在关节稳住之后，负责<b>发力</b>和控制手臂运动。')}''')

page(0, '肩痛常常不在病变的位置', '定位不准，所以要靠查体分辨', f'''
<div class="stats"><div class="hot"><b>15‰</b><span>全科门诊每年肩痛发病约 15/1000</span></div><div><b>到肘止</b><span>肩关节本身的痛，常沿上臂放射到肘</span></div><div><b>颈源</b><span>从耳根放射到肩胛</span></div></div>
{two(box('两大类', '<b>肩袖病变</b>；<b>不稳</b>与骨关节炎。另外还有活动受限、僵硬、神经功能障碍、<mark>肩胛运动障碍</mark>。'),
     box('高风险因素', '某些职业和运动（尤其过顶动作多的）更容易出现肩部问题。'))}
<h3>查体基本要求</h3>
<ol class="steps grid">
<li><span>1</span><div>尽量<b>站立位</b>检查；站不住时可坐位</div></li>
<li><span>2</span><div>始终<b>双侧对比</b></div></li>
<li><span>3</span><div>从<b>前面和后面</b>各看一遍，找肌萎缩和肩胛运动障碍</div></li>
<li><span>4</span><div><b>肩胛胸壁关节、肩锁关节</b>每次都要专门检查</div></li>
</ol>
{box('为什么不直接拍片', '软组织问题，很多时候仔细查体就能判断，<b>省掉</b>一部分辅助检查；查体还能帮助判断影像所见是否和症状相符。')}''')

# ================= 二、怎么查 =================
page(1, '主动和被动，都要测', '两者对比，才能看出问题出在哪', f'''
<table class="tbl"><tr><th style="width:18%"></th><th>被动活动度</th><th>主动活动度</th></tr>
<tr><td>谁来动</td><td>检查者带着动</td><td>受检者自己动</td></tr>
<tr><td>范围</td><td>通常<b>更大</b></td><td>肌肉限制肱骨头移位，尤其是旋转</td></tr>
<tr><td>反映</td><td>韧带、关节囊等软组织的<b>极限</b></td><td>还受<b>疼痛</b>、肌力影响</td></tr></table>
<div class="flow"><span>被动正常<br><small>主动受限</small></span><i>→</i><span>想到疼痛<br><small>或肌力问题</small></span></div>
<div class="flow"><span>主动、被动<br><small>都受限</small></span><i>→</i><span>肩关节僵硬<br><small>粘连性关节囊炎 / 原发骨关节炎</small></span></div>
{two(box('怎么量', '传统用<b>量角器</b>，或让受检者站在墙上画好的角度线前。'),
     box('新方法', '激光、高分辨率摄像头追踪动作的系统，比量角器或 Constant 评分里的解剖标志<mark>更准确</mark>。'))}''')

page(1, '先找到休息位', '关节囊松弛、可动空间大的位置', f'''
{row(F('3_1', 'a、b 肩关节休息位'))}
{two(box('休息位的特点', '周围软组织<b>放松</b>，关节囊松弛，关节面贴合度低，被动活动时可动范围大。'),
     box('具体姿势', '肩胛平面内外展约 <b>40°</b>（或外展极限的 45%）、旋转中立、前屈 <b>30°</b>。'))}
{box('因人调整', '关节过松或过紧的人，休息位会不同：按其<b>外展极限</b>的 45% 来定，不必拘泥于 40°。')}''')

# ================= 三、六个方向 =================
page(2, '外展：0–180°', '在肩胛平面里测，结果更可靠', f'''
{row(F('3_2', 'a 外展 90°　b 外展 180°'))}
<div class="stats"><div class="hot"><b>0–15°</b><span>冈上肌启动</span></div><div><b>15–90°</b><span>三角肌接力</span></div><div><b>60–120°</b><span>疼痛弧：提示肩峰下撞击</span></div></div>
{two(box('为什么带 30° 前屈', '正常肩关节有约 30° 前倾，沿肩胛平面外展，前后软组织都放松；纯冠状面外展会给<b>前方结构</b>额外应力，结果失真。'),
     box('受限或疼痛见于', '肩峰下撞击、<b>冈上肌撕裂</b>、三角肌病变、盂肱关节骨关节炎。辅助外展肌：喙肱肌、肱二头肌、大圆肌、胸大肌、前锯肌、斜方肌。'))}''')

page(2, '内收与前屈', '内收可以用尺子量', f'''
{row(F('3_3', '休息位内收'), F('3_4', 'a 前屈 90°　b 前屈 120°'))}
{two(box('内收', '分<b>休息位内收</b>（手臂贴身体）和<b>水平内收</b>（前屈 90° 后内旋，向对侧肩移动）。量肱骨外上髁到对侧肩峰的直线距离，平均约 <b>25 cm</b>。肩在内收方向力量大。'),
     box('前屈', '矢状面向前上举，正常 <b>0–180°</b>，一般伸直肘测。主要靠三角肌前束、胸大肌、喙肱肌；<mark>腋神经麻痹</mark>、骨关节炎会影响。'))}
{box('内收的动力肌', '胸大肌、背阔肌、大圆肌、小圆肌、肩胛下肌、喙肱肌，其中任何一块出问题都可能影响内收。')}''')

page(2, '后伸与内旋', '内旋看手能摸到脊柱哪一节', f'''
{row(F('3_5', '后伸'), F('3_6', 'a 背后摸脊柱　b 外展 90° 位内旋'))}
<div class="two"><div class="col">{box('后伸', '手臂向身后，约 <b>60°</b>。三角肌后束、小圆肌、大圆肌、肱三头肌长头、背阔肌参与。')}</div>
<div class="col">{box('外展 90° 位内旋', '用角度记录，正常约 <b>50–60°</b>，非优势侧约多 4°。')}</div></div>
<h3>背后摸脊柱：Constant 分级</h3>
<div class="flow"><span>大腿外侧</span><i>→</i><span>臀部</span><i>→</i><span>腰骶</span><i>→</i><span>腰 3</span><i>→</i><span>胸 12</span><i>→</i><span>肩胛间<br><small>胸 7</small></span></div>
{box('注意', '背后摸脊柱时还会用到肘、腕、手的活动度，结果<b>不只</b>反映肩关节内旋。')}''')

page(2, '外旋：肩部力量小的动作', '姿势不同，正常值差很多', f'''
{row(F('3_7', 'a 体侧外旋　b 外展 90° 位外旋'))}
<div class="stats"><div class="hot"><b>≈75°</b><span>体侧、屈肘 90° 外旋</span></div><div class="hot"><b>≈98°</b><span>外展 90° 位外旋</span></div><div><b>肩袖</b><span>主动外旋不足多与它有关</span></div></div>
{two(box('动力肌', '冈下肌、小圆肌、肱三头肌长头。外旋是肩关节<b>力量小</b>的动作。'),
     box('投掷者的外旋', '优势侧外旋<b>增大</b>：肱骨后倾增加、前关节囊松、后侧关节囊和肌腱紧。这样在后期挥臂阶段，前方稳定结构受力更小。'))}''')

# ================= 四、评分与特殊情况 =================
page(3, 'GIRD：盂肱关节内旋不足', '过顶投掷运动员常见', f'''
<div class="stats"><div class="hot"><b>&gt;20°</b><span>内旋比对侧少 20° 以上</span></div><div><b>90°</b><span>外展 90° 位测内旋</span></div><div><b>双侧</b><span>一定和健侧比</span></div></div>
{two(box('可能原因', '<b>盂唇撕裂</b>；后关节囊和肩袖<b>紧张</b>。'),
     box('哪些运动', '网球、棒球、标枪、手球、垒球、排球等<mark>过顶投掷</mark>动作多的项目。'))}
<table class="tbl"><tr><th style="width:30%">投掷侧</th><th>常见变化</th></tr>
<tr><td>外旋</td><td><b>增大</b></td></tr>
<tr><td>内旋</td><td>可能<b>减少</b>，超过 20° 即为 GIRD</td></tr>
<tr><td>结构</td><td>肱骨后倾增加；前关节囊松，后侧紧</td></tr></table>
{two(box('查体提示', '投掷运动员只测优势侧容易误判：<b>先测健侧</b>，再算差值。'),
     box('测量要点', '测时<b>固定肩胛</b>，不让肩胛胸壁关节代偿；双侧都测内旋、外旋和<b>总旋转弧度</b>。'))}''')

page(3, '肩功能评分：Constant 与牛津', '活动度是评分里分量重的一项', f'''
<table class="tbl"><tr><th style="width:30%">Constant 评分</th><th style="width:18%">分值</th><th>谁来评</th></tr>
<tr><td>疼痛</td><td>0–15</td><td>受检者</td></tr>
<tr><td>日常活动</td><td>0–20</td><td>受检者</td></tr>
<tr><td>活动度</td><td><b>0–40</b></td><td>检查者</td></tr>
<tr><td>肌力</td><td>0–25</td><td>检查者</td></tr></table>
<div class="stats"><div class="hot"><b>≥86</b><span>很好（86–100）</span></div><div><b>71–85</b><span>好</span></div><div><b>56–70</b><span>一般</span></div></div>
<p class="note">低于 56 分为差。Constant 评分 1987 年设计，被视为欧洲的金标准，满分 100</p>
{two(box('牛津肩评分（Oxford）', '受检者<b>自评</b>，12 个问题，问日常活动能不能做、做时痛不痛。'),
     box('日常功能底线', '能自己完成<b>会阴清洁、梳头、洗腋下、用勺吃饭</b>。做不到时，要考虑进一步干预（包括开刀）。'))}''')

page(None, '本期回顾', '六个方向的参考值', f'''
<table class="tbl"><tr><th style="width:24%">方向</th><th style="width:26%">参考范围</th><th>要点</th></tr>
<tr><td>外展</td><td>0–180°</td><td>肩胛平面测；疼痛弧 60–120°</td></tr>
<tr><td>内收</td><td>外上髁到对侧肩峰约 25 cm</td><td>分休息位与水平内收</td></tr>
<tr><td>前屈</td><td>0–180°</td><td>伸肘测</td></tr>
<tr><td>后伸</td><td>约 60°</td><td></td></tr>
<tr><td>内旋</td><td>外展 90° 位 50–60°</td><td>背后摸脊柱按 Constant 分级</td></tr>
<tr><td>外旋</td><td>体侧约 75°；外展 90° 位约 98°</td><td>力量小的动作</td></tr></table>
{two(box('记住', '主动、被动都要测；<b>两者都受限</b>，先想到粘连性关节囊炎或骨关节炎。'),
     box('下期预告', '肩胛胸壁关节与肩锁关节：肩胛运动障碍、肌力试验、交叉内收、Paxinos 试验。'))}
{box('来源与说明', '整理自 Lane、Gobbi 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam，Springer/ISAKOS，2023）第 3 章。照片为原书图片，仅裁切未改动。原书受版权保护，本卡片为读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体检查请在专业人员指导下进行。')}''')

EXTRA = '''
.cv-no{font-size:170px}
.cv-title{white-space:nowrap}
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
