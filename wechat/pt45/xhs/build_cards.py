#!/usr/bin/env python3
"""肌骨查体⑰ 踝扭伤、下胫腓与跟腱 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 56–59 章。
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


SECS = ['踝足解剖','下胫腓联合','外侧不稳','跟腱']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑰</em></span><span class="issue">踝扭伤、下胫腓与跟腱</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 56–59 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>17<small>期</small></div></div>
  <div class="cv-topic">踝　·　扭伤、下胫腓与跟腱</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('58_4')}"><img src="{b64('58_5')}"></div>
  <div class="cv-row3"><img src="{b64('58_9')}"><img src="{b64('59_3')}"><img src="{b64('59_1')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>踝足解剖</div><div><b>02</b>下胫腓联合</div><div><b>03</b>渥太华规则</div>
    <div><b>04</b>前抽屉与倾斜</div><div><b>05</b>跟腱断裂</div><div><b>06</b>跟腱病</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、解剖 =================
page(0, '踝：一个“榫卯”结构', '距骨前宽后窄，跖屈时更松', f'''
<div class="stats"><div><b>1/6</b><span>腓骨承担的负重</span></div><div><b>20–30°</b><span>踝穴相对膝外旋</span></div><div class="hot"><b>26 块</b><span>骨构成踝足</span></div></div>
{two(box('踝穴', '胫骨、腓骨围成“榫眼”，卡住距骨顶。距骨顶<b>前宽后窄</b>：背伸时卡得紧，腓骨向外滑；跖屈时松，稳定主要靠韧带，这也是多数韧带伤发生在跖屈位的原因。'),
     box('关节面匹配', '踝关节面高度吻合，把负重均匀分散。下胫腓增宽或关节内骨折会让局部压力升高，日后易发展为关节炎；外伤后下胫腓持续增宽者结果更差。'))}
<table class="tbl"><tr><th style="width:20%">结构</th><th>要点</th></tr>
<tr><td>内侧</td><td>三角韧带浅层（到距、舟、跟骨）和深层（内踝到距骨体内侧）；深层对稳定贡献大，还给距骨供血</td></tr>
<tr><td>外侧</td><td>距腓前韧带、跟腓韧带、距腓后韧带</td></tr>
<tr><td>距骨</td><td>大部分被软骨覆盖、无肌肉附着，血供弱；骨折脱位可致缺血性病变、不愈合</td></tr>
<tr><td>跟骨</td><td>血供丰富，多块骨折也少见缺血；内侧载距突是弹簧韧带起点</td></tr>
<tr><td>距后三角骨</td><td>部分人存在，在拇长屈肌腱外侧深面；舞者充分跖屈时易受刺激而痛</td></tr></table>''')

page(0, '后足、中足、前足和足弓', '把足想成一个三脚架', f'''
{two(box('后足', '距下关节有前、中、后三个关节面，并非单轴，而像螺旋：外翻时跟骨后移，内翻时前移；轴线与地面约成 41°。距舟与距下联动：距舟固定后距下几乎不能动；距下固定后距舟活动丢约 <b>75%</b>。弹簧韧带是纵弓主要支撑，长足底韧带辅助。'),
     box('中足与前足', '中足活动小，骰骨与第 4、5 跖骨间活动较大，让外侧柱有弹性。中足主要稳定结构是 <b>Lisfranc 韧带</b>（内侧楔骨到第 2 跖骨基底）。站立时第 1 跖骨承重约 <b>40%</b>，其余 60% 由小跖骨头分担。'))}
{box('三脚架模型', '足跟、第 1 跖骨头、第 5 跖骨头三点平衡。第 1 跖楔关节不稳、下沉时内侧失去支撑，后足塌向外翻，形成“前足驱动的后足外翻”（扁平足）；第 1 跖骨过度跖屈则可致后足内翻、高弓内翻足。')}
<div class="stats"><div class="hot"><b>±4°</b><span>负重侧位距骨-第 1 跖骨角</span></div><div><b>2 块</b><span>籽骨，切忌两块都切除</span></div><div><b>第 1 列</b><span>不稳与拇外翻、跖痛相关</span></div></div>
<p class="note">足底筋膜起于跟骨结节、止于前足，支撑纵弓；足跟脂肪垫呈螺旋纤维分隔，负责缓冲，跟骨骨折是其损伤的主要危险因素</p>''')

# ================= 二、下胫腓联合 =================
page(1, '下胫腓联合：动得少，影响大', '高位踝扭伤常被漏诊', f'''
<table class="tbl"><tr><th style="width:36%">韧带</th><th style="width:16%">贡献</th><th>特点</th></tr>
<tr><td>下胫腓前韧带（AITFL）</td><td>35%</td><td>四条中较弱，外旋时先受力；约 20% 在关节内</td></tr>
<tr><td>下胫腓横韧带</td><td>33%</td><td>像“盂唇”加深胫骨后缘</td></tr>
<tr><td>骨间韧带</td><td>22%</td><td>向上延续为骨间膜</td></tr>
<tr><td>下胫腓后韧带</td><td>9%</td><td>粗壮，常撕脱后踝而非自身断裂</td></tr></table>
<div class="stats"><div class="hot"><b>1 mm</b><span>距骨外移，接触面积减少 42%</span></div><div><b>≤24%</b><span>踝扭伤合并下胫腓伤</span></div><div><b>40%</b><span>伤后 6 个月仍不稳</span></div></div>
{two(box('怎么伤', '<b>背伸 + 足外旋 + 旋前</b>：插地的足外旋时身体内转，或倒地时足跟外侧受撞。腓骨外旋后移，依次撕裂前韧带、深层三角韧带、骨间韧带、后韧带。外力越大，损伤向上延伸越高，可致 Maisonneuve 骨折（腓骨近端）。'),
     box('提示信号', '听到“啪”声，负重困难，蹬地期痛，胫腓骨远端之间前方痛和后内侧痛；压痛沿小腿前外侧<b>向上延伸越高，损伤越重</b>。背伸末端空虚或痛。'))}''')

page(1, '下胫腓怎么查', '敏感度低，阳性时价值高', f'''
{row(F('58_7', '外旋试验：屈膝 90°，踝锁在中立位，握足外旋'), F('58_9', '挤压试验：在小腿中段挤压胫腓骨'))}
<table class="tbl"><tr><th style="width:24%">试验</th><th style="width:46%">做法</th><th>数据 / 解读</th></tr>
<tr><td>挤压试验</td><td>小腿中段挤压胫腓骨，远端被撑开</td><td>踝部痛为阳性；敏感度 30%，特异度 88–93.5%</td></tr>
<tr><td>外旋试验</td><td>屈膝 90°，踝中立，足外旋</td><td>下胫腓处痛；敏感度 20%，特异度 84.8%，阳性者恢复更慢</td></tr>
<tr><td>Frick 试验</td><td>屈膝 90°，强力背伸 + 外旋（可负重做）</td><td>敏感度 30–71%，特异度 85%</td></tr>
<tr><td>Cotton 试验</td><td>在踝穴内把距骨由内向外推</td><td>移动增加或痛，提示下胫腓或三角韧带伤</td></tr>
<tr><td>腓骨平移</td><td>前后推动腓骨</td><td>比健侧松、痛为阳性</td></tr>
<tr><td>贴扎跳跃</td><td>踝上方多层胶布固定后站、走、提踵、跳</td><td>贴扎后疼痛减轻为阳性</td></tr></table>
<p class="note">分级：Ⅰ 度前韧带轻度扭伤、无不稳；Ⅱ 度前韧带断裂 + 骨间韧带部分撕裂；Ⅲ 度全部断裂、明显不稳。X 线距平台 1 cm 处胫腓间隙应 ≤6 mm，但不增宽也不能排除</p>''')

page(1, 'Kleiger 和外翻应力：查三角韧带', '内侧伤比想象中多', f'''
{side(row(F('58_8', 'Kleiger 试验 a–c：一手从后方稳住小腿（别挤压胫腓），另一手充分背伸后外旋足 d、e 上面观：外旋和过度背伸'), cls='v w420'),
      box('Kleiger 试验', '坐位屈膝约 90°，踝放松。下胫腓前韧带处痛提示下胫腓扭伤；距骨离开内踝提示三角韧带撕裂；内外侧都痛也算阳性，疼痛可向上放射。对腓骨骨折也敏感。') +
      box('外翻应力试验', '坐位屈膝 90°，一手稳住外踝上方，一手托跟骨内下方使后足外翻。三角韧带处痛、外翻增大为阳性。在<b>背伸</b>位重复查后部，<b>跖屈</b>位查前部。'))}
{box('内侧不稳的样子', '约 <b>20%</b> 慢性外侧不稳合并三角韧带伤。负重时患侧不对称扁平外翻；不平路面向内“打软”；内侧沟、三角韧带、弹簧韧带压痛；常与胫后肌腱功能不全并存。')}''')

# ================= 三、外侧不稳 =================
page(2, '踝扭伤：先排骨折再细查', '急性期肿痛，查得不准', f'''
<div class="stats"><div class="hot"><b>66%</b><span>外侧扭伤累及距腓前韧带</span></div><div><b>20%</b><span>累及跟腓韧带</span></div><div><b>~40%</b><span>可能发展为慢性不稳或慢性痛</span></div></div>
{box('渥太华踝关节规则', '以下任一项阳性就拍片：①腓骨远端 6 cm 后缘或外踝尖压痛 ②胫骨远端 6 cm 后缘或内踝尖压痛 ③足舟骨压痛（注意背侧中央近端的“N 点”） ④第 5 跖骨基底压痛；另外伤后和就地都<b>走不了 4 步</b>也要拍。排除骨折敏感度接近全部，阴性时假阴性 &lt;2%。肿得摸不清时直接拍片。')}
{two(box('延迟查体', '伤后 <b>4–5 天</b>再查，肿痛减轻，诊断外侧韧带断裂敏感度 96%、特异度 84%，被视为“金标准”。有血肿 + 局部压痛 + 应力试验阳性，基本可判断有（部分）断裂。'),
     box('压痛会误导', '外侧韧带断裂者约 40% 内踝也压痛，约 60% 下胫腓前韧带处压痛（多为前关节囊撕裂）。所以急性期压痛部位不够特异。要摸全腓骨全长和第 5 跖骨基底。'))}
<p class="note">怀疑 Maisonneuve 骨折（腓骨近端痛、内侧肿痛但无骨折、单纯内踝骨折）时，拍小腿全长片</p>''')

page(2, '前抽屉和“吸吮征”', '查距腓前韧带', f'''
{row(F('58_3', '踝跖屈 10–15°，左手稳住胫骨远端'), F('58_4', '把跟骨向前拉，感受松弛或半脱位'), F('58_5', '距骨前移造成负压，外侧皮肤凹陷（圈）'))}
<table class="tbl"><tr><th style="width:18%">分级</th><th>表现</th></tr>
<tr><td>0 / 1 / 2</td><td>活动减少 / 正常 / 轻度增加：视为阴性</td></tr>
<tr><td>3 / 4</td><td>中度 / 重度松弛：阳性</td></tr></table>
{two(box('要点', '仰卧或坐位小腿垂在床边均可。和健侧比。延迟查体时敏感度 84%、特异度 96%（另有报道 96% / 86%）。三角韧带完好时可能出现<b>假阴性</b>：28% 的距腓前韧带断裂、38% 合并跟腓韧带断裂被漏掉。'),
     box('前外侧抽屉', '跖屈 10–15° 拉紧韧带，示指、中指在跟骨后方向前推，掌心托足底；<b>允许足内旋</b>（放松内侧韧带），拇指放在距骨顶外侧和外踝前方，摸台阶感。准确度更高。'))}''')

page(2, '距骨倾斜和慢性不稳', '分清“功能性”和“结构性”', f'''
{row(F('58_6', 'a 距骨倾斜：把距骨向内收（1）和外展（2）方向倾斜 b 侧面观'))}
{two(box('距骨倾斜（查跟腓韧带）', '仰卧或侧卧，屈膝放松腓肠肌，左右倾斜距骨。终点不坚实、比健侧多 <b>&gt;5°</b>、有痛或弹响为阳性；正常倾斜 0–23°，个体差异大。敏感度约 52%；急性期常因肿痛做不了。'),
     box('反向前外抽屉', '屈膝、足跟压在床上，踝跖屈 10–15° 并允许内旋；手指放距骨顶外侧，另一手掌根把<b>胫骨向后推</b>。减少检查者手部相对移动带来的错觉，敏感度、特异度都 &gt;85%，适合慢性伤。'))}
<table class="tbl"><tr><th style="width:24%">类型</th><th>含义</th></tr>
<tr><td>功能性不稳</td><td>主观反复扭伤、无力，与神经肌肉控制、本体感觉、肌力不足有关</td></tr>
<tr><td>结构性不稳</td><td>查体可查出的韧带松弛</td></tr>
<tr><td>微不稳</td><td>距腓前韧带上束部分撕裂，可解释扭伤后残留痛</td></tr>
<tr><td>旋转不稳</td><td>距骨在踝穴内异常内旋、前移，日久可累及三角韧带前部</td></tr></table>
<p class="note">还要看后足内翻、高弓、腓骨肌力量、背伸角度；可做 Romberg 试验查本体感觉。约 20% 的踝扭伤发展为慢性不稳</p>''')

# ================= 四、跟腱 =================
page(3, '跟腱：一根会“拧麻花”的肌腱', '伸长超过 4% 开始受损', f'''
{side(row(F('59_1', '跟腱从腓肠肌到跟骨的约 90° 螺旋扭转'), cls='v w300'),
      box('数字', '平均长 <b>15 cm</b>（11–26 cm），宽处约 6.8 cm，窄处约 1.8 cm。纤维束从肌腱连接处到跟骨止点外旋约 90°，受力时各束相对滑动，粗细不大却很强。') +
      box('伸长与损伤', '运动中伸长可达 <b>3%</b>，储存再释放能量；超过 <b>4%</b> 出现微观损伤，超过 <b>8%</b> 出现宏观损伤，有断裂风险。'))}
<div class="stats"><div class="hot"><b>23–47</b><span>男性每 10 万人年断裂</span></div><div><b>8–12</b><span>女性每 10 万人年</span></div><div><b>7–9%</b><span>业余跑者跟腱病发生率</span></div></div>
{two(box('危险因素', '中年男性“周末运动员”；足过度旋前，前后足内外翻差异大，小腿肌力弱，超重，糖尿病，慢性肾衰，高龄。外在因素：跑量过大、不平路面、喹诺酮类抗菌药、他汀、类固醇药物。'),
     box('病史要点', '受伤时常是“新”活动（如临时的足球赛）。之前有无跟腱痛、肿胀、功能下降，既往断裂，基础病。糖尿病者可能在数月间歇肿胀后才出现淤青和功能障碍。'))}''')

page(3, '跟腱断裂：三个简单检查', '听到“啪”一声，先按断裂处理', f'''
{row(F('59_2', '急性断裂可看到、摸到的凹陷'), F('59_3', '捏小腿试验：足被动跖屈为阴性'), F('59_4', 'Matles 试验：患侧比健侧更背伸为阳性'))}
<div class="stats"><div class="hot"><b>2–6 cm</b><span>常见断裂位置（距止点）</span></div><div><b>25%</b><span>因延误或误诊未及时处理</span></div><div><b>单足提踵</b><span>断裂侧做不到</span></div></div>
{two(box('Thompson（捏小腿）', '俯卧，双足伸出床外，依次在比目鱼肌水平捏两侧小腿。跟腱完好时足被动<b>跖屈</b>；不动或明显弱于对侧，提示断裂。'),
     box('Matles（静息位）', '俯卧伸膝，足伸出床外，让受检者两侧同时屈膝 90°，观察足的位置。断裂侧足<b>更背伸</b>（下垂角度更小）为阳性。'))}
{box('别被“还能踮脚”骗了', '非负重时仍可能主动跖屈：胫后肌、趾长屈肌、拇长屈肌、腓骨长短肌都能代偿。可能还能走，但不能蹬地、不能单足提踵。伤后较晚检查时局部肿胀、血肿会让凹陷摸不清。', 'warn')}''')

page(3, '跟腱静息角和影像', '量化跟腱有没有被拉长', f'''
{row(F('59_5', '跟腱静息角（ATRA）：以外踝尖为中心，腓骨长轴与第 5 跖骨头连线的夹角'), F('59_10', '超声：急性断裂后的肌腱间隙（+ 标记两断端）'))}
{two(box('ATRA 怎么量', '俯卧，屈膝 90°，量角器一臂沿腓骨中线，另一臂指向第 5 跖骨头。和健侧比，<b>角度越大</b>，说明肌腱越长或不连续。可用于随访。'),
     box('什么时候要影像', '病史加查体通常足以诊断。外伤经过与典型表现不符时用<b>超声</b>（便宜、可动态看、依赖检查者）；MRI 分辨率高、对炎症敏感，但贵、不能动态。怀疑 Haglund 畸形或骨折时拍 X 线。'))}
<p class="note">随访可用跟腱断裂专用评分 ATRS（10 题，满分 100）；跟腱病常用 VISA-A 问卷（8 题，0–100 分）</p>''')

page(3, '跟腱病：中段还是止点', '按压痛随背伸减轻是线索', f'''
{row(F('59_6', '疼痛部位：左为中段跟腱病，右为止点跟腱病'), F('59_7', '皇家伦敦试验：背伸后同一点压痛减轻为阳性'))}
<div class="stats"><div class="hot"><b>55–65%</b><span>中段型，距止点 2–6 cm</span></div><div><b>20–25%</b><span>止点型</span></div><div><b>1–6 月</b><span>各阶段之间的大致间隔</span></div></div>
{two(box('病程', '早期只在大运动量后痛；之后运动中和轻活动后也痛；慢性期休息也痛。常伴<b>晨僵</b>，与疼痛程度相关。查体可见压痛、肿胀、发红、摩擦感、局部增粗和结节（慢性期多见）。'),
     box('两个试验', '<b>疼痛弧征</b>：俯卧伸膝，足伸出床外，充分跖屈再背伸，看肿胀是否随肌腱移动，移动为阳性。<b>皇家伦敦试验</b>：先找到压痛重的点，充分背伸后再压同一点，痛减轻为阳性，特异性好。'))}
<p class="note">止点型常合并跟骨后滑囊炎和 Haglund 畸形（跟骨后上方骨性突起）</p>''')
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
