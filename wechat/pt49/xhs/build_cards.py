#!/usr/bin/env python3
"""肌骨查体㉑ 足跟痛、前足痛与应力骨折 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 70–72 章。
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


SECS = ['足跟与前足','应力骨折','神经源性足']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>㉑</em></span><span class="issue">足跟痛、前足痛与应力骨折</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 70–72 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>21<small>期</small></div></div>
  <div class="cv-topic">足　·　足跟痛、前足痛与应力骨折</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('70_1')}"><img src="{b64('71_3')}"></div>
  <div class="cv-row3"><img src="{b64('71_2')}"><img src="{b64('70_2')}"><img src="{b64('71_1')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>足跟痛三分</div><div><b>02</b>拇外翻</div><div><b>03</b>跖痛症</div>
    <div><b>04</b>应力骨折</div><div><b>05</b>CMT 高弓足</div><div><b>06</b>Morton 神经瘤</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、足跟与前足 =================
page(0, '足跟痛：先分清是哪一种', '筋膜、骨还是脂肪垫', f'''
{side(row(F('71_2', '跟骨挤压试验：内外侧同时挤压跟骨，诱发疼痛为阳性'), cls='v w300'),
      box('查体顺序', '脱掉双侧鞋袜，坐位、站立位都看，<b>足底也要看</b>：足底瘀斑有时是轻微 Lisfranc 损伤仅有的线索，胼胝提示受力异常。然后用力触诊、比较两侧主动和被动活动，再看步态、鞋和鞋垫，并做 Silfverskiöld 试验。') +
      box('病史线索', '活动量突增、代谢问题 → 想到应力骨折；光脚走反而轻松 → 想到 Morton 神经瘤。'))}
<table class="tbl"><tr><th style="width:20%"></th><th style="width:27%">足底筋膜病</th><th style="width:27%">跟骨应力骨折</th><th>脂肪垫萎缩</th></tr>
<tr><td>多见于</td><td>40–60 岁；跑者可更年轻</td><td>运动量突增、换鞋换场地</td><td>糖尿病、老年人</td></tr>
<tr><td>症状</td><td>晨起或久坐后<b>起步痛</b>，活动后减轻</td><td>跟骨内外侧弥漫痛，活动加重</td><td>跟底负重处痛</td></tr>
<tr><td>查体</td><td>跟骨内侧结节处筋膜止点压痛；常合并跟腱或腓肠肌紧张</td><td><b>挤压试验阳性</b>；可有肿胀、疼痛步态</td><td>挤压、内外侧按压、被动活动都不诱发；痛点在筋膜止点后方</td></tr></table>
<p class="note">足底筋膜病如今多被看作反复微损伤造成的退变，而非炎症。触诊要沿筋膜摸到远端，并分清内侧束和紧挨着的拇长屈肌腱</p>''')

page(0, '拇外翻：不只看歪了多少', '查关节、查籽骨、查第 1 跖列', f'''
{row(F('70_1', '右足拇外翻：第 1 跖骨内偏、拇趾在跖趾关节外偏（虚线）；小趾有爪形趾和背侧胼胝，第 2 趾明显'), F('70_2', '内侧柱稳定性：拇趾跖骨头相对其余跖骨头向足底（上）和足背（下）的移动'))}
<div class="stats"><div class="hot"><b>15 倍</b><span>女性发生率约为男性</span></div><div><b>70–90°</b><span>拇趾跖趾关节背伸</span></div><div><b>20–30°</b><span>跖屈</span></div></div>
<table class="tbl"><tr><th style="width:26%">检查项</th><th>怎么做</th></tr>
<tr><td>畸形</td><td>程度、单侧还是双侧、能否被动纠正；内侧骨赘、背侧骨赘；拇趾有无旋前（站立时趾背应朝正上方）</td></tr>
<tr><td>关节</td><td>跖趾关节研磨试验、籽骨触诊和籽骨研磨试验，判断有无关节炎</td></tr>
<tr><td>第 1 跖列</td><td>一手稳住第 2–5 跖骨，另一手上下推第 1 跖骨；与健侧比，移动 <b>&gt; 1 cm</b> 为过度活动</td></tr></table>
<p class="note">还要问炎性关节病、神经肌肉病和家族史，并排除全身韧带松弛；同时看小趾、前足外展、纵弓塌陷、后足畸形和踝马蹄</p>''')

page(0, '跖痛症：是症状，不是诊断', '先定位：足底还是足背，一个还是多个跖骨头', f'''
<table class="tbl"><tr><th style="width:30%">线索</th><th>指向</th></tr>
<tr><td>光脚走路减轻</td><td>Morton 神经瘤</td></tr>
<tr><td>光脚走路加重</td><td>小趾跖趾关节问题、踝马蹄</td></tr>
<tr><td>软垫没用</td><td>Freiberg 病（第 2 跖骨头缺血性病变）、应力骨折</td></tr>
<tr><td>第 3、4 趾麻、刺痛</td><td>Morton 神经瘤</td></tr>
<tr><td>第 2 跖骨头下胼胝</td><td>转移性跖痛（偶在第 3 跖骨头下；鞋垫上压痕深）</td></tr></table>
{two(box('垂直抽屉试验', '固定跖骨，把近节趾骨向背侧推，检查小趾跖趾关节是否不稳。报告特异度 <b>99.8%</b>，只要有小趾畸形就该做。'),
     box('Mulder 弹响', '在跖骨头水平横向挤压前足，同时在可疑趾蹼交替向足底、足背按压。<b>放射到趾的疼痛 + 弹响</b>两者都有才算阳性。'))}
<p class="note">常见原因包括锤状趾、关节不稳、炎性关节病、滑膜炎、Morton 神经瘤、踝马蹄、应力骨折、Freiberg 病和转移性跖痛，彼此可并存。每位前足痛的人都应做 Silfverskiöld 试验，并查神经和血管</p>''')

# ================= 二、应力骨折 =================
page(1, '应力骨折：谁容易得、长在哪', '运动员和新兵，反复负重的骨', f'''
{row(F('71_1', '足踝应力骨折的高危部位（棕）与低危部位（蓝）'))}
<div class="stats"><div class="hot"><b>22%</b><span>复发率</span></div><div><b>5–30%</b><span>新兵年发生率</span></div><div><b>80 天</b><span>职业足球中位缺阵</span></div></div>
{two(box('好发部位', '320 名运动员中：胫骨 49.1%、跗骨 25.3%、跖骨 8.8%。足部以第 5、第 2 跖骨多见。'),
     box('两类机制', '<b>疲劳骨折</b>：正常骨承受突增的反复负荷。<b>不全骨折</b>：骨质变弱，正常负荷也会断。'))}
<table class="tbl"><tr><th style="width:18%">因素</th><th>内容</th></tr>
<tr><td>内在</td><td>女性（月经异常、女运动员三联征），年轻，BMI &lt; 19，肌力不足，力线不正，高弓足，前足内翻，腿长差，跗骨联合，营养与进食问题</td></tr>
<tr><td>外在</td><td>训练计划改变、换教练，鞋不合适，量大强度高，季前训练，技术不当，场地硬，长跑，饮酒、吸烟，维生素 D 低，睡眠不足</td></tr></table>''')

page(1, '应力骨折怎么查', '骨头上的钝痛，越动越痛、休息减轻', f'''
{row(F('71_3', '单足跳试验：用患足原地反复跳，落地时局部剧痛为阳性'))}
{two(box('问诊要全', '起病隐匿、逐渐加重，多无外伤。问饮食营养、用药、日常活动、训练安排、鞋和场地、外部负荷，以及<b>近期有什么变了</b>。女性必须问月经、进食问题和近期体重下降。'),
     box('查体要细', '力线、腿长、步态、肌肉是否对称、主被动活动、足弓、胼胝、畸形软硬。受累骨<b>触痛或叩痛</b>；慢性延迟愈合时可摸到骨膜增厚；可有肿胀、发红、瘀斑、皮温高。'))}
<table class="tbl"><tr><th style="width:34%">诱发方法</th><th>提示</th></tr>
<tr><td>被动内翻牵拉痛</td><td>第 5 跖骨应力骨折</td></tr>
<tr><td>跟骨挤压试验</td><td>跟骨应力骨折</td></tr>
<tr><td>单足跳试验</td><td>筛查足踝应力骨折</td></tr>
<tr><td>踮脚痛 + 高弓内翻</td><td>也要怀疑</td></tr></table>
<p class="note">不少运动员症状不明显，X 线也可以正常，所以对高危因素要保持警觉</p>''')

page(1, '应力骨折：影像怎么选', 'X 线正常不等于没事', f'''
{row(F('71_4', '第 2 跖骨干骨膜反应（应力骨折）'), F('71_5', '舟骨应力骨折 CT：a 轴位，b 矢状位'), F('71_6', 'MRI T2：舟骨“胡桃夹”区的应力反应'))}
<div class="stats"><div class="hot"><b>87%</b><span>X 线假阴性率可高达</span></div><div><b>1–2 天</b><span>MRI 可见骨髓水肿</span></div><div><b>43%</b><span>无症状跑者 MRI 有骨水肿</span></div></div>
<table class="tbl"><tr><th style="width:18%">方法</th><th>特点</th></tr>
<tr><td>X 线</td><td>首选；负重正、侧、斜位。前 2–3 周常看不到，早期仅骨膜增厚或细微透亮区，后期见骨膜反应和骨痂</td></tr>
<tr><td>CT</td><td>显示骨折线、确认完全骨折、随访愈合；看骨折线优于 MRI</td></tr>
<tr><td>MRI</td><td>敏感、特异，能看骨折前的应力反应并分级：1 级 STIR 改变；2 级加 T2；3 级加 T1、无骨折线；4 级见骨折线</td></tr>
<tr><td>骨扫描</td><td>敏感但特异性低，不作首选；三相均阳性支持骨折</td></tr></table>
<p class="note">影像要与查体对照。临床怀疑时，先 CT 找骨折线，CT 阴性再用 MRI 看有无应力反应</p>''')

page(1, '高危部位与第 5 跖骨', '高危的愈合慢、易不愈合、易再断', f'''
{row(F('71_7', 'a 第 5 跖骨近端骨折分区：1 区撕脱，2 区 Jones 骨折，3 区应力骨折；b 典型 3 区应力骨折'), F('71_9', '国家队足球运动员第 5 跖骨应力骨折：a 双应力骨折线，b、c 固定后 2.5 个月'))}
<table class="tbl"><tr><th style="width:18%">分级</th><th>部位</th></tr>
<tr><td>高危</td><td>内踝、距骨颈、舟骨中央背侧、第 5 跖骨近端、拇趾籽骨</td></tr>
<tr><td>低危</td><td>跟骨、骰骨、楔骨、外踝</td></tr></table>
{two(box('第 5 跖骨', '2379 名精英男足球员中，应力骨折 <b>78%</b> 在第 5 跖骨。2、3 区位于腓骨短肌止点与骨干血供之间的<b>血供分水岭</b>，容易延迟愈合。Torg 分型：1 型急性，2 型延迟愈合（有骨膜反应），3 型不愈合。'),
     box('处理倾向', '高危部位或有移位的，运动员多倾向早期外科固定；Torg 2、3 型或移位 &gt; 2 mm 也倾向外科处理。固定后再骨折在部分报道中可达 10–30%，与体重大和 2、3 区骨折有关。'))}''')

page(1, '第 2 跖骨、舟骨和其他部位', '各有好发的运动项目', f'''
{row(F('71_10', 'MRI T1：距骨体应力骨折'), F('71_11', 'MRI T1：骰骨应力骨折'))}
<table class="tbl"><tr><th style="width:18%">部位</th><th>要点</th></tr>
<tr><td>第 2 跖骨</td><td>跖骨中好发，其次第 3、第 5 跖骨基底、第 4、第 1。近端多见于芭蕾<b>足尖站立</b>，也见于跑者。第 1 跖骨短而活动大、第 2 跖骨偏长被认为相关。基底骨折难与 Lisfranc 关节滑膜炎区分，且易延迟愈合；远端预后好</td></tr>
<tr><td>舟骨</td><td>可占足踝应力骨折的 35%；见于短跑、跳跃、网球等爆发蹬地项目。中 1/3 血供差，属高危。Saxena 分型：1 型仅背侧皮质，2 型延入骨体，3 型双皮质断裂</td></tr>
<tr><td>内踝</td><td>少见，占全部应力骨折 0.6–4.1%，多见于高水平跑者</td></tr>
<tr><td>籽骨</td><td>以<b>内侧籽骨</b>多见，X 线难读，怀疑时做 CT。二分籽骨易被当成骨折，但常为双侧（可达 75%）、边缘光滑</td></tr></table>
<p class="note">足球中尤其要问训练安排和场地有没有变化，这是重要危险因素</p>''')

# ================= 三、神经源性足 =================
page(2, '神经源性高弓足：想到 CMT', '先看是不是“走不稳的高弓足”', f'''
<div class="stats"><div class="hot"><b>94%</b><span>CMT 患者会出现足部畸形</span></div><div><b>约 60%</b><span>出现足下垂或马蹄足</span></div><div><b>约 90%</b><span>步态以跖屈肌不足为主</span></div></div>
<table class="tbl"><tr><th style="width:26%">肌力失衡</th><th>结果</th></tr>
<tr><td>胫前肌弱</td><td>腓骨长肌无对抗 → 第 1 跖列跖屈 → <b>高弓</b>；走路足下垂、绊脚，迈大步</td></tr>
<tr><td>腓骨短肌弱</td><td>后足无法外翻 → 反复崴脚、骨折</td></tr>
<tr><td>趾长伸肌代偿</td><td>替胫前肌背伸 → <b>爪形趾</b></td></tr>
<tr><td>胫前肌与跟腱失衡</td><td>可先出现马蹄足</td></tr></table>
{two(box('查体要点', '远端肌无力、萎缩；踝、膝反射减弱；两点辨别觉和振动觉下降，但感觉丢失比运动轻。<b>长度依赖</b>：长神经先受累、更重，下肢早于上肢。'),
     box('不同年龄', '幼儿：运动发育迟缓、踮脚走、常绊倒摔跤（需与脑瘫、肌病区分）。大一些的孩子：跑得慢、反复伤踝、运动跟不上。'))}
<p class="note">神经源性足典型表现：高弓、程度不等的后足内翻、第 1 跖列跖屈、爪形趾。确认依靠肌电图 / 神经传导（区分脱髓鞘与轴索型）、基因检测和家族史</p>''')

page(2, 'Morton 神经瘤：别轻易下结论', '只有一个趾蹼、没有别的诊断时才考虑', f'''
<div class="stats"><div class="hot"><b>4:1</b><span>女:男，平均 50 岁</span></div><div><b>66%</b><span>在第 3 趾蹼（第 2 趾蹼 32%）</span></div><div><b>21%</b><span>双侧发生</span></div></div>
{two(box('典型表现', '前足、足趾<b>烧灼样、针刺样</b>痛，可有麻木，偶向小腿放射；夜间明显，揉一揉、<b>脱掉鞋</b>会好些。跖骨头本身一般不痛。高跟鞋、长时间行走跑步下蹲、前足脂肪垫萎缩都有关。'),
     box('为什么多在第 3 趾蹼', '这里的趾神经同时接受足底内侧和外侧神经的分支，受到的牵拉更大。滑膜炎、腱鞘囊肿、外伤肿胀等占据空间的因素都会增加风险。'))}
<table class="tbl"><tr><th style="width:30%">方法</th><th>要点</th></tr>
<tr><td>Mulder 征</td><td>一手横向挤紧跖骨，另一手在趾蹼加压：疼痛 + 可触及的弹响；敏感度 94–98%</td></tr>
<tr><td>压迫试验</td><td>在跖骨头之间向上按压，诱发压痛和麻刺感</td></tr>
<tr><td>局部麻醉试验</td><td>跖骨间韧带下方注入 2 mL 利多卡因，疼痛暂时缓解支持诊断</td></tr>
<tr><td>超声 / MRI</td><td>超声敏感度 90%、特异度 88%；MRI 93%、68%。只在临床不确定或多个趾蹼受累时做，首选超声</td></tr></table>
<p class="note">这个病可能被过度诊断。多个趾蹼都痛时，更应想到神经本身的问题、跖趾关节滑膜炎、关节不稳或 Freiberg 病</p>''')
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
