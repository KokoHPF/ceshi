#!/usr/bin/env python3
"""肌骨查体⑱ 踝撞击、应力损伤与小腿痛 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 60–62 章。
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


SECS = ['踝撞击','应力损伤','小腿与踝常见伤']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑱</em></span><span class="issue">踝撞击、应力损伤与小腿痛</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 60–62 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>18<small>期</small></div></div>
  <div class="cv-topic">踝　·　撞击、应力损伤与小腿痛</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('60_10')}"><img src="{b64('61_4')}"><img src="{b64('62_1')}"></div>
  <div class="cv-row3"><img src="{b64('60_9')}"><img src="{b64('62_2')}"><img src="{b64('62_7')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>撞击的分区</div><div><b>02</b>前、后方撞击</div><div><b>03</b>应力骨折</div>
    <div><b>04</b>力线与肌腱</div><div><b>05</b>小腿肌肉伤</div><div><b>06</b>扭伤补充</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、撞击 =================
page(0, '踝撞击：先分区再看性质', '前内、后外多为骨性', f'''
{side(row(F('60_1', '距骨轴指向第 1 趾蹼，跟骨轴指向第 4 趾蹼（Talar axis 距骨轴，Calcaneal axis 跟骨轴）'), cls='v w300'),
      box('为什么这样分', '距骨轴对第 1 趾蹼，跟骨轴对第 4 趾蹼。<b>背伸</b>时距骨颈撞胫骨前唇，骨性撞击在<b>前内</b>；<b>跖屈</b>时跟骨与胫骨后唇相碰，骨性撞击在<b>后外</b>。前外和后内多为软组织问题。') +
      box('结果都一样', '到后来都是肿胀、僵硬、疼痛和功能下降。约 1/3 慢性踝不稳者合并撞击；7–11% 的人有距后三角骨。'))}
<table class="tbl"><tr><th style="width:16%">分区</th><th style="width:16%">性质</th><th>常见原因</th></tr>
<tr><td>前内</td><td>骨性</td><td>反复内翻扭伤，胫骨前内缘、内踝前方、距骨颈骨刺</td></tr>
<tr><td>前外</td><td>软组织</td><td>滑膜炎、瘢痕带，下胫腓前韧带远侧束（Bassett 韧带）肥厚</td></tr>
<tr><td>后外</td><td>骨性</td><td>距后三角骨或 Stieda 突（拉长的距骨后外侧结节）被夹</td></tr>
<tr><td>后内</td><td>软组织</td><td>拇长屈肌腱鞘炎、腱病</td></tr></table>
''')

page(0, '前方撞击怎么查', '背伸末端痛，蹲、爬坡加重', f'''
{row(F('60_6', '触诊：a 前外侧 b 下胫腓处 c 前内侧关节线'), F('60_7', '撞击征：a 屈膝、踝自然跖屈，按压前外侧沟 b 保持按压，被动背伸'))}
{two(box('前内侧撞击', '前内侧关节线痛，走跑、急停变向时加重；内侧弹响，背伸受限且痛。查体可见前内侧肿胀、三角韧带前部压痛，常能<b>摸到骨刺</b>（踝轻度跖屈时更易摸）。'),
     box('前外侧撞击', '前方痛，常有较久以前的内翻扭伤史。距骨顶前外侧和下胫腓前韧带处<b>点状压痛</b>，外翻、背伸时加重；踝通常稳定。跖屈位按压前外侧沟可复现症状。'))}
{box('Molloy 撞击征', '踝跖屈，拇指压前外侧沟（单按可能就痛，但不特异）；松开后背伸，再在跖屈位重新按压，并保持按压把踝推到充分背伸。疼痛出现或<b>加重</b>为阳性：肥厚滑膜被挤进距骨颈与胫骨之间。也可让受检者单腿下蹲，负重背伸复现疼痛。')}
<p class="note">足球运动员多见；症状久了背伸受限，形成“僵硬—功能下降”的恶性循环</p>''')

page(0, '后方撞击：外侧是骨，内侧是腱', '下楼、穿高跟鞋、下坡加重', f'''
{row(F('60_10', '被动强力跖屈：屈膝 90°，反复快速推到跖屈末端，可加轻度内外旋'), F('60_11', '拇长屈肌：踝跖屈时屈伸拇趾，触摸后内侧'))}
<table class="tbl"><tr><th style="width:18%"></th><th style="width:41%">后外侧骨性撞击</th><th>拇长屈肌腱鞘炎（后内）</th></tr>
<tr><td>压痛</td><td>外踝后方、腓骨肌腱后</td><td>内踝后方沿拇长屈肌腱走行</td></tr>
<tr><td>诱发</td><td>踝跖屈痛；被动强力跖屈阳性。在腓骨肌腱与跟腱之间摸距骨后外侧突</td><td>拇趾屈伸或<b>抗阻背伸拇趾</b>时痛、弹响（“扳机趾”）；强力跖屈常不痛</td></tr>
<tr><td>易混淆</td><td>腓骨肌腱炎</td><td>胫后肌腱鞘炎、跟腱病</td></tr></table>
<p class="note">芭蕾舞者常见：后方撞击外科处理者中 61% 是舞者。强力跖屈阴性基本可排除后方撞击；阳性时可在腓骨肌腱后方注射 0.5 mL 局麻药，疼痛消失即可确认。X 线有三角骨不等于它就是病因</p>''')

page(0, '撞击的影像和外侧撞击', '普通片容易漏前内侧骨刺', f'''
{row(F('60_13', '同一人负重片：左为常规侧位，右为后方撞击位，距骨后突（白箭头）更清楚，小黑箭头示软骨结合'))}
{two(box('前方', '负重正侧位和踝穴位先拍；背伸负重侧位（plié 位）显示前方撞击。前内侧骨刺在常规片上可能漏掉，<b>超过 7 mm</b> 的也会漏，可加拍前内侧斜位。MR 关节造影对有症状的前外侧撞击敏感度约 96%。'),
     box('后方', '常规侧位可见三角骨或 Stieda 突。后方撞击位（外旋 25°）把敏感度从 17% 提到 35%。CT 看细小撕脱和骨面不平，MRI 看拇长屈肌腱鞘炎、低位肌腹、滑膜炎和骨髓水肿。'))}
<table class="tbl"><tr><th style="width:30%">外侧撞击来源</th><th>要点</th></tr>
<tr><td>半月板样损害</td><td>外踝与距骨肩之间的软组织卡压，足球运动员多见</td></tr>
<tr><td>距骨外侧突骨折</td><td>“滑雪板者骨折”，常被当成扭伤，CT 更易发现</td></tr>
<tr><td>腓下副骨、撕脱骨折</td><td>原本无症状的副骨受伤后松动；跟腓韧带止点撕脱</td></tr>
<tr><td>距骨前外侧副关节面</td><td>约 10.2% 存在；超重的青春期男孩多见，表现为僵硬扁平足</td></tr></table>''')

# ================= 二、应力损伤 =================
page(1, '应力骨折：一次次“小伤”累积', '训练量突然增加是线索', f'''
{side(row(F('61_1', '22 岁长跑女性腓骨应力骨折：a 初始 b 减少活动后正常愈合（箭头）'), cls='v w420'),
      box('机制一：负荷过多', '骨代谢正常，但反复次大负荷使骨由弹性变形到塑性变形、微骨折；修复跟不上，微损伤累积成骨折。多见于运动员和新兵。') +
      box('机制二：骨本身不足', '负荷正常，但能量摄入不足、骨重建下降，如女运动员三联征。月经紊乱、节食、骨密度低、肌无力、下肢不等长都是危险因素。'))}
<div class="stats"><div><b>1%</b><span>运动员总体发生率</span></div><div class="hot"><b>15%</b><span>越野、长跑者可达</span></div><div><b>25–46%</b><span>发生在胫骨</span></div></div>
{two(box('病程', '起初只在运动时痛，逐渐发展为休息也痛。病史中常有<b>近期训练量或强度增加</b>。'),
     box('肌腱也会“累”', '慢性肌腱问题占跑步损伤约 30%，网球运动者患病率近 40%。踝周常见胫后肌腱、腓骨肌腱、跟腱。危险因素还有糖尿病、肥胖、吸烟、炎性附着点病。'))}''')

page(1, '先看力线：扁平外翻还是高弓内翻', '赤足站、走，两侧都露出来', f'''
{row(F('61_2', '扁平足伴内侧肿胀，胫后肌腱受累'), F('61_3', '轻度高弓内翻伴慢性外侧不稳（箭头示足跟内翻）'), F('61_4', '“躲猫猫”足跟征：正面能看到足跟内侧（箭头）'))}
<table class="tbl"><tr><th style="width:22%">力线</th><th>易发生的问题</th></tr>
<tr><td>扁平外翻</td><td>跟腱、胫后肌腱过载，胫骨内侧应力综合征，腓骨应力骨折，距舟关节过载</td></tr>
<tr><td>高弓内翻</td><td>腓骨肌腱撕裂，慢性外侧不稳，内踝和胫骨应力骨折，舟骨应力骨折</td></tr></table>
{two(box('怎么看', '正常后足中立或轻度内翻。从后面看足跟内外翻；轻度内翻从后面不易看出，<b>正面</b>看能见到足跟内侧的“躲猫猫征”更敏感。Coleman 木块试验区分前足驱动还是后足驱动。'),
     box('别漏了', '查踝和距下活动度：背伸减少增加慢性不稳和腱病风险，可用 Silfverskiöld 试验查马蹄足；距下活动差则缓冲能力下降。查血管和神经，区分神经肌肉性和特发性高弓。'))}''')

page(1, '腓骨肌腱、胫后肌腱和舟骨', '压痛点要摸准', f'''
{side(row(F('61_5', '抗阻外翻时腓骨肌腱向前滑脱'), cls='v w300'),
      box('腓骨肌腱', '腱病、腱鞘炎、半脱位或脱位、撕裂，表现相似。在外踝周围找肿胀、压痛和不稳；让受检者主动跖屈并<b>抗阻外翻</b>，常能复现弹响或滑脱。') +
      box('胫后肌腱', '足内侧和踝内侧痛，压痛在内踝周围及远端沿肌腱。力线异常、过度旋前和肌力不平衡易致其过载。'))}
<div class="stats"><div class="hot"><b>25%</b><span>高水平运动员应力骨折在舟骨</span></div><div><b>近背侧</b><span>舟骨压痛常在此</span></div><div><b>单腿跳</b><span>舟骨应力骨折时痛</span></div></div>
{two(box('舟骨应力骨折', '短跑、篮球等爆发跳跃、急转的项目多见。中足或内侧纵弓模糊痛，负重加重，起初只在活动开始时痛。踮脚站和单腿跳时痛，可伴距下或踝背伸受限。'),
     box('胫骨痛：广还是点', '“胫骨疼”（胫骨内侧应力综合征）压痛<b>范围大</b>，沿胫骨和胫骨后肌；应力骨折压痛<b>局限</b>在一点。慢性外侧松弛与腓骨肌腱伤相关，记得查前抽屉和距骨倾斜。'))}''')

# ================= 三、小腿与踝常见伤 =================
page(2, '小腿痛：别只想到拉伤', '双侧痛更要扩大鉴别范围', f'''
{side(row(F('62_1', '比目鱼肌轮廓正常（双侧提踵）'), cls='v w300'),
      box('小腿三头肌', '腓肠肌跨膝和踝两个关节，快肌纤维多，负责爆发力；比目鱼肌只跨踝，慢肌纤维多，是姿势肌。跟腱纤维主要来自比目鱼肌。跖肌只贡献约 <b>0.7%</b> 的跖屈力量。') +
      box('深层', '腘肌、趾长屈肌、拇长屈肌、胫后肌。受伤时可有足底感觉下降、趾屈和内翻无力、胫后动脉搏动减弱。'))}
<table class="tbl"><tr><th style="width:20%">来源</th><th>例子</th></tr>
<tr><td>肌骨</td><td>胫骨疼、胫腓骨应力骨折、腓肠肌或比目鱼肌拉伤、腱病、骨膜炎、髋膝骨关节炎</td></tr>
<tr><td>血管</td><td>间歇性跛行、血管炎、深静脉血栓、腘动脉瘤、血栓性静脉炎</td></tr>
<tr><td>神经</td><td>腰椎管狭窄、腰椎间盘突出、周围神经病</td></tr>
<tr><td>其他</td><td>蜂窝织炎等感染、水肿、肿瘤、纤维肌痛</td></tr></table>
<p class="note">跑者的小腿痛多为腓肠肌或比目鱼肌伤；隐匿出现的小腿中段内侧痛可想到跖肌。有发热、全身症状或糖尿病时，要排查感染。老将跑者、男性风险更高</p>''')

page(2, '腓肠肌还是比目鱼肌', '屈膝、伸膝分别测力', f'''
{row(F('62_2', '触摸腓肠肌内侧头'), F('62_3', '小腿三头肌柔韧性：背伸不足'), F('62_4', 'Thompson 试验阴性：捏小腿时足跖屈'))}
{two(box('怎么伤', '<b>腓肠肌</b>（和腘肌）多为急性：冲刺、起跳时突然痛，即“网球腿”。<b>比目鱼肌</b>多因疲劳、过度训练，没有明确受伤瞬间，逐渐加重到连轻活动都做不了。'),
     box('压痛在哪', '腓肠肌：内侧或外侧头远端与跟腱筋膜交界处。比目鱼肌：腓肠肌肌腹的深面和远侧。腘肌：两个腓肠肌头交汇处深面，或跟腱近端内侧。摸到包块提示较重。'))}
{box('测力和牵拉', '<b>屈膝</b>到底时跖屈主要靠比目鱼肌，<b>伸膝</b>时主要靠腓肠肌，借此区分受伤肌肉。伸膝位被动背伸可同时牵拉两者。用 Thompson 试验排除跟腱断裂。剧痛、明显肿胀或完全断裂时，要观察有无骨筋膜室综合征和深静脉血栓。')}''')

page(2, '踝扭伤再补几条', '外侧多、内侧少，但内侧伤常被低估', f'''
{row(F('62_5', '屈膝位距骨倾斜，右拇指放在距骨上感受胫距松弛'), F('62_6', '前抽屉：坐位屈膝 90°，向前拉同时让足向内旋转'), F('62_7', '挤压试验：拇指在胫骨、四指在腓骨，于小腿中段以上挤压'))}
<div class="stats"><div class="hot"><b>75%</b><span>距腓前韧带先受伤</span></div><div><b>20%</b><span>合并跟腓韧带</span></div><div><b>3 倍</b><span>距腓后韧带的抗断裂力</span></div></div>
{two(box('前抽屉的细节', '它不是单纯前移，而是以完好的三角韧带为支点的<b>前移 + 内旋</b>，所以拉的时候引导足向内转。前移约 <b>1 cm</b> 提示距腓前韧带断裂。敏感度 73%、特异度 97%；距腓前韧带压痛 + 淤青时，断裂可能约 90%。'),
     box('下胫腓另两种查法', '<b>背伸挤压试验</b>：站立主动背伸一次，再由检查者在踝上环抱加压后背伸；加压后活动度增加或末端痛减轻为阳性。<b>交叉腿试验</b>：坐位把患侧小腿中段搭在对侧膝上，借重力加压，避免挤压点不一致。'))}
<p class="note">单纯三角韧带伤约占踝韧带伤 2.5%，但 MRI 发现慢性踝不稳者 72% 有三角韧带损伤。急性外侧扭伤时内侧查体不可靠</p>''')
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
