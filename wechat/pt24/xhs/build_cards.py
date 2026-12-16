#!/usr/bin/env python3
"""常见肌肉问题的手法处理 ⑧ 足踝力量与平衡 —— 图文卡片（1080×1440）。
内容整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（Soft Tissue Therapy for the Lower Limb, Human Kinetics 2025）第 9 章。
照片为原书图按图框裁切、未改动（本章图中无英文标注）。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64
from PIL import Image

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []


def src(n): return os.path.join(WORK, f'fig9_{n}.png')


def b64(n): return 'data:image/png;base64,' + base64.b64encode(open(src(n), 'rb').read()).decode()


def asp(n):
    w, h = Image.open(src(n)).size; return w / h


def F(n, cap, no=None):
    return (n, cap, no or n.replace('zh', ''))


def row(*figs, cls=''):
    sa = sum(asp(f[0]) for f in figs); gaps = 22 * (len(figs) - 1)
    inner = ''.join(f'<figure style="flex:{asp(f[0]):.4f} 1 0"><img src="{b64(f[0])}"><figcaption><b>图 9.{f[2]}</b><i>｜</i>{f[1]}</figcaption></figure>' for f in figs)
    return f'<div class="frow {cls}" style="--sa:{sa:.4f};--gp:{gaps}px">{inner}</div>'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><span>{i+1}</span><div>{t}</div></li>' for i, t in enumerate(items)) + '</ol>'


def box(label, html, kind=''):
    return f'<div class="box {kind}"><b class="lab">{label}</b>{html}</div>'


def side(fig_html, text_html, rev=False):
    return f'<div class="side{" rev" if rev else ""}">{fig_html}<div class="txt">{text_html}</div></div>'


def two(a, b): return f'<div class="two"><div class="col">{a}</div><div class="col">{b}</div></div>'


SECS = ['踝部力量怎么测', '跖屈肌', '背屈肌', '外翻与内翻肌', '平衡训练', '功能训练与足趾']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">常见肌肉问题的手法处理<em>⑧</em></span><span class="issue">足踝力量与平衡</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 约翰逊《下肢软组织疗法》第 9 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">下肢软组织疗法 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">常见肌肉问题的<br>手法处理</div><div class="cv-no"><small>第</small>8<small>期</small></div></div>
  <div class="cv-topic">手法之外　·　足踝力量与平衡</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('3a')}"><img src="{b64('5')}"><img src="{b64('12')}"><img src="{b64('15')}"></div>
  <div class="cv-row3"><img src="{b64('9b')}"><img src="{b64('16a')}"><img src="{b64('17')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>踝部力量怎么测</div><div><b>02</b>跖屈肌</div><div><b>03</b>背屈肌</div>
    <div><b>04</b>外翻与内翻肌</div><div><b>05</b>平衡训练</div><div><b>06</b>功能训练与足趾</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 约翰逊《下肢软组织疗法》2025 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、怎么测 =================
page(0, '踝的四个方向，都要练', '只练提踵，是很常见的误区', f'''
<table class="tbl"><tr><th style="width:24%">动作</th><th>主要做什么</th><th style="width:22%">力量需求</th></tr>
<tr><td>跖屈（绷脚）</td><td>走路蹬地、踮脚时，要把<b>整个身体</b>抬起来</td><td><mark>大得多</mark></td></tr>
<tr><td>背屈（勾脚）</td><td>走路时把脚尖抬起一点，<b>免得绊地</b></td><td>较小</td></tr>
<tr><td>外翻、内翻</td><td>小幅动作，维持踝的稳定</td><td>更小</td></tr></table>
{box('常见误区', '只练跖屈肌。其实踝周围的肌肉<b>一起</b>维持关节稳定，对<mark>平衡</mark>都很重要。', 'warn')}
{two(box('谁会变弱', '下肢受伤、生病后长期不动，踝周围肌肉普遍无力；<b>不能用踝的时间越久，越弱、恢复越慢</b>。'),
     box('适合哪些问题', '踝扭伤、跟腱病、踝骨折、踝僵硬、足底筋膜炎、足部僵硬；小腿拉伤、紧张、抽筋，胫骨内侧疼痛，胫骨前肌和腓骨肌紧张。'))}
{box('小腿抽筋', '快速缓解：收缩它的拮抗肌<b>背屈肌</b>（勾脚）。容易小腿抽筋的人，背屈肌那一节很有用。')}''')

page(0, '踝部力量怎么测', '对着阻力做一个方向的动作', f'''
<div class="stats"><div><b>自重</b><span>踮脚、提踵</span></div><div><b>弹力带</b><span>坐着、躺着都能用</span></div><div class="hot"><b>墙 / 手</b><span>对着墙推，或你用手给阻力</span></div></div>
<p class="tight">选哪种阻力，取决于你估计对方<b>有多弱</b>，以及他的整体健康状况。</p>
{two(box('例子：严重崴脚后', '让对方<b>坐着踮脚</b>，问踝是否无力；或俯卧、仰卧在床上绷脚，你用手给阻力，看两侧差别。'),
     box('别让他做单腿提踵', '这时几乎肯定做不到，<span class="red">还会打击信心</span>；平衡也可能跟不上。', 'warn'))}
{two(box('从易到难', '本期动作尽量按<b>从易到难</b>排列：测试时可以从头一个动作开始，一般不会从末尾那个开始测。'),
     box('例外：比目鱼肌撕裂', '屈膝提踵时，比目鱼肌要出更多力。所以比目鱼肌撕裂后，<b>直腿双脚提踵</b>反而比<b>屈膝双脚提踵</b>更容易。'))}''')

# ================= 二、跖屈肌 =================
page(1, '跖屈肌：从坐着踮脚开始', '长期制动后，踝很弱、平衡很差时的起点', f'''
{row(F('1', '坐着抬脚跟，阻力很小', '1'), F('2', 'a 从勾脚开始；b 对着弹力带轻轻绷脚', '2'))}
{two(box('为什么从这里开始', '只需要抬起<b>小腿和部分大腿</b>的重量：多数人做得到；<b>不必两侧同时做</b>；<b>不需要平衡</b>。是很稳妥的起点。'),
     box('进阶', '双手放在膝上、身体稍前倾，用<mark>自身体重</mark>加阻力。'))}
{box('弹力带', '先<b>勾脚</b>，再对着弹力带<b>绷脚</b>。坐在地上或椅子上都可以。')}''')

page(1, '跖屈肌：站着提踵', '先扶着椅子，双脚一起踮', f'''
{row(F('3a', 'a 中立位', '3'), F('3b', 'b 脚尖朝内', '3'), F('3c', 'c 脚尖朝外', '3'))}
{two(box('用自重更有效', '但也更有挑战，先<b>扶着椅子</b>保持平衡，双脚一起踮起。'),
     box('脚尖方向', '脚尖朝内或朝外，感觉会<b>不一样</b>。'))}
{box('什么时候才单腿', '能<mark>舒服、不痛</mark>地做双脚提踵之后，再练单腿提踵。', 'warn')}
<h3>提踵的进阶</h3>
<div class="flow"><span>坐着踮脚</span><i>→</i><span>弹力带绷脚</span><i>→</i><span>扶椅双脚提踵</span><i>→</i><span>单脚提踵</span></div>
{box('为什么要站着练', '走路蹬地、踮脚时，跖屈肌要把<b>整个身体</b>抬起来；站着用自重练，更贴近它在日常里干的活。')}''')

page(1, '比目鱼肌与离心提踵', '屈膝提踵，比目鱼肌要多出力', f'''
{row(F('4', '屈膝提踵，加强比目鱼肌', '4'), F('5', 'a 先踮起；b 慢慢把脚跟降到台阶以下', '5'))}
{two(box('屈膝 vs 直腿', '屈膝时比目鱼肌比直腿时<b>出力更多</b>；适合比目鱼肌拉伤后的训练，也能看看比目鱼肌<b>有没有力量差</b>。'),
     box('离心提踵', '踝部恢复常用。需要台阶，<b>尽量有扶手</b>；脚尖下可垫小毛巾，也可不垫。'))}
{two(box('怎么做', '从<b>踮脚</b>开始，<mark>慢慢</mark>把脚跟降到<b>台阶平面以下</b>，到勾脚位。'),
     box('为什么更难', '下降时小腿肌肉做<b>离心收缩</b>，比绷脚（向心收缩）更有挑战。'))}''')

# ================= 三、背屈肌 =================
page(2, '背屈肌：勾脚有力', '坐着或躺着，用另一只脚压住，勾脚', f'''
{row(F('6', 'a 用对侧脚压住踝；b 下面的脚往上勾', '6'), F('8', '用脚跟走路', '8'))}
{row(F('7', '仰卧弹力带勾脚', '7'))}
{two(box('自己给阻力', '坐或躺，用<b>另一只脚</b>压住踝，下面的脚努力往上勾。做不动就改用<b>弹力带</b>，仰卧往往效果更好；带子拴牢，或请人拉着。'),
     box('能负重时', '试着<b>用脚跟走路</b>。收缩背屈肌也是快速缓解<mark>小腿抽筋</mark>的方法。'))}''')

# ================= 四、内外翻 =================
page(3, '外翻肌：外侧崴脚后必练', '外翻幅度小，多数人做起来比勾绷脚更难', f'''
{row(F('9a', 'a 双脚交叉，互相给阻力', '9'), F('9b', 'b 弹力带套在双脚', '9'))}
<div class="stats"><div class="hot"><b>2022</b><span>Wagemans 等系统综述</span></div><div><b>再受伤</b><span>训练能降低外侧踝扭伤后再伤的风险</span></div><div><b>内容？</b><span>怎样的方案更好，证据还不够</span></div></div>
{two(box('双脚一起做更好', '单脚也能练外翻肌，但<b>双脚一起</b>做简单得多，不管原来力量如何都容易上手。'),
     box('怎么做', '躺着或坐着，双脚在踝处<b>交叉</b>，互相顶着做外翻；或者把弹力带<b>套在两只脚上</b>往外撑。'))}''')

page(3, '内翻肌：帮着维持平衡', '内翻活动度比勾绷小，很多人觉得难做', f'''
{row(F('10', '弹力带套在脚上，对着阻力内翻', '10'))}
{two(box('为什么要练', '内翻肌对<b>平衡</b>有贡献，加强它们理由很充分。'),
     box('怎么做', '弹力带绕在脚上，对着阻力<b>把脚往内翻</b>。坐在地上、椅子上或床上都可以。'))}
<table class="tbl"><tr><th>方向</th><th>简单做法</th><th>加难度</th></tr>
<tr><td>跖屈</td><td>坐着踮脚</td><td>站立双脚 → 单脚提踵；离心提踵</td></tr>
<tr><td>背屈</td><td>对侧脚给阻力</td><td>弹力带；脚跟走路</td></tr>
<tr><td>外翻</td><td>双脚交叉互顶</td><td>弹力带套双脚</td></tr>
<tr><td>内翻</td><td>弹力带</td><td>—</td></tr></table>''')

# ================= 五、平衡 =================
page(4, '平衡：用单腿站来测', '不只是踝受伤，膝、髋有问题时平衡也会变差', f'''
{side(row(F('11', '单腿站，测试并改善平衡', '11'), cls='v w300'),
      '<ol class="steps">' +
      '<li><span>1</span><div>双脚与<b>髋同宽</b>站立</div></li>' +
      '<li><span>2</span><div>重心移到<b>健侧</b>腿，膝稍屈</div></li>' +
      '<li><span>3</span><div>另一只脚离地，不必抬高，但<b>别碰到支撑腿</b></div></li>' +
      '<li><span>4</span><div>计时；做 3 次取<mark>平均</mark>，记在日记里</div></li>' +
      '<li><span>5</span><div>再换<b>患侧</b>做</div></li></ol>')}
{two(box('平衡差的两种表现', '患侧<b>站不住</b>或时间明显缩短；或者能站，但<b>晃得厉害、要靠手臂</b>撑着。'),
     box('练后有点酸', '单腿站也在练腿部力量，之后 <b>2 天</b>内腿有些酸是正常的。'))}
{box('闭眼更难', '眼睛帮我们保持平衡，<b>闭眼</b>做难度更高。旁边要有能扶的<b>桌面或椅背</b>；稳不稳妥，要你自己判断。', 'warn')}''')

page(4, '平衡怎么进阶', '常见错误：进阶太快，过早上平衡板', f'''
{side(row(F('12', '“时钟”练法', '12'), cls='v w420'),
      box('别急着上平衡板', '晃板用得太早会<span class="red">增加再受伤风险</span>。能在各种<b>静态坡面和地面</b>上站稳以后再用。', 'warn') +
      box('“时钟”练法', '想象站在地上一个<b>钟面中央</b>，患侧腿支撑，用健侧脚尖去点各个钟点。脚越离开中线，越难保持平衡。'))}
<div class="stages">
 <div class="st k"><b>平地单腿站</b><p>先站稳，计时</p></div>
 <div class="st t"><b>缓坡</b><p>面朝上坡、下坡、侧对坡，<b>受力点各不同</b></p></div>
 <div class="st r"><b>不同地面</b><p>木地板 → 厚地毯 → 卷起的毛巾</p></div>
</div>
{box('为什么要练平衡', '下肢停用后，肌肉退化，丢的不只是力量还有平衡。平衡差会<b>增加受伤风险</b>，对老年人和<mark>骨质疏松</mark>的人尤其要紧：跌倒可能就骨折。')}''')

# ================= 六、功能与足趾 =================
page(5, '把平衡练进日常', '力量和平衡结合，更接近日常用踝的方式', f'''
{row(F('13', '一前一后站，重心前后移', '13'), F('14', '像走钢丝一样走直线', '14'), F('15', '双脚与髋同宽，重心左右移', '15'))}
{two(box('日常就能练', '刷牙、梳头时<b>单腿站</b>。对有些人太难，就先做下面这些。'),
     box('前后移重心', '一脚在前，身体前后摆，重心先到前腿再到后腿；<b>前后腿要轮换</b>，先放哪条腿无所谓。'))}
<div class="flow"><span>前后移重心</span><i>→</i><span>左右移重心</span><i>→</i><span>走直线</span><i>→</i><span>单腿前倾等多方向</span></div>
{two(box('走钢丝', '前后移重心做熟了，可以进阶到像<b>走钢丝</b>一样沿直线走。'),
     box('换个姿势就是新动作', '在不同姿势下加入动作，比如<b>单腿站着身体前倾</b>，都能同时练力量和平衡。'))}''')

page(5, '足与脚趾的力量', '很多踝部动作，其实也练到了脚', f'''
{row(F('16a', 'a 起始：勾脚，弹力带贴着脚底', '16'), F('16b', 'b 结束：脚趾对着带子屈', '16'))}
{side(row(F('17', '用脚趾抓起小毛巾', '17'), cls='v w420'),
      box('扁平足', '这些动作对足内翻、足外翻、高弓足的足形<b>作用很小</b>，但可能<mark>对扁平足有帮助</mark>。') +
      box('夹臀提足弓', '赤脚、双脚与髋同宽，<b>收紧臀部</b>，会看到足内侧纵弓抬起来。'))}
{two(box('弹力带屈趾', '加强胫骨后肌和长屈趾肌：先勾脚，带子沿脚底拉紧，脚趾对着它<b>往下屈</b>。'),
     box('脚趾小游戏', '用脚趾打绳结、夹衣夹、和别人传笔、捡小东西放进纸杯、把小圈套到杆上。常用于柔软型扁平足，<b>证据很少</b>，但有人觉得好玩；从<b>抓毛巾</b>开始。'))}''')

page(None, '本期回顾', '原书章末 5 个问题', f'''
<ol class="steps">
<li><span>1</span><div>坐着提踵，对踝无力、平衡差的人有哪三个好处？<br><b>多数人做得到；不必两侧同时做；不需要平衡。</b></div></li>
<li><span>2</span><div>用脚跟走路练的是哪组肌肉？<br><b>踝背屈肌。</b></div></li>
<li><span>3</span><div>为什么外翻训练双脚一起做更好？<br><b>简单得多，力量弱也容易上手。</b></div></li>
<li><span>4</span><div>单腿站测试，哪两点提示平衡差？<br><b>站不住或时间明显缩短；晃得厉害、要靠手臂。</b></div></li>
<li><span>5</span><div>原书提到哪些锻炼脚趾的小游戏？<br><b>脚趾打绳结、夹衣夹、传笔、捡小东西、套圈、抓毛巾。</b></div></li>
</ol>
<div class="redlines">
<div><b>只练提踵</b><p>背屈、内外翻同样要练</p></div>
<div><b>太早单腿提踵</b><p>双脚不痛、轻松了再进阶</p></div>
<div><b>太早上平衡板</b><p>先在坡面、软垫上站稳</p></div>
<div><b>闭眼单腿站</b><p>旁边没东西可扶就别做</p></div>
</div>
{box('来源与说明', '整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（人体运动出版社，2025）第 9 章。照片按原书图框裁切、未改动，原书注明由 Rehabmypatient.com 的 Tim Allardyce 提供。原书受版权保护，本卡片为读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体动作请在专业人员指导下进行。')}''')

EXTRA = '''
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
