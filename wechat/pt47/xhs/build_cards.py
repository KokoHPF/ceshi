#!/usr/bin/env python3
"""肌骨查体⑲ 足的解剖、力学与活动度 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 64–66 章。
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


SECS = ['足骨与关节','运动术语与力学','活动度测量']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑲</em></span><span class="issue">足的解剖、力学与活动度</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 64–66 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>19<small>期</small></div></div>
  <div class="cv-topic">足　·　解剖、运动术语与活动度</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('64_2')}"><img src="{b64('65_5')}"></div>
  <div class="cv-row3"><img src="{b64('65_4')}"><img src="{b64('66_2')}"><img src="{b64('64_3')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>26 块骨</div><div><b>02</b>距下与跗横关节</div><div><b>03</b>韧带与肌肉</div>
    <div><b>04</b>运动术语</div><div><b>05</b>前足与足趾</div><div><b>06</b>手机测角</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、解剖 =================
page(0, '26 块骨：后足、中足、前足', '第 2 跖骨基底像“拱心石”', f'''
{row(F('64_2', '足骨背面观：1 舟骨 2 骰骨 3–5 内、中、外侧楔骨 6 第 1 跖骨 7 第 2 跖骨 8 第 5 跖骨粗隆 9 拇趾近节 10 小趾近节'))}
<table class="tbl"><tr><th style="width:18%">分区</th><th style="width:34%">骨</th><th>要点</th></tr>
<tr><td>后足</td><td>距骨、跟骨</td><td>与踝协同；距下、距舟、跟骰关节合起来负责内翻、外翻</td></tr>
<tr><td>中足</td><td>舟骨、骰骨、3 块楔骨</td><td>中间楔骨较短（比内侧短约 8 mm、比外侧短约 4 mm）</td></tr>
<tr><td>前足</td><td>5 块跖骨、14 块趾骨</td><td>拇趾 2 节，其余 3 节</td></tr></table>
{two(box('两条“关节线”', '<b>Chopart 关节</b>（跗横关节）：距舟 + 跟骰，后足与中足之间。<b>Lisfranc 关节</b>（跗跖关节）：楔骨、骰骨与 5 个跖骨基底之间。'),
     box('跖骨特点', '第 1 跖骨短而粗；第 5 跖骨短而细；第 2 跖骨长。第 2 跖骨基底嵌在内、外侧楔骨之间，像<b>拱心石</b>锁住中足。'))}''')

page(0, '距下关节和跗横关节', '距骨头像“足的髋臼”里的股骨头', f'''
{row(F('64_3', '足骨底面观：1 舟骨 2 骰骨 3–5 楔骨 6 第 1 跖骨 7 第 2 跖骨 8 第 5 跖骨粗隆'))}
{two(box('距骨', '鞍形，分头、颈、体，<b>没有肌腱附着</b>；距骨顶前宽后窄。外侧突支撑外侧关节面；后方有拇长屈肌腱沟。'),
     box('跟骨', '大的跗骨。外侧有腓骨滑车，分隔腓骨短肌（上）和长肌（下）；内侧载距突托住距骨头。<b>跗骨窦</b>开口在外踝前下方约 1 cm。后关节面倾角约 65.5°（55–75°）。'))}
<table class="tbl"><tr><th style="width:26%">关节</th><th>要点</th></tr>
<tr><td>距下关节</td><td>后部距跟关节 + 前部距跟舟关节，中间隔着骨间韧带和跗骨窦。距跟舟关节被称为“足髋臼”：距骨头是“股骨头”，跟骨、舟骨和弹簧韧带围成“髋臼”</td></tr>
<tr><td>活动</td><td>三平面联动：内翻（跖屈 + 旋后 + 内收）约 25–30°，外翻（背伸 + 旋前 + 外展）约 5–10°</td></tr>
</table>''')

page(0, '中足、前足的关节：三柱与足趾', '外侧柱活动大，中间柱稳', f'''
<table class="tbl"><tr><th style="width:18%">三柱</th><th style="width:40%">组成</th><th>矢状面活动</th></tr>
<tr><td>内侧柱</td><td>第 1 跖骨 + 内侧楔骨</td><td>约 3.5 mm，个体差异大</td></tr>
<tr><td>中间柱</td><td>中、外侧楔骨 + 第 2、3 跖骨</td><td>约 <b>0.6 mm</b>，第 2 跖骨基底嵌入，稳定</td></tr>
<tr><td>外侧柱</td><td>骰骨 + 第 4、5 跖骨</td><td>可达 <b>13 mm</b>，适应不平路面</td></tr></table>
<div class="stats"><div class="hot"><b>74°</b><span>拇趾跖趾关节屈伸范围</span></div><div><b>105→95°</b><span>第 2 到第 5 趾跖趾屈伸</span></div><div><b>46°/31°</b><span>拇趾趾间屈/伸</span></div></div>
{two(box('拇趾跖趾关节', '第 1 跖骨头底面有嵴，两侧沟里各卧一块<b>籽骨</b>。可屈伸、内收外展和轴向旋转，屈伸幅度大。'),
     box('小趾跖趾关节', '跖骨头竖着比横着大，近节趾骨关节面相对小，像肩关节一样<b>不太稳</b>。趾间关节是铰链关节，更稳但活动小，小趾趾间伸直到 0°。'))}
<p class="note">楔舟关节虽有三个关节面，却是一个整体关节，参与旋前旋后和屈伸，活动度从内向外递减</p>''')

page(0, '韧带：弹簧韧带、Lisfranc 韧带', '纵弓靠几条韧带一起撑', f'''
{side(row(F('64_9', '中足背侧韧带：1 背侧楔舟韧带 2 背侧骰舟韧带 3 背侧楔间韧带 4、6 背侧楔跖韧带 5 背侧骰楔韧带 7 跖间韧带'), cls='v w420'),
      box('距跟之间', '<b>颈韧带</b>是连接距骨和跟骨的强韧带，位于跗骨窦前内；跗骨管韧带（骨间距跟韧带）呈扁平斜带。两者合称距下“交叉韧带”。') +
      box('弹簧韧带复合体', '由上内侧和下跟舟韧带组成，托住距骨头下方没有骨性支撑的部分；外侧束强。与三角韧带浅层前部、长足底韧带、足底腱膜一起，是<b>纵弓主要的静力稳定结构</b>。'))}
{two(box('Lisfranc 韧带', '从内侧楔骨外侧面斜向第 2 跖骨基底内侧下半，高约 1 cm、厚约 0.5 cm，是三条骨间楔跖韧带中强的。第 1、2 跖骨基底之间<b>没有</b>背侧或足底韧带相连。'),
     box('其他', '分歧韧带呈 Y 形，从跟骨到舟骨和骰骨。长足底韧带跨跟骰关节，浅层分 4 束到第 2–5 跖骨基底。拇外翻时籽骨<b>跟着近节趾骨</b>走，而不是跟着跖骨头。'))}''')

page(0, '肌肉：四个间室与足底四层', '记住谁止在哪儿', f'''
<table class="tbl"><tr><th style="width:18%">外在肌</th><th style="width:36%">肌肉</th><th>止点与作用</th></tr>
<tr><td>前间室</td><td>胫前肌、趾长伸肌、拇长伸肌、第三腓骨肌</td><td>胫前肌止内侧楔骨和第 1 跖骨底，背伸、内翻；伸肌伸趾</td></tr>
<tr><td>外侧间室</td><td>腓骨长肌、腓骨短肌</td><td>共用腱鞘走外踝后方；短肌止第 5 跖骨基底，<b>长肌绕足底止第 1 跖骨基底</b>；外翻，辅助跖屈</td></tr>
<tr><td>后浅间室</td><td>腓肠肌、比目鱼肌、跖肌</td><td>合成跟腱，跖屈</td></tr>
<tr><td>后深间室</td><td>胫后肌、拇长屈肌、趾长屈肌</td><td>胫后肌止舟骨等多处，跖屈、内收、内翻</td></tr></table>
<table class="tbl"><tr><th style="width:18%">足底层次</th><th>肌肉</th></tr>
<tr><td>第 1 层</td><td>拇展肌、趾短屈肌、小趾展肌</td></tr>
<tr><td>第 2 层</td><td>足底方肌、蚓状肌，以及拇长屈肌腱和趾长屈肌腱（两腱在中足交叉，称 Henry 结）</td></tr>
<tr><td>第 3 层</td><td>拇短屈肌、拇收肌（斜头、横头）、小趾短屈肌</td></tr>
<tr><td>第 4 层</td><td>7 块骨间肌：4 块背侧外展，3 块足底内收</td></tr></table>
<p class="note">足背主要是趾短伸肌，起于跟骨上面。外在肌腱进入足部前，前方经上、下伸肌支持带，后方分别绕内踝、外踝后方</p>''')

# ================= 二、运动术语与力学 =================
page(1, '足的运动术语：先统一说法', '旋前、旋后是三平面的复合运动', f'''
{row(F('65_2', '水平面：外展（左）与内收（右）'), F('65_3', '矢状面：背伸（左）与跖屈（右）'))}
{row(F('65_4', '冠状面：外翻（左）与内翻（右）'), F('65_5', '三平面：旋前（左）与旋后（右）'))}
{box('三平面复合', '<b>旋前 = 背伸 + 外展 + 外翻</b>；<b>旋后 = 跖屈 + 内收 + 内翻</b>。单看一个平面容易记混，描述畸形时要说清是哪个平面。')}
<p class="note">各学会对哪个词算单平面、哪个算三平面说法不一，记录时注明所用定义即可</p>''')

page(1, '距下关节和中足的“力臂”', '肌腱离轴越远，力矩越大', f'''
{side(row(F('65_7', '中足运动轴与肌腱：TA 胫前肌，EHL 拇长伸肌，EDL 趾长伸肌，PT 第三腓骨肌，PL/PB 腓骨长短肌，TS 跟腱，FHL 拇长屈肌，FDL 趾长屈肌，TP 胫后肌'), cls='v w420'),
      box('距下关节', '三条功能轴，三维运动。旋后 25–30°、旋前 5–20°，合计约 <b>30–50°</b>。跗骨联合或严重后方撞击时足很难摆到旋后位，两侧一比就清楚。') +
      box('谁内翻、谁外翻', '胫后肌、趾长屈肌走在轴内侧，负责<b>内翻</b>；腓骨肌走外侧，负责<b>外翻</b>。足着地后，外翻肌带小腿内旋，内翻肌带小腿外旋。蹬离期足趾抓地、拉紧足底腱膜，锁住足的各关节。'))}''')

page(1, '前足和足趾：角度与杠杆', '籽骨让拇趾屈得更有力', f'''
{side(row(F('65_8', '拇长伸肌腱（EHL）位置：右为正常，左为拇外翻时腱向外移位'), cls='v w300'),
      box('拇外翻时', '正常拇长伸肌腱走在跖趾、趾间关节中央；拇外翻时<b>向外偏移</b>，变成内收拇趾的力量，把第 1 跖骨头推向内侧，跖骨随之内翻，畸形越拉越重。') +
      box('籽骨的作用', '把足底内在肌从跖趾关节轴上“垫开”，加大屈曲力臂，所以跖趾屈力大于伸力；还防止全足着地时趾间关节过伸。只去一块影响不大，两块都去掉会屈力下降、拇趾翘起。'))}
<table class="tbl"><tr><th style="width:30%">跖骨</th><th>与水平面的倾角</th></tr>
<tr><td>第 1</td><td>18–25°</td></tr><tr><td>第 2</td><td>15°</td></tr><tr><td>第 3</td><td>10°</td></tr><tr><td>第 4 / 第 5</td><td>8° / 5°</td></tr></table>
<p class="note">倾角被打乱被认为是跖骨痛的重要原因。蹬离初期，前足运动轴斜行（与第 2–5 跖骨头连线约成 62°），随后移到第 1、2 跖骨头</p>''')

# ================= 三、活动度 =================
page(2, '用手机量踝的活动度', '和量角器结果差不多', f'''
{row(F('66_2', '手机倾角仪测踝：贴在足底或胫骨前方'), F('66_3', '通用量角器'), F('66_1', '手机加速度计的三个轴'))}
<div class="stats"><div><b>62.79°</b><span>量角器测跖屈均值</span></div><div class="hot"><b>62.96°</b><span>手机应用测跖屈均值</span></div><div><b>100 人</b><span>两种方法无显著差异</span></div></div>
{two(box('量角器怎么放', '支点在<b>外踝</b>，固定臂沿腓骨，活动臂沿第 5 跖骨干。数字倾角仪或手机则贴在足底、与足底平行。手机测跖屈：坐位伸膝、足伸出床外，校准后主动跖屈。'),
     box('负重背伸（WBDF）', '站立、足底贴地，屈膝把重心前移使踝背伸，手机贴在胫骨结节下方的胫骨前面。<b>两侧都测</b>，不对称本身就是受伤危险因素。背伸减少会限制膝和躯干动作，增加落地时膝外翻。'))}
<p class="note">手机内置加速度计、陀螺仪、磁力计，可直接读角度或在照片上叠加量角器。使用前要熟悉应用、按说明校准；也方便受检者自己记录变化</p>''')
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
