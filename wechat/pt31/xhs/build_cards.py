#!/usr/bin/env python3
"""肌骨查体③ 肩袖肌力试验与盂肱关节不稳 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 5、7 章。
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


SECS = ['查之前','肩袖肌力试验','其他肌肉与撞击','盂肱关节不稳']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>③</em></span><span class="issue">肩袖与盂肱关节不稳</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 5、7 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>3<small>期</small></div></div>
  <div class="cv-topic">肩　·　肩袖肌力试验与盂肱关节不稳</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('5_1')}"><img src="{b64('7_3')}"></div>
  <div class="cv-row3"><img src="{b64('5_6')}"><img src="{b64('5_4')}"><img src="{b64('7_2')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>视诊与肌力分级</div><div><b>02</b>冈上肌、冈下肌</div><div><b>03</b>小圆肌、肩胛下肌</div>
    <div><b>04</b>撞击与二头肌腱</div><div><b>05</b>盂肱稳定结构</div><div><b>06</b>前后方不稳</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、查之前 =================
page(0, '先问、先看、先摸', '疼痛、无力、不稳、僵硬，是肩部的四大主诉', f'''
{two(box('问', '慢性肩袖撕裂的痛：<b>弥漫、起病隐匿</b>，过顶动作时加重，常常<mark>夜里睡觉更痛</mark>。无力多半是疼痛抑制，但也要想到肩袖损伤和<b>神经损伤</b>，神经查体不能省。'),
     box('看', '脱衣过程就能看出功能受限。<b>正面</b>：双肩高低（优势侧略低属正常）、“大力水手征”、腋前襞消失、三角肌萎缩；<b>侧面</b>：轮廓；<b>背面</b>：冈上、冈下窝凹陷，双手叉腰更明显。'))}
<table class="tbl"><tr><th style="width:26%">触诊肌腱</th><th>姿势与位置</th></tr>
<tr><td>冈上肌腱</td><td>肩内收、内旋、轻度后伸（前臂贴腹）；肩峰<b>前外缘下方</b></td></tr>
<tr><td>冈下肌、小圆肌腱</td><td>前屈 90°、外旋 20°、内收 10°（“思考者”姿势）；肩峰<b>后外缘下方</b></td></tr>
<tr><td>肩胛下肌腱</td><td>上臂在体侧、中立位；锁骨下方，喙突外侧、结节间沟内侧</td></tr></table>
{box('先测活动度', '活动受限会改变受测肌肉的位置，造成“无力”的假象。比如内旋不够，就<span class="red">不适合做抬离试验</span>。', 'warn')}''')

page(0, '肌力怎么分级、怎么测', '徒手肌力分级最常用，测力计更准', f'''
<table class="tbl"><tr><th style="width:16%">级别</th><th>能做到什么</th></tr>
<tr><td>0</td><td>无肌肉收缩</td></tr><tr><td>1</td><td>仅有收缩</td></tr>
<tr><td>2</td><td>去除重力后可完成全范围</td></tr><tr><td>3</td><td>可抗重力完成全范围</td></tr>
<tr><td>4</td><td>可抗中等阻力完成全范围</td></tr><tr><td>5</td><td>可抗完全阻力完成全范围</td></tr></table>
<table class="tbl"><tr><th style="width:18%">动作</th><th style="width:20%">主要测</th><th>手持测力计的摆法</th></tr>
<tr><td>外展</td><td>冈上肌</td><td>外展 90°、前屈 45°、伸肘、掌心向下；测力计放肱骨外上髁</td></tr>
<tr><td>外旋</td><td>冈下肌</td><td>上臂在体侧、屈肘 90°、拇指朝上；放尺骨茎突近端前臂背侧，<b>固定肘部</b></td></tr>
<tr><td>内旋</td><td>肩胛下肌</td><td>前屈 90°、屈肘 90°；放手掌侧，另一手摸鹰嘴，确认是内旋不是内收</td></tr></table>
<p class="note">徒手分级对轻微无力和两侧不平衡不够敏感；无论哪种方法，都要两侧对比</p>''')

# ================= 二、肩袖肌力试验 =================
page(1, '冈上肌：空罐试验与落臂试验', '三角肌会代偿外展，所以要想办法削弱它的作用', f'''
{row(F('5_1', 'a 空罐试验 b Jobe 试验'))}
{two(box('空罐 / Jobe 试验', '外展 90°、<b>充分内旋、拇指朝下</b>，再前屈约 30°；检查者在前臂远端向下压，受检者保持不动。因疼痛或无力撑不住为阳性。改成外旋 45° 的“满罐”试验疼痛更轻，准确度相近。'),
     box('落臂试验', '检查者把手臂外展到 90°，让受检者<b>慢慢放下</b>。因剧痛做不到、或手臂突然掉下，为阳性，提示冈上肌腱撕裂。'))}
<div class="stats"><div class="hot"><b>53–89%</b><span>空罐试验敏感度（特异度 65–82%）</span></div><div><b>77–98%</b><span>落臂试验特异度</span></div><div><b>10–73%</b><span>落臂试验敏感度</span></div></div>''')

page(1, '冈下肌：外旋迟滞征与坠落征', '冈下肌是 0° 外展位主要的外旋肌', f'''
{row(F('5_2', '外旋迟滞征'), F('5_3', '坠落征'))}
{two(box('外旋迟滞征', '上臂在体侧、屈肘 90°，检查者把肩放在肩胛平面<b>外展 20°、极限外旋</b>，固定肘部，让受检者保持。手臂往回“落”到中立位为阳性，提示冈下肌撕裂。'),
     box('坠落征', '同样的方法，换到肩胛平面<b>外展 90°</b>、屈肘 90°、极限外旋，任何迟滞或掉落为阳性，测的是<mark>后下方肩袖</mark>（冈下肌与小圆肌）。'))}
<div class="stats"><div class="hot"><b>46–98%</b><span>外旋迟滞征敏感度</span></div><div><b>72–98%</b><span>外旋迟滞征特异度</span></div><div><b>肘</b><span>测外旋时都要固定</span></div></div>''')

page(1, '小圆肌与肩胛下肌', '小圆肌在外展 90° 位外旋；肩胛下肌要避开胸大肌', f'''
{row(F('5_4', 'a 小圆肌肌力 b 吹号征'), F('5_5', '抬离试验'), F('5_6', '压腹试验阳性'))}
<table class="tbl"><tr><th style="width:20%">试验</th><th style="width:52%">做法与阳性</th><th>敏感度 / 特异度</th></tr>
<tr><td>吹号征</td><td>外展 90°、屈肘 90°，托住肘对抗外旋，做不到为阳性；或让受检者把手送到嘴边，需<b>外展、屈肘</b>代偿</td><td>100% / 93%</td></tr>
<tr><td>Gerber 抬离</td><td>手背放腰中段，再抬离后背；抬不起为阳性。被动抬离后保持不住，为抬离迟滞征</td><td>17–100% / 60–98%</td></tr>
<tr><td>压腹（拿破仑）</td><td>极限内旋压腹，看腕：屈腕 90° 为阳性（上下部撕裂），30–60° 为中间型</td><td>40–43% / 93–98%</td></tr>
<tr><td>熊抱</td><td>手掌搭对侧肩、伸指、肘在身前，检查者向外旋方向拉手；拉开或比健侧弱 20% 为阳性</td><td>60% / 92%</td></tr></table>''')

# ================= 三、其他肌肉与撞击 =================
page(2, '肩带其他肌肉', '肩袖之外，也要逐块查', f'''
{row(F('5_7', '前锯肌：推墙看翼状'), F('5_8', '背阔肌：像爬梯子一样向后下拉'))}
<table class="tbl"><tr><th style="width:20%">肌肉</th><th>怎么查</th></tr>
<tr><td>斜方肌</td><td>坐位双手举过头，检查者向前推肘，看各部收缩；或<b>抗阻耸肩</b></td></tr>
<tr><td>菱形肌</td><td>双手叉腰，肘向后抗阻推</td></tr>
<tr><td>前锯肌</td><td>伸直双臂推墙，看有无<b>内侧翼状</b></td></tr>
<tr><td>背阔肌</td><td>肩胛平面外展，抗阻向后下拉，摸肌肉收缩</td></tr>
<tr><td>三角肌</td><td>抗阻外展、前屈、后伸，分别测中、前、后部</td></tr></table>''')

page(2, '撞击试验与肱二头肌长头', '把肩袖挤到喙肩弓下面，看会不会痛', f'''
{row(F('5_9', 'Hawkins-Kennedy 试验'), F('5_10', 'Speed 试验'), F('5_11', 'Yergason 试验'))}
<table class="tbl"><tr><th style="width:22%">试验</th><th style="width:50%">做法与阳性</th><th>敏感度 / 特异度</th></tr>
<tr><td>Neer 征</td><td>固定肩胛，在肩胛平面被动上举（伸肘、内旋），把大结节挤向肩峰前下缘；痛为阳性</td><td>68–89% / 49–98%</td></tr>
<tr><td>Hawkins-Kennedy</td><td>前屈 90°、内收 10°，再内旋，把冈上肌腱挤向喙肩韧带和喙突；痛为阳性</td><td>72–92% / 44–78%</td></tr>
<tr><td>Speed</td><td>伸肘、前臂旋后，抗阻前屈；结节间沟痛为阳性</td><td>32% / 75%</td></tr>
<tr><td>Yergason</td><td>屈肘 90° 握手位，抗阻旋后；结节间沟痛为阳性</td><td>43% / 79%</td></tr></table>
<p class="note">Neer 试验：肩峰下注射局麻药后重复 Neer 征，疼痛消失为阳性，现已不常规做。查完还要做上肢神经和血管检查</p>''')

# ================= 四、盂肱关节不稳 =================
page(3, '盂肱关节：靠什么稳住', '平均 24 岁，男性占 82%；向前下方最容易脱出', f'''
{side(row(F('7_1zh', '关节盂正面观与关节囊韧带', '7.1'), cls='v w420'),
      box('图中缩写', 'BT 肱二头肌长头腱；SGHL 盂肱上韧带；MGHL 盂肱中韧带；AIGHL / PIGHL 盂肱下韧带前束 / 后束。') +
      box('骨性', '肱骨头是关节盂的 <b>3–4 倍</b>大；关节盂约后倾 5°、上倾 5°。关节盂骨缺损和 Hill-Sachs 损伤都会缩小接触面。') +
      box('盂唇', '提供关节窝约 <b>50%</b> 的深度。13.5% 的无症状者存在附着变异（如 Buford 复合体）。'))}
<table class="tbl"><tr><th style="width:22%">韧带</th><th>在什么位置起作用</th></tr>
<tr><td>喙肱、盂肱上</td><td>内收、中立旋转位，限制向下移位</td></tr>
<tr><td>盂肱中</td><td>外展 45°、外旋 45° 的中间范围，限制前后移位</td></tr>
<tr><td>盂肱下前束</td><td>外展 90°、极限外旋，限制<b>前下方</b>移位</td></tr>
<tr><td>盂肱下后束</td><td>前屈 90°、内旋，限制向后半脱位</td></tr></table>''')

page(3, '动态稳定：凹面压缩', '韧带管活动末端，中间范围靠肌肉', f'''
<div class="stats"><div class="hot"><b>压缩</b><span>肩袖把肱骨头压进关节窝，抵抗剪切力</span></div><div><b>20%</b><span>三角肌约占肩部肌肉的比例</span></div><div><b>50%</b><span>关节窝深度由盂唇提供</span></div></div>
{two(box('肩袖', '冈上肌、冈下肌、肩胛下肌、小圆肌在韧带还没绷紧的<b>中间活动范围</b>维持稳定；提举时主要靠冈上肌。关节窝越深、压得越紧，越不容易脱出。'),
     box('三角肌', '拉力方向和体积提供额外压缩；在肩胛平面活动时，<b>中部和后部</b>对抗前方不稳贡献多。'))}
{two(box('肩胛周围肌肉', '前锯肌、肩胛提肌、菱形肌、胸小肌、斜方肌摆正肩胛，也就摆正了关节盂。肩胛控制不好，力量直接压到稳定结构上，<span class="red">更容易失效</span>。'),
     box('肱二头肌长头', '起于上盂唇和盂上结节，生物力学研究显示它参与稳定，但临床意义仍有争议。'))}
{box('查之前', '先查<b>颈椎和肩胛胸壁</b>，再做神经血管检查；充分暴露，看三角肌、肩袖萎缩和翼状肩胛。测活动度时<b>固定肩胛</b>，可用手，也可让受检者仰卧借床面固定。')}''')

page(3, '全身松弛与沟槽征', '先判断是不是“天生松”', f'''
{side(row(F('7_2', '向下牵拉上臂，看沟槽征'), cls='v w420'),
      box('沟槽征', '受检者坐位放松，检查者<b>向下牵拉</b>上臂。肩峰下凹陷 <mark>&gt;2 厘米</mark>，提示多向不稳和（或）韧带松弛。两侧都要查。') +
      box('为什么要查', '全身韧带松弛与多向不稳重叠很多，会影响后续是保守还是开刀的选择。'))}
<table class="tbl"><tr><th style="width:62%">Beighton 评分（每项左右各 1 分）</th><th>分值</th></tr>
<tr><td>肘过伸 &gt;10°</td><td>左 1 / 右 1</td></tr>
<tr><td>膝过伸</td><td>左 1 / 右 1</td></tr>
<tr><td>拇指能贴到前臂前面</td><td>左 1 / 右 1</td></tr>
<tr><td>小指掌指关节过伸</td><td>左 1 / 右 1</td></tr>
<tr><td>伸膝弯腰，手掌平贴地面</td><td>1</td></tr></table>
<div class="stats"><div class="hot"><b>&gt;3</b><span>分需警惕韧带松弛参与不稳</span></div><div><b>9</b><span>分为满分</span></div><div><b>2 cm</b><span>沟槽征阳性界值</span></div></div>''')

page(3, '前方不稳：恐惧、复位、突然释放', '仰卧做，借床面固定肩胛', f'''
{row(F('7_3', '前方恐惧试验'), F('7_4', 'Jobe 复位试验'))}
{steps(['<b>恐惧试验</b>：外展 90°、屈肘 90°，在肱骨头后方向前推，同时极限外旋；出现疼痛或<b>恐惧感</b>为阳性', '<b>复位试验</b>：恐惧阳性时，改在肱骨头前方<b>向后推</b>；不稳感消失为阳性', '<b>突然释放</b>：必要时迅速撤掉向后的推力，恐惧感再次出现为阳性'])}
{two(box('负荷移位检查', '手臂完全放松，外展 80–120°、前屈 0–20°、外旋 0–30°，夹在检查者腋下，另一手固定肩胛；轻推肱骨头向前、向后，看相对盂缘的移位。'),
     box('负荷与移位试验', '与上相似，但手臂<b>垂在体侧</b>：一手固定肩胛，一手前后推移肱骨头，记录移位程度。'))}''')

page(3, '后方不稳：Jerk 试验与 Kim 试验', '轴向加压，把肱骨头往后、往下推', f'''
{side(row(F('7_5', '坐位 Jerk 试验'), cls='v w420'),
      box('Jerk 试验', '外展 90°、内旋，沿上臂<b>轴向加压</b>，同时把手臂水平内收横过身体；看有无向后移位、半脱位或诱发疼痛。') +
      box('Kim 试验', '肩胛平面外展 90°，握住前臂上段，轴向加压的同时<b>前屈 45°</b>，形成向后下的力；肩后方疼痛为阳性，提示后下盂唇病变。也可能看到半脱位或脱位。'))}
<p class="note">前方看恐惧与复位，后方看 Jerk 与 Kim，多向看沟槽征与 Beighton 评分</p>
{box('来源与说明', '整理自 Lane、Gobbi 等主编《肌骨体格检查的艺术》（Springer/ISAKOS，2023）第 5、7 章。图片为原书插图，图 7.1 英文标注部分改为中文。读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体检查请在专业人员指导下进行。')}''')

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
