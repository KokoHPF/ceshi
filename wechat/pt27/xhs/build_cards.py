#!/usr/bin/env python3
"""常见肌肉问题的手法处理 ⑪ 体态评估·侧面 —— 图文卡片（1080×1440）。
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


SECS = ['铅垂线', '骨盆前倾与后倾', '膝过伸与膝屈曲', '踝与足弓']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">常见肌肉问题的手法处理<em>⑪</em></span><span class="issue">体态评估·侧面</span></header>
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
  <div class="cv-head"><div class="cv-title">常见肌肉问题的<br>手法处理</div><div class="cv-no"><small>第</small>11<small>期</small></div></div>
  <div class="cv-topic">下肢体态评估　·　侧面观</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('37')}"><img src="{b64('42')}"></div>
  <div class="cv-row3"><img src="{b64('38')}"><img src="{b64('44')}"><img src="{b64('45')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>铅垂线</div><div><b>02</b>骨盆前倾</div><div><b>03</b>骨盆后倾</div>
    <div><b>04</b>膝过伸与膝屈曲</div><div><b>05</b>踝的位置</div><div><b>06</b>高弓足与扁平足</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 约翰逊《下肢软组织疗法》2025 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、铅垂线 =================
page(0, '侧面观：先挂一条铅垂线', '线放在外踝稍前方，看它怎么穿过腿、膝和骨盆', f'''
{row(F('36', '中立体态', '36'), F('37', 'a–d 在照片上叠加铅垂线', '37'))}
{two(box('中立时', '铅垂线从<b>外踝稍前方</b>向上，正好把小腿、膝和骨盆<b>平分</b>。'),
     box('图 1.37', '四个人都不是中立：铅垂线没有平分腿、膝和骨盆，而且<mark>每个人偏的地方都不同</mark>。'))}
{box('新手小技巧', '一开始很难在脑子里“看见”铅垂线，可以拍张侧面照，在照片上<b>直接画线</b>；看多了，自然就能想象出来。')}''')

# ================= 二、骨盆前后倾 =================
page(1, '骨盆前倾：髂前上棘跑到耻骨前面', '腰椎前凸增大，内裤边看起来是斜的', f'''
{row(F('38', 'a 中立　b 骨盆前倾　c 骨盆前倾，注意内裤边的斜度', '38'))}
<table class="tbl"><tr><th style="width:24%">骨盆前倾</th><th></th></tr>
<tr><td>髂前上棘</td><td>位于耻骨<b>前方</b></td></tr>
<tr><td>腰椎</td><td>前凸<b>增大</b></td></tr>
<tr><td>变短</td><td>腰部伸肌、腰大肌、股直肌、髂肌、阔筋膜张肌、缝匠肌</td></tr>
<tr><td>被拉长</td><td>腹直肌、髋伸肌</td></tr></table>''')

page(1, '前倾还是后倾，先自己做一遍', '用身体体会，比背表格更容易懂', f'''
<div class="stats"><div class="hot"><b>前倾</b><span>腰更弯</span></div><div><b>中立</b><span>两点一条竖线</span></div><div class="hot"><b>后倾</b><span>腰变平</span></div></div>
{two(box('自己体会', '站着把肚子往前顶、臀部往后翘，腰部伸展，就是<b>前倾</b>；回到放松位，再夹紧臀部、把腹股沟往前推、腰变平，就是<b>后倾</b>。'),
     box('请对方做一遍', '前倾做不出来、腰弯不下去？可能本来就<mark>已经前倾</mark>。后倾做不出来、腰压不平？可能本来就已经后倾。'))}
{box('骨盆前倾，髋也受影响', '髋臼在股骨头上<b>前移</b>，接触点改变；髋屈曲增加时，内旋肌力矩变大、外旋肌变小，股骨头在髋臼里的位置和受力都可能变，长期可能影响髋的功能。')}
{box('腰也一样', '前倾总伴随<b>腰椎前凸增大</b>：腰后侧软组织受压、椎间盘后部压力增大、小关节负担加重，都可能与<mark>腰痛</mark>有关。前倾和后倾都意味着<b>前后侧肌肉不平衡</b>。')}''')

page(1, '骨盆前倾，骶骨怎么办', '骨盆前倾时骶骨“反点头”，帮脊柱回到垂直', f'''
{row(F('39', 'a 骶骨反点头（骨盆前倾）　b 骶骨点头（骨盆后倾）', '39'))}
{two(box('骶髂关节', '骨盆前倾（红箭头）时，骶骨朝相反方向动（蓝箭头），叫<b>反点头</b>，让脊柱少偏离一点垂直。骶髂关节活动只有 <b>1–3 mm</b>，长期前倾可能让周围韧带持续受力，牵连股二头肌上端和骶结节韧带。'),
     box('腰椎', '腰后侧软组织受压，椎间盘<b>后部</b>压力更大，影响营养交换；小关节压力增加，可能与小关节骨关节炎、椎间盘退变、<mark>腰痛</mark>有关，还可能牵连下肢。'))}
''')

page(1, '骨盆后倾：髂前上棘落到耻骨后面', '腰变平，腹部横纹可能更深', f'''
{row(F('40', 'a 中立　b 骨盆后倾　c 骨盆后倾，腹部横纹加深', '40'))}
<table class="tbl"><tr><th style="width:24%">骨盆后倾</th><th></th></tr>
<tr><td>髂前上棘</td><td>位于耻骨<b>后方</b></td></tr>
<tr><td>腰椎</td><td>前凸<b>减小</b>（腰变平）</td></tr>
<tr><td>变短</td><td>下腹部肌肉、臀大肌</td></tr>
<tr><td>被拉长</td><td>腰部竖脊肌、腰大肌、髂肌、股直肌</td></tr></table>
{box('后果', '骶骨更垂直，尾骨也接近垂直，久坐可能<b>尾骨疼</b>；骶骨被迫<b>点头</b>；腹肌紧张会牵拉前侧筋膜、压低胸廓，影响<b>胸椎伸展</b>。')}''')

# ================= 三、膝 =================
page(2, '膝过伸：小腿落到铅垂线后面', '站立时膝伸直超过 0°', f'''
{row(F('41', 'a 中立　b 膝过伸　c 轻度膝过伸', '41'))}
<div class="stats"><div class="hot"><b>侧面</b><span>小腿在线后方</span></div><div><b>背面</b><span>膝窝饱满</span></div><div><b>正面</b><span>髌骨被压扁</span></div></div>
{two(box('图 1.41c', '看膝前方：髌骨像被<b>压进</b>关节前面。在照片上画条铅垂线，腿会落在线后面。'),
     box('小技巧', '从对方<b>左侧</b>看，却能看到更多右腿的膝窝和小腿，说明<mark>右膝</mark>过伸；反之亦然。'))}''')

page(2, '膝过伸会带来什么', '膝后侧受拉，膝前侧受压', f'''
<table class="tbl"><tr><th style="width:24%">膝过伸</th><th></th></tr>
<tr><td>变短</td><td>股四头肌、比目鱼肌</td></tr>
<tr><td>被拉长</td><td>腓肠肌</td></tr>
<tr><td>髋</td><td>伸展<b>增加</b>，可能骨盆过度前倾</td></tr>
<tr><td>踝</td><td>背屈<b>减少</b></td></tr>
<tr><td>其他</td><td>膝后关节囊被拉长；髌股关节更容易退变</td></tr></table>
<div class="three">
{box('疼痛', '<b>膝窝痛</b>、髌股关节痛。关节过度灵活的人常这样站，膝往往是他们痛得多的关节。')}
{box('走路', '股骨向前倾，胫股前方受压；走得<b>更慢</b>、更费力，影响需要灵活下肢的运动。')}
{box('稳定', '腘肌被拉长，屈膝、内旋小腿的能力下降；伸直末端<b>本体感觉</b>可能变差，觉得膝不稳。')}
</div>
{two(box('女运动员', '膝过伸和<mark>前交叉韧带损伤</mark>正相关，也可能更容易出现膝部劳损。'),
     box('游泳', '一些游泳者有膝过伸，推测与反复打腿拉长交叉韧带有关；对成绩是否有利还不清楚。'))}''')

page(2, '膝屈曲：膝落到铅垂线前面', '多见于年长者和久坐少动的人', f'''
{row(F('42', 'a 中立　b 膝屈曲　c 右腿膝屈曲', '42'))}
<div class="stats"><div class="hot"><b>变短</b><span>腘绳肌、腘肌</span></div><div><b>被拉长</b><span>股四头肌、比目鱼肌</span></div><div><b>髋 / 踝</b><span>屈曲 / 背屈增加</span></div></div>
{box('为什么要当心', '屈膝时侧副韧带松弛，长期屈着膝负重更容易<b>扭伤</b>；股四头肌一直收缩，又累，又牵拉<b>胫骨粗隆</b>。')}
{two(box('单侧膝屈曲', '例如右膝屈曲：常伴<b>左足</b>旋前、左大腿内旋、右侧骨盆下沉、脊柱向右凸、<b>左肩</b>下沉。'),
     box('膝肿时', '膝肿胀会让人看不清是否膝屈曲，要加做主动、被动<mark>屈伸活动度</mark>检查。', 'warn'))}''')

# ================= 四、踝与足弓 =================
page(3, '踝的位置：背屈多了还是少了', '膝过伸常伴背屈减少，膝屈曲常伴背屈增加', f'''
{row(F('43', 'a–c 三个人都是踝背屈减少', '43'))}
{two(box('背屈增加', '多见于屈膝站的人。走路时地面反作用力不能均匀地向上穿过胫骨，可能疼痛、关节<b>提早退变</b>；胫骨前肌可能变短，踝前方支持带受压。'),
     box('背屈减少', '常伴<b>膝过伸</b>，股四头肌变短，膝前方压力增大。图 1.43 三个人都是这样。'))}
{box('同样要测', '踝肿胀也会掩盖真实位置。体态评估之外，再做<b>关节活动度</b>检查：有没有受限，或者反而<mark>过于松弛</mark>。')}''')

page(3, '高弓足：足弓高，着地点少', '跟骨旋后，前足掌压力大', f'''
{row(F('44', 'a 中立足　b 中立足的脚印　c 高弓足　d 高弓足的脚印', '44'))}
{two(box('怎么认', '内侧足弓下空隙<b>比平常大</b>；常见后足内翻、拇趾跖骨下垂、前足内收、<b>爪形趾</b>，前足张开。从背面看，跟骨旋后（足内翻）。'),
     box('软组织', '足弓抬高，两端靠近：<b>足底筋膜</b>和足内在肌变短；有爪形趾时，相应伸趾肌腱也变短。'))}
''')

page(3, '高弓足会带来什么', '足弓高了，缓冲就差', f'''
<table class="tbl"><tr><th style="width:24%">高弓足</th><th></th></tr>
<tr><td>足弓</td><td>比平常<b>高</b></td></tr>
<tr><td>骨的位置</td><td>跟骨<b>旋后</b>，足的其余部分旋前</td></tr>
<tr><td>软组织</td><td>足内在肌、<b>足底筋膜</b>变短；有爪形趾时伸趾肌腱变短</td></tr>
<tr><td>与躯干旋转</td><td>躯干左转，<b>左脚</b>旋后增加、外侧压力更大；右转则右脚</td></tr></table>
<div class="three">
{box('前脚掌', '压力大，跖骨头下可能长<b>痛性胼胝</b>。')}
{box('崴脚', '足跟内倾，<b>崴脚</b>更多；跑者踝伤、骨性损伤和外侧损伤更常见。')}
{box('减震差', '关节锁在旋后位，<b>缓冲</b>变差，小腿受扭转应力；合脚的鞋难找。')}
</div>
{box('在家玩一玩', '蘸湿脚踩在纸上看<b>脚印</b>，就能粗略看出家人朋友的足弓。体态评估一般不这么做，但用来验证观察很有意思。')}''')

page(3, '扁平足：足舟骨掉到费斯线下面', '内侧足弓消失，脚印面积变大', f'''
{row(F('45', 'a、b 中立足及脚印　c、d、e 扁平足', '45'))}
{two(box('费斯线', '从<b>内踝尖</b>到<b>拇趾跖骨底</b>连一条线。中立足的足舟骨在线上；扁平足时足舟骨落到<mark>线下方</mark>。'),
     box('僵硬还是柔软', '站着、不负重都没有足弓：<b>僵硬型</b>；站着没有、坐着或抬脚时有：<b>柔软型</b>。背面看常伴跟骨<b>旋前</b>（足外翻）。'))}
<div class="stats"><div><b>4–6°</b><span>后足外翻：轻度</span></div><div class="hot"><b>6–10°</b><span>中度</span></div><div><b>10–15°</b><span>重度</span></div></div>
''')

page(3, '扁平足会带来什么', '足弓是弹簧，弹簧没了，减震就差', f'''
<table class="tbl"><tr><th style="width:24%">扁平足</th><th></th></tr>
<tr><td>足弓</td><td><b>消失</b></td></tr>
<tr><td>骨的位置</td><td>距骨向内滑过跟骨</td></tr>
<tr><td>软组织</td><td>足底内在肌<b>变弱</b>；足底长肌、韧带、足底筋膜被<b>拉长</b>；胫骨后肌腱变长；过度旋前使<b>腓骨肌变短</b></td></tr>
<tr><td>与躯干旋转</td><td>躯干左转，<b>右脚</b>旋前增加；右转，左脚旋前增加</td></tr></table>
<div class="three">
{box('走路', '胫骨的内旋、外旋跟着距骨走；距骨不到位，整条腿都受影响。步态笨重、震脚，<b>屈膝</b>多。')}
{box('疼痛', '严重时足跟、足弓、踝、足外侧痛，甚至胫骨、腰、髋、膝也痛；<b>胫骨后肌腱</b>疼痛肿胀。')}
{box('脚趾', '柔软型扁平足更易有<b>锤状趾</b>、叠趾，挑鞋困难。')}
</div>
{side(row(F('46', '双脚水肿；也看看右脚第二趾', '46'), cls='v w420'),
     box('别太担心', '针对军人的研究<b>没有</b>发现扁平足受伤更多。') +
     box('其他观察', '侧面再记一遍疤痕、<b>瘀青</b>、水肿等前面没记下的情况。'))}''')

page(None, '本期回顾', '原书章末问题（侧面观部分）', f'''
<ol class="steps">
<li><span>1</span><div>侧面观的铅垂线放在哪里？<br><b>外踝稍前方。</b></div></li>
<li><span>2</span><div>哪些表现提示膝过伸？<br><b>侧面小腿落在铅垂线后方；背面膝窝饱满；正面髌骨朝下、被压扁。</b></div></li>
<li><span>3</span><div>骨盆前倾时，哪些肌肉可能变短？<br><b>腰部伸肌、腰大肌、股直肌、髂肌、阔筋膜张肌、缝匠肌。</b></div></li>
<li><span>4</span><div>扁平足看哪块骨？<br><b>足舟骨是否落到费斯线下方。</b></div></li>
</ol>
{two(box('三面合起来看', '正面、背面、侧面的发现要能<b>互相印证</b>；体态只是线索，还要靠肌肉长度、活动度和功能测试确认。'),
     box('下期预告', '怎么判断有没有效：目标怎么定，疼痛、肌肉长度、活动度和功能怎么测。'))}
{box('来源与说明', '整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（人体运动出版社，2025）第 1 章。插图中的英文标注已原位改为中文，其余未改动；照片多由 Emma Kelly Photography 拍摄。原书受版权保护，本卡片为读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体手法请在专业人员指导下进行。')}''')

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
