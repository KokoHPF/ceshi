#!/usr/bin/env python3
"""肌骨查体⑨ 手麻怎么查：正中、尺、桡神经 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 28、29 章。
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


SECS = ['感觉检查','正中神经','尺神经','桡神经与手的间室']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑨</em></span><span class="issue">手麻怎么查：正中、尺、桡神经</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 28、29 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>9<small>期</small></div></div>
  <div class="cv-topic">手　·　正中、尺、桡神经查体</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('29_5')}"><img src="{b64('29_11')}"></div>
  <div class="cv-row3"><img src="{b64('29_4')}"><img src="{b64('29_3')}"><img src="{b64('29_13')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>感觉地图</div><div><b>02</b>两点辨别觉</div><div><b>03</b>腕管诱发试验</div>
    <div><b>04</b>尺神经爪形手</div><div><b>05</b>桡神经垂腕</div><div><b>06</b>手的间室</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、感觉 =================
page(0, '手麻，先画一张感觉地图', '找每根神经“独占”的区域来查', f'''
<table class="tbl"><tr><th style="width:24%">神经</th><th style="width:36%">独占区（可靠）</th><th>其他要点</th></tr>
<tr><td>正中神经</td><td><b>示指指腹</b></td><td>手掌（除小鱼际）、拇示中指掌侧、环指桡侧半；拇示中环指（桡侧半）远端背侧</td></tr>
<tr><td>尺神经</td><td><b>小指指腹</b></td><td>环指尺侧半；手背尺侧由背侧皮支支配</td></tr>
<tr><td>桡神经浅支</td><td><b>第 1 指蹼背侧</b></td><td>手背桡侧、桡侧 2½ 或 3 指背侧；拇指背侧可有前臂外侧皮神经参与</td></tr></table>
{two(box('手掌麻不麻，很关键', '手掌皮肤由正中神经<b>掌皮支</b>支配，它在腕横纹近端约 5 cm 发出、不经过腕管。所以<b>腕管综合征不影响手掌感觉</b>；手掌也麻，要往更近端找（例如肱二头肌腱膜处卡压）。'),
     box('手背尺侧麻不麻', '尺神经<b>背侧皮支</b>在腕横纹近端约 9 cm 发出。手背尺侧和环小指背侧也麻，病变在它的发出点以上；Guyon 管卡压时这里正常。'))}
{two(box('怎么查轻触觉', '用棉絮或指尖同时轻触两侧指尖，问能不能感到、两侧有没有差别。环指桡侧和尺侧分别查：正中神经损伤时桡侧减退、尺侧正常。'),
     box('别被交通支骗了', '正中与尺神经之间常有交通支（如手掌的 Berrettini 支），环指两侧可能差别不大；直接比较同一只手的<b>小指指腹和示指指腹</b>更可靠。'))}''')

page(0, '两点辨别觉', '量的是“还剩多少感受器”', f'''
{side(row(F('29_3', '圆盘式两点辨别器'), cls='v w420'),
      box('做法', '先查健手，从大间距开始，问受检者感到一个点还是两个点，逐渐缩小间距，再查患手。简便的工具是一枚掰直的回形针。') +
      box('分级（美国手外科学会）', '&lt;6 mm 正常；6–10 mm 尚可；11–15 mm 差；&gt;15 mm 只剩保护性感觉。'))}
<div class="stats"><div class="hot"><b>&lt;6 mm</b><span>正常</span></div><div><b>6–10</b><span>尚可（mm）</span></div><div><b>&gt;15</b><span>仅保护性感觉（mm）</span></div></div>
{box('桡神经恢复期', 'Bertelli 等发现，桡神经损伤恢复过程中，受检者对 2.0 单丝的感觉可能已正常，但对 0.05 单丝仍感觉减退；用不同粗细的 Semmes–Weinstein 单丝可以发现细微差别。')}
<p class="note">正常两点辨别值因人、神经、年龄、性别而异，和健侧对比更有意义</p>''')

# ================= 二、正中神经 =================
page(1, '正中神经：一路上的卡压点', '从上臂到手掌，至少六处', f'''
<table class="tbl"><tr><th style="width:26%">部位</th><th>结构与说明</th></tr>
<tr><td>肱骨远端</td><td>髁上突（少数人有，内上髁近端 5–6 cm，长可达 2 cm）与 Struthers 韧带</td></tr>
<tr><td>肘上</td><td>增厚的肱二头肌腱膜（腱膜综合征）</td></tr>
<tr><td>肘</td><td>旋前圆肌两头之间</td></tr>
<tr><td>前臂近端</td><td>指浅屈肌弓；骨间前神经在其稍近端发出</td></tr>
<tr><td>腕</td><td><b>腕管</b>，多见；出口处发出返支，支配拇短展肌、拇对掌肌、拇短屈肌浅头</td></tr>
<tr><td>掌皮支</td><td>指浅屈肌远端筋膜、掌长肌腱、前臂筋膜、掌皮支自身的通道等</td></tr></table>
{two(box('前四处', '统称<b>旋前圆肌综合征</b>：前臂痛，加上与腕管相似的麻木和感觉减退，可有拇长屈肌和示中指指深屈肌无力。骨间前神经位置深，单独受压少见，可因 Gantzer 肌等异常肌肉、血管畸形、肿物引起。'),
     box('望诊', '先看整体：姿势、步态、手臂摆放、瘢痕、畸形、萎缩。长期正中神经受压常见<b>鱼际萎缩</b>。麻风病人可见结节、色素减退斑和爪形手。'))}''')

page(1, '正中神经的运动检查', '握拳、OK 手势、捏东西', f'''
{side(row(F('29_4', '左手正常；右手骨间前神经麻痹，做不成 OK'), cls='v w420'),
      box('高位损伤：祝福手', '肘部以上损伤时，让受检者握拳：环小指能握紧（指深屈肌由尺神经支配），示中指屈不下去，像“祝福”的手势。') +
      box('OK 手势', '骨间前神经综合征：拇长屈肌和示指指深屈肌无力，拇指指间关节和示指远侧指间关节不能屈。它是<b>纯运动神经</b>，没有感觉症状。'))}
<table class="tbl"><tr><th style="width:28%">情况</th><th>运动表现</th></tr>
<tr><td>旋前圆肌 / 腱膜综合征</td><td>前臂痛 + 类似腕管的麻木；运动无力不常见</td></tr>
<tr><td>骨间前神经综合征</td><td>明显运动无力，无感觉症状</td></tr>
<tr><td>腕管综合征</td><td>只影响鱼际肌：捏力下降，拿小物件困难</td></tr></table>
{box('警惕', '只有<b>鱼际萎缩、没有感觉症状</b>时要小心，可能是运动神经元病。', 'warn')}''')

page(1, '腕管和近端卡压的诱发试验', '压迫或牵拉神经，复现症状', f'''
{row(F('29_5', 'Phalen 试验：屈腕 1 分钟'), F('29_6', '搔抓—塌陷试验'))}
<table class="tbl"><tr><th style="width:26%">试验</th><th>做法与阳性</th></tr>
<tr><td>Durkan</td><td>检查者拇指按压腕管 30 秒，正中神经区域痛、麻</td></tr>
<tr><td>Phalen</td><td>屈腕 1 分钟，症状复现</td></tr>
<tr><td>Tinel</td><td>叩击腕部正中神经出现放射麻感；神经再生时阳性点会逐渐向远端推进</td></tr>
<tr><td>搔抓—塌陷</td><td>受检者上臂内收、前臂中立，抵抗检查者向内旋推两前臂；搔抓腕管表面皮肤后再测，患侧抵抗不住、前臂向腹部倒下为阳性</td></tr></table>
<table class="tbl"><tr><th style="width:26%">近端卡压点</th><th>诱发方法</th></tr>
<tr><td>旋前圆肌</td><td>前臂充分旋后 + 伸肘；或抗阻旋前</td></tr>
<tr><td>肱二头肌腱膜</td><td>前臂旋后位抗阻屈肘；按压腱膜</td></tr>
<tr><td>指浅屈肌弓</td><td>抗阻屈中指</td></tr></table>''')

page(1, '别只盯着腕管', '近端和远端的卡压会互相“放大”', f'''
{two(box('双卡与反向双卡', '近端受压会让远端对压迫更敏感（轴浆运输受影响）；反过来，远端受压也会影响近端神经段。所以正中神经卡压时，要做 <b>Spurling 试验</b>排除颈神经根病，并查相关肌节的反射和肌力。'),
     box('Spurling 试验', '头部轻度后伸并侧屈向患侧，检查者在头顶施加轴向压力；同侧上肢出现放射痛为阳性。'))}
<table class="tbl"><tr><th style="width:34%">做腕管松解之前</th><th>要排除</th></tr>
<tr><td>手掌也麻、前臂痛</td><td>肱二头肌腱膜或旋前圆肌处卡压</td></tr>
<tr><td>只有运动、无感觉症状</td><td>骨间前神经综合征；运动神经元病</td></tr>
<tr><td>颈部症状、反射改变</td><td>颈神经根病</td></tr></table>
<p class="note">本章强调：做腕管松解前，要先排除肱二头肌腱膜或旋前圆肌处的近端卡压</p>
<div class="stats"><div class="hot"><b>30 s</b><span>Durkan 按压时间</span></div><div><b>1 min</b><span>Phalen 屈腕时间</span></div><div><b>5 cm</b><span>掌皮支在腕横纹近端发出</span></div></div>''')

# ================= 三、尺神经 =================
page(2, '尺神经：卡压点和 Guyon 管分区', '肘管多见，腕部看 Guyon 管', f'''
<table class="tbl"><tr><th style="width:26%">部位</th><th>说明</th></tr>
<tr><td>内侧肌间隔</td><td>神经穿过或在肌间隔内的纤维通道中走行时易受压</td></tr>
<tr><td>Struthers 弓</td><td>上臂中下 1/3 内侧，由三头肌内侧头及其腱膜构成；与 Struthers <b>韧带</b>不是一回事</td></tr>
<tr><td>肘管</td><td><b>多见</b>。顶为 Osborne 韧带，底为内侧副韧带和关节囊；屈肘时容积变小、韧带绷紧；滑车上肘肌也可压迫</td></tr>
<tr><td>屈肌总腱膜</td><td>出肘管后穿过此处</td></tr>
<tr><td>Guyon 管</td><td>豌豆骨到钩骨钩之间；原因有反复外伤、良性肿物、<b>钩骨钩骨折</b>、尺动脉瘤、先天束带、掌短肌肥大</td></tr></table>
<table class="tbl"><tr><th style="width:18%">分区 / 分型</th><th style="width:40%">内容</th><th>表现</th></tr>
<tr><td>1 区 / Ⅰ 型</td><td>分叉以近</td><td>感觉 + 运动</td></tr>
<tr><td>2 区 / Ⅱ 型</td><td>深（运动）支，绕钩骨钩</td><td>只有运动：骨间肌、小鱼际、拇收肌等</td></tr>
<tr><td>3 区 / Ⅲ 型</td><td>浅（感觉）支</td><td>只有感觉：小指和环指尺侧半</td></tr></table>''')

page(2, '尺神经损伤：一眼能看出的体征', '爪形手、虎口凹陷、手掌变平', f'''
{row(F('29_8', '尺侧爪形手：环小指掌指关节过伸、指间关节屈曲'))}
{row(F('29_9', '全部骨间肌萎缩'), F('29_10', 'Masse 征：小鱼际和掌骨弓变平'))}
{two(box('尺侧爪形手', '环小指掌指关节过伸、指间关节屈曲：手内在肌失能，外在伸肌和屈肌失去对抗。若损伤在指深屈肌（环小指）分支以上，指深屈肌也瘫痪，爪形反而<b>不明显</b>，称为“尺神经矛盾”。'),
     box('萎缩顺序', '<b>第 1 背侧骨间肌</b>（第 1 指蹼背侧）萎缩常是早期线索；后期所有骨间肌萎缩，小鱼际变平，手掌和掌骨弓失去弧度，即 <b>Masse 征</b>。'))}''')

page(2, '尺神经的感觉与运动检查', 'Froment 征、Wartenberg 征、Jeanne 征', f'''
{side(row(F('29_11', 'Froment 征：夹纸时拇指指间关节屈曲代偿'), cls='v w420'),
      box('Froment 征', '让受检者用拇指和示指侧面夹住纸片对抗牵拉。拇收肌、拇短屈肌深头和第 1 背侧骨间肌无力时，<b>拇长屈肌</b>过度代偿，拇指指间关节屈曲。') +
      box('Jeanne 征', '拇收肌也屈拇指掌指关节；它无力且掌指关节松弛时，拇指掌指关节过伸。'))}
<table class="tbl"><tr><th style="width:28%">检查</th><th>要点</th></tr>
<tr><td>指深屈肌（尺侧半）</td><td>抗阻屈环小指远侧指间关节</td></tr>
<tr><td>骨间肌</td><td>手指外展（背侧骨间肌）、内收（掌侧骨间肌）</td></tr>
<tr><td>Wartenberg 征</td><td>掌侧骨间肌失能，小指固有伸肌无对抗，小指外展</td></tr>
<tr><td>抓握</td><td>指间关节先于掌指关节屈曲，物体被手指“推走”</td></tr>
<tr><td>感觉</td><td>手背尺侧也减退：病变在背侧皮支以上；Guyon 管卡压时小鱼际近腕横纹处感觉可保留</td></tr></table>''')

page(2, '尺神经的诱发试验和陷阱', '有些“尺神经症状”其实来自颈部或胸廓出口', f'''
<table class="tbl"><tr><th style="width:26%">部位</th><th>诱发方法</th></tr>
<tr><td>肘管</td><td>屈肘 + 前臂旋后 + 伸腕维持 <b>1–2 分钟</b>；按压肘管内尺神经；Tinel 征</td></tr>
<tr><td>Guyon 管</td><td>按压管内尺神经复现症状；钩骨钩压痛提示骨折，摸到搏动性包块提示尺动脉瘤</td></tr>
<tr><td>Phalen 试验</td><td>Grundberg 报道 <b>92%</b> 的 Guyon 管综合征 Phalen 试验阳性</td></tr></table>
{two(box('解剖变异', 'Riche–Cannieu 吻合或 Martin–Gruber 吻合，可让尺神经损伤表现得像腕管综合征，反之亦然。'),
     box('更近端的问题', '前臂掌内侧感觉由前臂内侧皮神经（C8、T1）支配，这里减退常提示<b>神经源性胸廓出口综合征</b>。尺神经卡压样表现伴<b>拇短展肌萎缩</b>（主要 T1 支配），提示下颈神经根病。还要排除运动神经元病。', 'warn'))}
<div class="stats"><div class="hot"><b>9 cm</b><span>尺神经背侧皮支在腕横纹近端发出</span></div><div><b>1–2</b><span>分钟，屈肘试验维持时间</span></div><div><b>92%</b><span>Guyon 管综合征 Phalen 阳性率</span></div></div>''')

# ================= 四、桡神经与手的间室 =================
page(3, '桡神经：垂腕要分高低', '骨科创伤中常受伤的神经', f'''
{side(row(F('29_13', 'a 检查者把腕固定在伸直位 b 让受检者伸掌指关节'), cls='v w420'),
      box('为什么要固定腕', '腕伸直时腱固定效应让掌指关节屈曲，伸不了就很明显；腕在中立或屈曲位时，腱固定会把掌指关节带直，掩盖体征。') +
      box('指间关节能伸', '伸指间关节靠手内在肌，所以桡神经或骨间后神经损伤时只是<b>掌指关节</b>伸不了。'))}
<table class="tbl"><tr><th style="width:28%">损伤水平</th><th>表现</th></tr>
<tr><td>高位（肱桡肌、桡侧腕长伸肌分支以上）</td><td>全部伸腕肌失能，<b>垂腕</b>；可见肱桡肌萎缩；上臂外侧、前臂后侧感觉也可减退</td></tr>
<tr><td>桡侧腕长伸肌以下、骨间后神经以上</td><td>主动伸腕时腕偏向桡侧</td></tr>
<tr><td>骨间后神经内侧支</td><td>尺侧腕伸肌、小指伸肌、指总伸肌无力</td></tr>
<tr><td>骨间后神经外侧支</td><td>拇长展肌、拇短伸肌、拇长伸肌、示指伸肌无力；拇指不能“竖大拇指”</td></tr></table>
<p class="note">肱骨干骨折桡神经麻痹可达 12%，多见于中 1/3 骨折和 Holstein–Lewis 骨折</p>''')

page(3, '桡管综合征和 Wartenberg 综合征', '有没有无力，是分水岭', f'''
<table class="tbl"><tr><th style="width:24%"></th><th style="width:38%">桡管综合征</th><th>骨间后神经综合征</th></tr>
<tr><td>运动</td><td>无明显无力</td><td><b>无力是核心</b></td></tr>
<tr><td>疼痛</td><td>外上髁远端约 5 cm</td><td>可有前臂背侧酸痛</td></tr>
<tr><td>诱发</td><td>抗阻伸腕痛；<b>抗阻伸中指</b>痛</td><td>按肌肉逐一测肌力</td></tr></table>
{two(box('桡管在哪', '从肱桡关节延伸到旋后肌远缘。潜在卡压点：肱桡关节前方纤维束、桡侧腕短伸肌内侧近缘、Frohse 弓、Henry 血管束、旋后肌远缘。'),
     box('和网球肘怎么分', '两者都在外上髁附近痛；桡管综合征的痛点在外上髁<b>远端约 5 cm</b>。桡管综合征作为独立疾病仍有争议。'))}
{box('Wartenberg 综合征', '前臂旋前时，桡侧腕长伸肌与肱桡肌交叉，把桡神经浅支夹在中间。Tinel 征在桡骨茎突近端约 <b>9 cm</b>（神经穿出到皮下处）阳性。桡神经浅支在茎突近端约 4.5 cm 发出第 1 分支。')}''')

page(3, '手和手指的间室综合征', '被动活动掌指关节痛，是敏感信号', f'''
{row(F('28_3', '挤压伤后手部肿胀、淤青，呈“内在肌阴性”姿势'))}
{two(box('10 个间室', '4 个背侧骨间肌、3 个掌侧骨间肌、鱼际、小鱼际、拇收肌间室。<b>腕管</b>虽不是肌间室，肿胀或骨折时也会出现急性腕管综合征。手指内神经血管束被 Grayson 韧带和 Cleland 韧带约束，手指过度肿胀也会压迫血管。'),
     box('查体', '手常呈<b>内在肌阴性</b>姿势：掌指关节伸、指间关节屈。间室硬、按不下去，皮纹因水肿消失。<b>被动活动受累内在肌对应的掌指关节</b>引起疼痛，是手部敏感的体征。查脉搏、指端充盈时间和感觉。'))}
<table class="tbl"><tr><th style="width:30%">原因</th><th>举例</th></tr>
<tr><td>内容物增加</td><td>血管损伤、缺血再灌注、骨折脱位、挤压伤、电烧伤、蛇咬伤</td></tr>
<tr><td>间室变小</td><td>过紧的石膏或敷料、环形烧伤、手指上的止血带忘了取、长时间固定姿势</td></tr></table>
<p class="note">月骨周围脱位等高能量损伤，要查有无急性腕管综合征；间室压与舒张压之差在 30 mmHg 以内，提示需要减压</p>''')

page(None, '本期小结', '把试验放回到问题里', f'''
<table class="tbl"><tr><th style="width:28%">想查</th><th>首选</th></tr>
<tr><td>是哪根神经</td><td>示指、小指指腹，第 1 指蹼背侧；两点辨别觉</td></tr>
<tr><td>腕管综合征</td><td>Durkan、Phalen、Tinel、搔抓—塌陷；手掌感觉应正常</td></tr>
<tr><td>正中神经近端</td><td>抗阻旋前、旋后位抗阻屈肘、抗阻屈中指；OK 手势</td></tr>
<tr><td>尺神经</td><td>第 1 背侧骨间肌、Froment、Wartenberg；屈肘试验；钩骨钩压痛</td></tr>
<tr><td>桡神经</td><td>固定腕伸直位查掌指关节伸展；抗阻伸中指；Tinel 征</td></tr>
<tr><td>手的间室</td><td>被动活动掌指关节痛、间室张力、皮纹消失</td></tr></table>
{two(box('三个提醒', '手掌也麻，不像单纯腕管；只有萎缩没有麻木，警惕运动神经元病；神经卡压一定要查颈部。', 'warn'),
     box('来源与说明', '整理自 Lane、Gobbi 等主编《肌骨体格检查的艺术》（Springer/ISAKOS，2023）第 28、29 章，图片为原书插图。读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体检查请在专业人员指导下进行。'))}''')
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
