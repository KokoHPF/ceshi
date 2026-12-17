#!/usr/bin/env python3
"""肌骨查体⑳ 后足不稳、力线与肌腱病 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 67–69 章。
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


SECS = ['距下与 Lisfranc 不稳','后足内外翻','后足肌腱病']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑳</em></span><span class="issue">后足不稳、力线与肌腱病</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 67–69 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>20<small>期</small></div></div>
  <div class="cv-topic">足　·　不稳、后足力线与肌腱病</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('68_4')}"><img src="{b64('67_4')}"></div>
  <div class="cv-row3"><img src="{b64('68_2')}"><img src="{b64('69_3')}"><img src="{b64('68_5')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>距下不稳</div><div><b>02</b>Lisfranc 损伤</div><div><b>03</b>看鞋、看脚底</div>
    <div><b>04</b>Coleman 木块</div><div><b>05</b>肌腱病问诊</div><div><b>06</b>五条肌腱</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、不稳 =================
page(0, '距下不稳：常被踝不稳盖过', '反复崴脚的人，别只查外踝', f'''
{row(F('67_1', '距下关节的稳定结构：1 骨间距跟韧带 2 颈韧带 3 伸肌下支持带外侧根；另见跟腓韧带（CFL）、距腓前韧带（ATFL）'))}
<div class="stats"><div class="hot"><b>80%</b><span>慢性踝不稳中可合并距下不稳</span></div><div><b>10–75%</b><span>不同研究报告的合并比例</span></div></div>
<table class="tbl"><tr><th style="width:26%">结构</th><th>作用</th></tr>
<tr><td>跟腓韧带</td><td>垂直于后关节面，是距下复合体<b>主要稳定结构</b>；断裂后关节活动明显增大</td></tr>
<tr><td>骨间距跟韧带</td><td>位于跗骨窦和跗骨管。篮球、排球急停时，跟骨被“钉”在地上、距骨因惯性继续前滑，可把它扯断</td></tr>
<tr><td>颈韧带</td><td>距跟之间强的韧带，位于前外侧</td></tr></table>
{box('怎么受的伤', '踝<b>背伸位</b>时受到内翻暴力，力量直接作用在跟腓韧带上。外踝不稳和距下不稳都是内翻伤，所以常常同时存在。')}''')

page(0, '距下不稳怎么查', '两侧对比，四项手法', f'''
{side(row(F('67_3', '上：前外侧旋转不稳试验；下：内侧距下滑移试验（MSTG）'), cls='v w420'),
      box('病史线索', '很少是单次外伤，多是<b>反复</b>崴脚；走不平路面时“打软腿”，活动越多越明显；疼痛在跗骨窦和后足外侧。这类人更喜欢穿高帮鞋或用支具。') +
      box('内侧距下滑移', '一手把距骨稳在距下中立位，另一手把跟骨向内推，看跟骨在距骨下方是否滑移过多。') +
      box('前外侧抽屉', '检查者把后足固定在充分背伸位（锁住踝），对前足施加内翻 + 内旋 + 内收。阳性：跟骨在距骨下前移、内移并内翻倾斜。尸体研究以 4 mm 为界，阳性病例全部检出，特异度 67%。'))}
<p class="note">另两项是踝的距骨倾斜试验和前抽屉试验（见踝扭伤一期）。四项都要和健侧对比</p>''')

page(0, '距下不稳：应力片与诊断标准', '五条里满足四条', f'''
{row(F('67_5', 'a、b 腿、X 线球管和加压装置的位置；c 应力片上的关节张开示意'))}
<table class="tbl"><tr><th style="width:42%">应力片（后足施加 150 N 内翻力）</th><th>正常值</th></tr>
<tr><td>距跟角</td><td>&lt; 10°</td></tr>
<tr><td>距跟倾斜</td><td>&lt; 5°；两侧差 &gt; 5° 支持距下不稳</td></tr>
<tr><td>距骨内移</td><td>&lt; 5 mm</td></tr></table>
{steps(['反复踝 / 后足扭伤', '跗骨窦综合征、跗骨窦压痛', '后足松弛或打软腿', '查体发现后足不稳', '应力片显示后足不稳'])}
<p class="note">满足其中 4 条可作临床诊断。普通负重片可见沿“旋后骨折线”（从踝到第 5 跖骨粗隆）的撕脱小骨块；MRI 看韧带、骨软骨损伤和弹簧韧带，CT 看不清韧带</p>''')

page(0, 'Lisfranc 损伤：别当成扭伤', '约 20% 被漏诊或晚发现', f'''
{row(F('67_4', '可疑跗跖关节不稳的压痛点（a、b）与内侧柱评估（c、d）'))}
<table class="tbl"><tr><th style="width:30%">高度提示信号</th><th>怎么查</th></tr>
<tr><td>足底瘀斑</td><td>中足足底出现瘀斑</td></tr>
<tr><td>跗跖关节压痛</td><td>固定后足，被动外展、旋前前足诱发疼痛</td></tr>
<tr><td>第 1 趾蹼背侧感觉改变</td><td>腓深神经内侧终末支受累，两点辨别觉下降</td></tr>
<tr><td>琴键试验</td><td>稳住中、后足，逐个上下推动跖骨头，定位受累关节</td></tr>
<tr><td>“间隙征”</td><td>拇趾和第 2 趾间距增大，提示楔骨间不稳</td></tr></table>
{two(box('受伤方式', '踝跖屈、足趾背伸时，足跟受到<b>轴向</b>冲击；或前足固定、身体绕中足翻滚扭转。车祸、运动、低处跳下都可能。'),
     box('低能量损伤难认', '常能走路，有肿痛但没畸形，有人感到中足“啪”一声。中足扭伤是运动员仅次于跖趾关节伤的常见足伤。挤压伤若疼痛与体征不成比例，要警惕骨筋膜室综合征。'))}''')

page(0, 'Lisfranc 损伤：负重片看三条线', '站着拍，比加压拍更可靠', f'''
{row(F('67_6', 'a 内斜位：健侧第 4 跖骨内缘与骰骨内缘连续，患侧错开；b 正位：健侧第 2 跖骨内缘与中间楔骨内缘连续，患侧错开'))}
{row(F('67_7', 'a 侧位：跖骨背侧应连续平滑；b 正位：第 1、2 跖骨基底间的“斑点征”（箭头）'))}
<table class="tbl"><tr><th style="width:22%">片子</th><th>看什么</th></tr>
<tr><td>正位</td><td>第 2 跖骨内缘对齐中间楔骨内缘；第 1、2 跖骨基底间距<b>不超过 2 mm</b>；小骨片 = 斑点征，提示 Lisfranc 韧带撕脱</td></tr>
<tr><td>内斜位</td><td>第 4 跖骨内缘对齐骰骨内缘</td></tr>
<tr><td>侧位</td><td>跖骨有无向背侧或足底移位</td></tr></table>
<p class="note">负重时全身重量加压，效果优于手法应力片；正位球管倾斜约 28.9° 显示跗跖关节更清楚。CT 发现细微骨折和半脱位，MRI 看韧带</p>''')

# ================= 二、后足内外翻 =================
page(1, '后足内外翻：先看鞋和脚底', '从后面数脚趾，从前面看脚跟', f'''
{row(F('68_1', '足底外侧胼胝：高弓内翻足的负荷集中区'), F('68_2', '“多趾征”：后足外翻 + 前足外展，从后面能看到 4 个脚趾'), F('68_3', '“躲猫猫征”：从前面看，脚跟内侧从踝旁露出来'))}
<table class="tbl"><tr><th style="width:24%">观察点</th><th style="width:38%">偏内翻</th><th>偏外翻</th></tr>
<tr><td>鞋底磨损</td><td>后跟外侧磨得多</td><td>后跟内侧磨得多</td></tr>
<tr><td>足底胼胝</td><td>外侧</td><td>内侧</td></tr>
<tr><td>后面数趾</td><td>—</td><td>正常只见第 5 趾和半个第 4 趾，看到更多 = 多趾征</td></tr>
<tr><td>前面看跟</td><td>跟内侧露出 = 躲猫猫征</td><td>—</td></tr>
<tr><td>纵弓</td><td>高弓</td><td>扁平</td></tr></table>
<p class="note">胼胝也可能来自疼痛代偿步态；严重跖骨内收也会出现躲猫猫征，前足内收、外展也能“模仿”后足畸形</p>''')

page(1, '量后足角度，再分柔软还是僵硬', 'Coleman 木块是关键一步', f'''
{row(F('68_4', '后足冠状面力线：跟骨轴（蓝）与小腿轴（红）的夹角'), F('68_5', 'Coleman 木块试验：外侧足垫高、第 1 跖列悬空，后足内翻部分纠正'))}
{two(box('怎么量', '站立、两足与肩同宽，从后面看。<b>跟骨轴</b>：踝关节水平跟腱中点 → 跟腱止点中点；<b>小腿轴</b>：小腿下 1/3 中点 → 踝关节水平跟腱中点。跟骨轴偏离身体中线为外翻，偏向中线为内翻。'),
     box('外翻足：踮脚', '让受检者踮脚：正常胫后肌腱发力，脚跟转向内翻。转不过来，提示畸形僵硬或胫后肌腱功能差。'))}
{box('Coleman 木块试验', '第 1 跖列跖屈 → 前足旋前、纵弓抬高 → 前足内侧先着地 → 距下关节旋后代偿 → 后足内翻。站在木块上让<b>第 1 跖列悬空</b>：内翻能纠正到外翻，说明是<b>前足驱动</b>；仍内翻，说明已僵硬或问题就在后足。', 'warn')}''')

page(1, '活动度、跟腱和步态', '畸形能不能被扳回来，决定后续方案', f'''
{row(F('68_6', 'Silfverskiöld 试验：先把后足扳到中立再背伸踝；后中足没锁住时，背伸会被后足、中足“借走”'))}
<table class="tbl"><tr><th style="width:24%">项目</th><th>要点</th></tr>
<tr><td>距下活动</td><td>坐位，一手握跟、一手握前足做内翻、外翻；踝保持中立背伸，减少踝穴内的距骨活动。<b>内翻约为外翻的 2 倍</b></td></tr>
<tr><td>跟腱紧张</td><td>后足内、外翻畸形里更常见；检查前先把后足扳到中立，才能真正只看胫距关节</td></tr>
<tr><td>可复性</td><td>僵硬要记录卡在什么位置；不僵硬要记录能扳回多少。这决定软组织松解、肌腱转移、截骨还是融合</td></tr>
<tr><td>步态</td><td>内翻足常因跟腱紧、马蹄足而“趾先着地”；跟腱紧使提踵提前（正常约在步态周期 35%）</td></tr></table>
{two(box('高弓内翻', '尤其单侧的，要做<b>完整的神经系统检查</b>，神经源性病因很常见。'),
     box('后足外翻', '多为特发性，或继发于<b>胫后肌腱功能不全</b>。触诊时注意大滑囊或 Haglund 畸形，会干扰对力线的判断。'))}''')

# ================= 三、肌腱病 =================
page(2, '后足肌腱病：先听病史', '“太早、太多、太频繁”', f'''
{row(F('69_1', '从后面看后足力线：a 中立，b 前足负重位'), F('69_2', '体表定位各肌腱走行'))}
<div class="stats"><div class="hot"><b>83%</b><span>的诊断线索来自病史</span></div><div><b>52%</b><span>男性精英跑者一生中受跟腱病困扰</span></div><div><b>约 5°</b><span>正常后足外翻</span></div></div>
{two(box('典型症状', '疼痛与负荷<b>剂量相关</b>：早期长时间负荷后才痛，热身后减轻；后期休息也痛、活动加重。压痛沿某条肌腱走行，是查体中较特异的发现。'),
     box('危险因素', '外在：训练量突增、爬坡、不平路面、技术或装备改变、寒冷户外。内在：力线不正、腿长差、年龄、糖尿病、肥胖、自身免疫病；痛风、高胆固醇血症可首先表现为肌腱病。药物：喹诺酮类、类固醇药物、他汀、芳香化酶抑制剂。'))}
<p class="note">高达 32% 无症状跟腱有组织学改变。四肢还要看瘢痕、肿胀、萎缩、颜色和毛发：毛发少、皮肤变薄提示血供差</p>''')

page(2, '胫后肌腱与胫前肌腱', '一个撑内侧纵弓，一个负责抬脚', f'''
{row(F('69_3', '胫后肌腱：抗阻跖屈 + 内翻'), F('69_4', '胫前肌腱：抗阻背伸'))}
<table class="tbl"><tr><th style="width:18%"></th><th style="width:41%">胫后肌腱</th><th>胫前肌腱</th></tr>
<tr><td>功能</td><td>主要内翻肌，动态撑起内侧纵弓</td><td>背伸 + 内翻；着地时稳住踝，蹬离时抬起足</td></tr>
<tr><td>谁容易得</td><td>网球、足球、篮球等高冲击运动；女性、40 岁以上</td><td>上下坡跑（下坡时边拉长边收缩）；鞋带或绑带勒得太紧</td></tr>
<tr><td>疼痛部位</td><td>踝内侧；后期可到足前方甚至踝外侧</td><td>踝前方，活动加重</td></tr>
<tr><td>查体</td><td>扁平足、多趾征；Coleman 早期柔软、后期僵硬；沿腱压痛</td><td>沿腱肿胀、压痛；走路“拍地”</td></tr></table>
{box('单足提踵', '分辨胫后肌腱病的轻重：早期能单足踮起且不痛；后期单足踮起诱发疼痛，或因僵硬畸形根本完成不了。')}
<p class="note">胫后肌腱功能不全是获得性扁平足常见的原因，结构改变出现前退变早已开始</p>''')

page(2, '腓骨肌腱与拇长屈肌腱', '外侧一组，内后一根', f'''
{row(F('69_5', '腓骨肌腱：抗阻外翻、背伸'), F('69_6', '拇长屈肌腱：抗阻屈拇趾，或踮脚走'))}
{two(box('腓骨肌腱', '主要外翻、外展足，维持踝外侧主动稳定和外侧柱。常有严重崴脚史或慢性踝外侧不稳。疼痛在踝外侧、沿腱走行，可有打软腿；可见高弓内翻足。触诊压痛或有摩擦感；<b>被动内翻 + 跖屈</b>或<b>抗阻外翻 + 背伸</b>诱发疼痛，力量较健侧弱。'),
     box('拇长屈肌腱', '又称“舞者肌腱病”。踝充分跖屈 + 屈拇趾时负荷大，见于芭蕾、跳跃类项目、滑冰、长跑、游泳。疼痛在踝后内侧、内踝尖下方，蹬地或踮脚时出现。踝轻度跖屈 10–20° 让人反复屈趾，可在内踝后方摸到肌腱滑动。'))}
<p class="note">拇长屈肌腱病常伴随三角骨、撕脱骨块、踝或距下关节退变、游离体等问题</p>''')

page(2, '拇长屈肌腱卡压与拇长伸肌腱', '换个踝的位置再扳拇趾', f'''
{row(F('69_7', '拇长屈肌腱：a 踝中立位被动伸拇趾，b 踝跖屈位被动伸拇趾'), F('69_8', '拇长伸肌腱：a 踝跖屈时被动屈拇趾，b 抗阻伸拇趾'))}
{box('拇长屈肌腱卡压', '分别在踝<b>中立位</b>和<b>跖屈位</b>被动伸拇趾：中立位伸不动、跖屈位能伸开，提示肌腱被卡住；跖屈位被动伸拇趾也可诱发疼痛。', 'warn')}
{two(box('拇长伸肌腱', '主要伸拇趾，并参与踝背伸和足内翻，让足在迈步时离地。单独发病少见，可因反复在伸肌支持带下摩擦（“超马踝”）、过度旋前、离心负荷、鞋带勒紧引起。'),
     box('怎么查', '沿腱、尤其踝前方肿胀压痛；伸拇趾无力、走路拍地。<b>踝跖屈时被动屈拇趾</b>、<b>抗阻伸拇趾</b>都会加重疼痛，后者还能看出力弱。'))}
<p class="note">主动伸拇趾不行，也可能是腓神经损伤或 L5 神经根病，问题不一定在肌腱本身</p>''')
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
