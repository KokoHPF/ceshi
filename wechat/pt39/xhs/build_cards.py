#!/usr/bin/env python3
"""肌骨查体⑪ 手腕骨折与手指关节脱位 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 32、33 章。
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


SECS = ['指骨与掌骨骨折','腕骨骨折','前臂远端骨折','关节不稳与脱位']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑪</em></span><span class="issue">手腕骨折与手指关节脱位</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 32、33 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>11<small>期</small></div></div>
  <div class="cv-topic">手腕　·　骨折与关节脱位</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('33_1')}"><img src="{b64('33_3')}"></div>
  <div class="cv-row3"><img src="{b64('33_2')}"><img src="{b64('24_7zh')}"><img src="{b64('24_10')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>手指旋转对线</div><div><b>02</b>掌骨与拇指骨折</div><div><b>03</b>舟骨骨折</div>
    <div><b>04</b>桡骨远端骨折</div><div><b>05</b>近侧指间关节脱位</div><div><b>06</b>拇指尺侧副韧带</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、指骨与掌骨 =================
page(0, '远节指骨骨折', '约占手部骨折的一半，多为“戳伤”', f'''
<div class="stats"><div class="hot"><b>55%</b><span>手腕骨折占上肢骨折</span></div><div><b>约 1/2</b><span>远节指骨占手部骨折</span></div><div><b>中指</b><span>远节常受伤的手指</span></div></div>
<table class="tbl"><tr><th style="width:24%">类型</th><th style="width:30%">机制</th><th>查体</th></tr>
<tr><td>背侧唇撕脱（骨性锤状指）</td><td>指尖被直接撞击、被迫屈曲；伸肌腱把远节基底背侧拉下一块</td><td>远侧指间关节背侧痛、肿、淤青；休息时屈曲，<b>不能主动伸直</b>。关节面受累多时可半脱位</td></tr>
<tr><td>掌侧唇撕脱（骨性球衣指）</td><td>远侧指间关节过伸时指深屈肌猛力收缩</td><td>掌侧肿，沿屈肌腱痛，<b>不能主动屈</b>远侧指间关节；屈肌腱问题更要紧，需尽早明确</td></tr>
<tr><td>Seymour 骨折</td><td>儿童远节骺板骨折；成人可因过屈或挤压，在干骺端出现横形骨折</td><td>远折块向掌侧移位，近端从背侧穿出生发基质和皮肤，常伴指端下方淤血；远侧指间关节固定屈曲。<b>按开放骨折对待</b>，拖延可致骨髓炎</td></tr>
<tr><td>粗隆（tuft）骨折</td><td>挤压伤，正位片呈星状</td><td>远节肿胀，指腹压痛，指端下方常见淤血；影像上不愈合多无症状</td></tr></table>''')

page(0, '中节、近节骨折：要查旋转', '伸指看指端，握拳看指尖指向', f'''
<table class="tbl"><tr><th style="width:24%">类型</th><th>机制与查体</th></tr>
<tr><td>掌板撕脱</td><td>近侧指间关节突然过伸；<b>掌侧</b>痛重，关节弥漫肿胀，过伸时不稳；可合并侧副韧带损伤</td></tr>
<tr><td>Pilon 骨折</td><td>伸直的手指受轴向暴力；中节基底掌背侧关节面都碎，侧位片基底变宽；梭形肿胀，主被动活动都受限，关节不稳</td></tr>
<tr><td>单髁 / 双髁骨折</td><td>扭转暴力；骨折线进入关节，<b>本身不稳</b>；可伴旋转畸形</td></tr>
<tr><td>横形干骨折</td><td>伸直手指受轴向力；多较稳定，一般无旋转。干骺端与骨干交界处的一类易成角，属不稳定型</td></tr>
<tr><td>螺旋斜形干骨折</td><td>扭转暴力；<b>有旋转畸形</b>，本身不稳</td></tr></table>
{two(box('查旋转的两个方法', '① 让受检者伸直手指，各指端背面应<b>与地面平行</b>，有成角时该指会“歪”。② 尽量握拳，各指尖应<b>指向舟骨结节</b>（鱼际基底），出现交叉重叠（剪刀样）即提示旋转对线不良。'),
     box('近节指骨的特别之处', '压痛点能大致定位骨折。近节骨折愈合后在近侧指间关节近端掌侧留下骨性突起，会影响屈曲。基底的撕脱骨折对应掌指关节侧副韧带损伤，初诊片上易漏，指蹼处点压痛、内外翻应力下松弛。'))}''')

page(0, '拇指骨折与 Bennett、Rolando', '拇指侧副韧带损伤比其他手指多', f'''
<table class="tbl"><tr><th style="width:24%">部位 / 类型</th><th>查体要点</th></tr>
<tr><td>尺侧副韧带撕脱</td><td>被迫外展、过伸。急性称“滑雪者拇指”，慢性称“猎场看守人拇指”。掌指关节<b>屈 30° 外翻应力</b>不稳，尺侧压痛重</td></tr>
<tr><td>桡侧副韧带撕脱</td><td>少见；桡侧压痛重，<b>0° 位内翻应力</b>不稳</td></tr>
<tr><td>近节横形骨折</td><td>伸直拇指受轴向力；多稳定</td></tr>
<tr><td>近节螺旋斜形骨折</td><td>扭转暴力；多不稳定，可有旋转对线不良</td></tr></table>
{two(box('Bennett 骨折脱位', '第 1 掌骨基底向背桡侧移位，一小块近端骨折块被掌侧斜韧带“拴”在大多角骨上。机制多为屈曲位拇指受轴向力。拇指基底急性痛、腕掌关节压痛，活动受限，环转痛，可摸到台阶感，局部肿胀淤青。'),
     box('Rolando 骨折', '拇指基底粉碎、累及关节面。机制和查体与 Bennett 相同，靠影像区分。两者都需要恢复关节面平整。'))}
<p class="note">拇指骨折多在掌骨基底，常见的是关节外的基底部骨折</p>''')

page(0, '第 2–5 掌骨骨折', '看掌骨头“消失”没有', f'''
<table class="tbl"><tr><th style="width:20%">部位</th><th>机制与查体</th></tr>
<tr><td>掌骨头</td><td>轴向力或挤压；掌骨远端痛、肿，可见该指<b>掌骨头隆起消失</b>；属关节内骨折，台阶明显时常需复位固定</td></tr>
<tr><td>掌指关节开放伤</td><td>握拳打在对方口部，“<b>咬伤拳</b>”；掌指关节背侧有伤口。按开放骨折尽快清创冲洗，防止化脓性关节炎</td></tr>
<tr><td>掌骨颈</td><td>握拳击打或手背钝伤；掌骨头隆起消失、颈部背侧压痛、梭形肿胀、掌背侧淤青。<b>第 4、5 掌骨颈</b>成角较能耐受，第 2、3 不能</td></tr>
<tr><td>掌骨干</td><td>轴向力→横形；扭转→螺旋斜形，可有<b>旋转畸形和短缩</b>；挤压→粉碎</td></tr>
<tr><td>基底 / 腕掌关节</td><td>握拳受轴向力或摔倒撑地；基底背侧骨性突起，偶有旋转。第 4、5 腕掌关节骨折脱位多见：尺侧腕伸肌牵拉使掌骨基底向近端、背侧移位</td></tr></table>
<div class="stats"><div class="hot"><b>18–44</b><span>% · 掌骨骨折占手部骨折</span></div><div><b>4、5</b><span>腕掌关节骨折脱位好发</span></div><div><b>CT</b><span>侧位、斜位不清时加做</span></div></div>''')

# ================= 二、腕骨 =================
page(1, '舟骨骨折：鼻烟窝和结节都要按', '腕骨骨折里占 50–80%', f'''
<div class="stats"><div><b>5–8%</b><span>近极</span></div><div class="hot"><b>约 80%</b><span>腰部</span></div><div><b>10–12%</b><span>远极</span></div></div>
{two(box('查体', '摔倒手撑地，腕背伸、尺偏、腕骨间旋后。可以没有明显肿胀淤青。<b>舟骨结节和鼻烟窝点压痛</b>。能耐受时做诱发试验：<b>舟骨提拉试验</b>：背掌向推移舟骨引起疼痛；<b>舟骨移位试验</b>：按住舟骨结节再做桡尺偏，舟骨向背侧移位并疼痛。'),
     box('为什么容易不愈合', '血供来自桡动脉背侧支和掌侧支。背侧支从远端向近端<b>逆行供血</b>，占 70–80%；掌侧支占 20–30%。腰部和近极骨折血供差，即使年轻健康的人也可能不愈合。'))}
{two(box('不愈合的后果', '无移位骨折中不愈合约 5–10%。腰部不愈合会形成“驼背”畸形（骨折处屈曲）；可发展为舟骨不愈合进行性塌陷（SNAC）腕关节炎；近极可发生缺血性病变。'),
     box('随访', '即使是无移位骨折，也要密切随访；出现延迟愈合迹象，就要考虑积极处理。'))}''')

page(1, '月骨骨折与月骨周围损伤', '大弧、小弧，终点都是月骨脱位', f'''
{side(row(F('24_7zh', '腕关节结构示意'), cls='v w420'),
      box('月骨骨折', '少见，占腕骨骨折 0.5–1%，常到月骨缺血性改变才被发现。腕过伸摔倒或腕充分背伸时用力推。<b>掌侧腕近排中点</b>压痛，桡尺偏时痛明显。') +
      box('大弧与小弧', '<b>大弧</b>：力量穿过舟骨、头状骨、三角骨，形成经舟骨、经舟骨经头状骨的月骨周围骨折脱位。<b>小弧</b>：经桡骨茎突或桡舟关节，再穿过腕中关节和月三角间隙，形成月骨周围脱位或月骨脱位。'))}
{two(box('查体', '鱼际受力迫使腕背伸。腕部弥漫肿胀、淤青，<b>Lister 结节远端</b>压痛，整个腕可能向背侧隆起。'),
     box('别漏了正中神经', '需尽快尝试复位月骨。这类高能量损伤<b>急性正中神经病变</b>风险高，复位固定时常同时考虑腕管松解。', 'warn'))}''')

page(1, '其他腕骨骨折', '按压痛点逐块对上号', f'''
<table class="tbl"><tr><th style="width:18%">腕骨</th><th style="width:34%">机制</th><th>查体要点</th></tr>
<tr><td>三角骨</td><td>仅次于舟骨；多为背伸位撑地的<b>背侧撕脱</b></td><td>腕背尺侧压痛，桡尺偏、屈伸痛；局部痛可持续约 3 个月</td></tr>
<tr><td>豌豆骨</td><td>掌侧直接撞击或背伸位撑地</td><td>掌尺侧压痛；被动伸腕时尺侧腕屈肌绷紧而痛</td></tr>
<tr><td>大多角骨</td><td>占 1–5%；内收位拇指受轴向力（体部纵形），或拇指桡偏 + 牵拉 + 旋转（嵴撕脱）</td><td>腕掌关节和腕桡侧压痛、肿胀；拇指腕掌关节主动活动有疼痛弧</td></tr>
<tr><td>小多角骨</td><td>罕见；经第 2 掌骨传来的轴向力</td><td><b>第 2 掌骨基底</b>压痛</td></tr>
<tr><td>头状骨</td><td>单独骨折少，多见于大弧损伤；可有舟头综合征</td><td>头状骨背侧点压痛，腕背伸痛</td></tr>
<tr><td>钩骨</td><td>钩：运动中手掌被器械击中；体：握拳轴向力，可伴第 5 掌骨脱位</td><td>钩骨压痛；查<b>尺神经、正中神经和尺动脉</b>；常规片不易显示，加拍腕管位</td></tr></table>
{box('钩骨钩的两个陷阱', '别把未融合的钩骨钩骨化中心（os hamuli proprium）当成骨折；钩骨钩不愈合，久了可磨断屈肌腱。', 'warn')}''')

# ================= 三、前臂远端 =================
page(2, '桡骨远端骨折', '记住 4 个影像参数和 4 个名字', f'''
<div class="stats"><div><b>22°</b><span>桡偏角</span></div><div><b>11 mm</b><span>桡骨高度</span></div><div><b>12°</b><span>掌倾角</span></div><div class="hot"><b>&gt;2 mm</b><span>关节面台阶</span></div></div>
<table class="tbl"><tr><th style="width:18%">名称</th><th style="width:38%">特点与机制</th><th>查体</th></tr>
<tr><td>Colles</td><td>远端向<b>背侧</b>成角，约占 90%；前臂旋前、腕过伸桡偏位撑地</td><td>腕部畸形、肿胀淤青，手相对腕向背侧移位</td></tr>
<tr><td>Smith</td><td>远端向<b>掌侧</b>成角；前臂旋后、腕屈曲位摔倒</td><td>手相对腕向掌侧移位</td></tr>
<tr><td>Barton</td><td>桡骨关节面背侧或掌侧缘连同腕骨一起移位，属骨折脱位；不稳定</td><td>腕部畸形，弥漫压痛</td></tr>
<tr><td>Chauffeur</td><td>桡骨茎突骨折，外在韧带仍附着；腕背伸尺偏时舟骨撞击茎突</td><td>桡骨远端肿胀、淤青、压痛</td></tr></table>
{two(box('发病特点', '双峰分布：年轻男性多为高能量或运动伤，关节内、粉碎更多；老年女性多为站立高度摔倒的脆性骨折。'),
     box('查完腕再往上查', '任何前臂远端骨折都要查同侧<b>肘和肩</b>；必须查<b>神经血管</b>，并评估有无<b>间室综合征</b>。', 'warn'))}''')

page(2, '下尺桡关节相关的骨折', '尺骨远端、Galeazzi 与 Essex-Lopresti', f'''
<table class="tbl"><tr><th style="width:24%">损伤</th><th>要点</th></tr>
<tr><td>尺骨远端骨折</td><td>多伴桡骨远端骨折，常为尺骨茎突骨折。单纯撕脱、下尺桡关节稳定时多不处理；累及干骺端或骨干且移位，考虑切开复位内固定。前臂远端尺侧肿、淤青、压痛</td></tr>
<tr><td>Galeazzi 骨折</td><td>桡骨干（常粉碎）骨折 + <b>下尺桡关节</b>脱位，高能量轴向暴力。前臂远端弥漫肿胀，常见<b>琴键征</b>（尺骨远端相对桡骨向背侧突出）；下尺桡关节和桡骨干都有压痛。极不稳定</td></tr>
<tr><td>Essex-Lopresti 损伤</td><td>撑地时桡骨头骨折，力量沿<b>骨间膜</b>向下传导，从下尺桡关节“出口”造成脱位；高能量时可伴肘脱位</td></tr></table>
{two(box('查体', 'Essex-Lopresti：骨折处、桡骨头或肘部压痛，同时<b>下尺桡关节疼痛、不稳</b>；整条上肢都可能肿胀淤青。'),
     box('一句话', '看到桡骨头骨折或肘部损伤，摸一下手腕；看到桡骨干骨折，查一下下尺桡关节。Galeazzi 同样要查神经血管和间室。'))}
<p class="note">复杂损伤建议尽早转诊至手外科或上肢专科</p>''')

# ================= 四、关节不稳与脱位 =================
page(3, '近侧指间关节：先问方向', '打篮球“戳指”多见，再看肿在哪', f'''
{side(row(F('33_1', '掌侧脱位伴中央束损伤：a 肿在背侧 b 遮住背侧，掌侧像没受伤 c 遮住掌侧，背侧明显肿'), cls='v w420'),
      box('看肿胀分布', '<b>背侧脱位</b>多见，常为环周肿胀。<b>掌侧脱位</b>常伴中央束损伤，肿胀集中在背侧。') +
      box('伸肌滞后还是屈曲挛缩', '能被动伸直、主动维持不住，是<b>伸肌滞后</b>（多为中央束伤）；被动也伸不直是<b>屈曲挛缩</b>（软组织挛缩粘连）。痛得分不清时，可在指根做局部阻滞后再查。'))}
{two(box('解剖', '双髁铰链关节，正常活动 100–110°。侧副韧带在各屈曲角度都紧张，提供侧方稳定；掌板和缰绳韧带防止过伸。'),
     box('问病史', '伸直的手指受轴向力。问清<b>脱位方向</b>（常已被自己或旁人复位）、受伤多久、以前伤过没有、复位前的片子。'))}''')

page(3, '近侧指间关节：压痛与应力', '压痛定方向，应力查韧带，和邻指或对侧比', f'''
{side(row(F('33_2', '亚急性中央束损伤：纽扣姿势'), cls='v w300'),
      box('压痛点提示方向', '<b>掌侧脱位</b>：背侧中央束处痛。<b>背侧脱位</b>：常伴中节基底掌侧骨折和掌板伤，掌侧痛重。<b>侧方 / 旋转脱位</b>：侧副韧带起止点痛，可有成角或旋转畸形；髁部可卡在中央束和侧束之间，难以复位。') +
      box('迟发畸形', '中央束伤 → <b>纽扣畸形</b>；背侧脱位致掌板功能不全 → <b>鹅颈畸形</b>。'))}
<table class="tbl"><tr><th style="width:36%">侧方应力（固定近节，推中节）</th><th>意义</th></tr>
<tr><td>正常</td><td>侧偏约 5°，旋后约 9°</td></tr>
<tr><td>伸直位 &gt;10°，或屈 30° 位 &gt;20°</td><td>固有侧副韧带完全断裂</td></tr>
<tr><td>更大的侧偏</td><td>掌板、副侧副韧带等次级稳定结构也伤了</td></tr></table>
<p class="note">旋转畸形：双手同时握拳，看伤指有无和邻指交叉</p>''')

page(3, '近侧指间关节：影像判断稳不稳', '侧位片是关键，留意 V 征', f'''
<div class="stats"><div><b>&lt;20%</b><span>关节面骨折 · 稳定</span></div><div><b>30–50</b><span>% 关节面骨折 · 临界</span></div><div class="hot"><b>&gt;50%</b><span>关节面骨折 · 不稳定</span></div></div>
<table class="tbl"><tr><th style="width:32%">判断项目</th><th>要点</th></tr>
<tr><td>拍片</td><td>至少拍手指正位和<b>侧位</b>；单拍手指比拍全手更容易拍到标准位。脱位一眼可见，<b>半脱位</b>容易漏</td></tr>
<tr><td>透视</td><td>标准侧位拍不好时用透视；动态透视观察不同屈曲角度下的稳定性</td></tr>
<tr><td>屈曲角度</td><td>背侧脱位常伴中节基底骨折，屈曲位比伸直位稳。屈 30° 以内即可同心复位为稳定；需屈 30° 以上为临界</td></tr>
<tr><td>滑动还是铰链</td><td>关节应沿近节髁面顺滑滑动；屈曲时绕骨折边缘“铰链”样转动，提示不稳</td></tr>
<tr><td><b>V 征</b></td><td>中节向背侧半脱位时，侧位片关节背侧出现 V 形透亮区，是不稳的标志</td></tr></table>''')

page(3, '手指掌指关节：屈曲位查侧副韧带', '凸轮效应：伸直松、屈曲紧', f'''
{two(box('解剖', '髁状关节，可伸 15°、屈 100°，桡偏 10–20°、尺偏 20–40°。掌骨头掌侧宽、背侧窄，加上侧副韧带起点在旋转轴背侧，形成<b>凸轮效应</b>：伸直时松、屈曲时紧，所以握持时稳定。'),
     box('为什么要屈曲位固定', '韧带伸直位松弛，固定在伸直位会缩短、瘢痕化，日后屈不下去。所以掌指关节受伤后宜固定在<b>屈曲位</b>。'))}
{two(box('桡侧副韧带（示指）', '示指捏物时的主要稳定结构。多为掌指关节屈曲位受尺偏力，“戳伤”后一直痛，捏物痛、无力。小指多见，其次示指、中指；多在起止点断裂。严重时近节旋前、示指在中指下方“剪刀样”交叉，并向尺侧偏。'),
     box('应力试验', '能耐受时把掌指关节屈到 <b>60–90°</b>，施加尺偏力，与对侧比较。正常中立位内外翻松弛约 15–20°，屈 90° 时约 10°；示、中指屈伸位差别较小。'))}
<table class="tbl"><tr><th style="width:18%">分度</th><th>表现</th></tr><tr><td>1 度</td><td>痛，无松弛增加</td></tr><tr><td>2 度</td><td>松弛，有终点</td></tr><tr><td>3 度</td><td>松弛，无终点</td></tr></table>''')

page(3, '掌指关节背侧脱位：别越拉越糟', '单纯半脱位和复杂脱位', f'''
{side(row(F('33_3', '中指掌指关节完全背侧脱位：手指偏向中线，A1 滑车和远侧掌横纹处皮肤凹陷，掌指关节轻度过伸'), cls='v w420'),
      box('单纯 vs 复杂', '<b>单纯</b>：近节仍与掌骨头接触，掌板没有完全嵌入。<b>复杂</b>：完全失去接触，从起点撕下的掌板嵌在关节面之间，屈肌腱、蚓状肌（小指还有小鱼际肌）在掌骨头周围形成“套索”，<b>牵引反而复位不了</b>。') +
      box('多见手指', '多为强力过伸所致。示指多见，其次小指。'))}
<table class="tbl"><tr><th style="width:22%"></th><th style="width:39%">半脱位</th><th>复杂完全脱位</th></tr>
<tr><td>姿势</td><td>掌指关节卡在过伸 <b>60–90°</b></td><td>掌指关节<b>轻度</b>过伸</td></tr>
<tr><td>其他</td><td>不要牵引、不要过伸，以免转成复杂脱位</td><td>掌侧皮肤凹陷，手指偏向中线，可摸到近节在背侧</td></tr></table>
<p class="note">X 线上籽骨卡在关节内，提示掌板嵌入；掌骨头骨折用 Brewerton 位（手指平放、手掌抬起 60° 的正位）</p>''')

page(3, '拇指掌指关节：尺侧副韧带怎么查', '有没有“终点”比角度更重要', f'''
{two(box('急性和慢性', '拇指掌指关节损伤中侧副韧带伤可达 86%，尺侧多于桡侧。急性尺侧副韧带伤称<b>滑雪者拇指</b>（桡侧外展和 / 或过伸）；慢性松弛称<b>猎场看守人拇指</b>，表现为疼痛、捏力弱和静态畸形。'),
     box('Stener 损伤', '尺侧副韧带多从<b>远端止点</b>断裂。严重时断端翻到内收肌腱膜浅面，可小心触摸有无包块；超声和 MRI 更准确。桡侧副韧带上方没有腱膜，不会出现 Stener 损伤，但更易旋转畸形、近节向掌侧半脱位。'))}
<table class="tbl"><tr><th style="width:26%">检查要点</th><th>做法</th></tr>
<tr><td>固定</td><td>一手固定掌骨，一手推近节；别让掌骨跟着转</td></tr>
<tr><td>起始位置</td><td>先摆回<b>中立</b>（可用量角器），旋转也要中立：<b>旋前位查会假阴性，旋后位查会假阳性</b></td></tr>
<tr><td>两个角度</td><td><b>完全伸直</b>查掌板和副侧副韧带；<b>屈 30–40°</b> 查固有侧副韧带</td></tr>
<tr><td>判读</td><td>偏斜 &gt;30°，或比对侧大 15° 为松弛；1 度痛无松弛，2 度松弛有终点，3 度松弛无终点</td></tr></table>
<div class="stats"><div><b>34%</b><span>伸直位两侧差 &gt;10°</span></div><div><b>23%</b><span>屈 30° 位两侧差 &gt;10°</span></div><div class="hot"><b>终点</b><span>比角度更可靠</span></div></div>''')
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
