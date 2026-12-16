#!/usr/bin/env python3
"""常见肌肉问题的手法处理 ⑩ 体态评估·背面 —— 图文卡片（1080×1440）。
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


SECS = ['骨盆边缘与坐骨', '髂后上棘与臀横纹', '骨盆旋转与髋内旋', '膝后侧与小腿中线', '跟腱、足外翻与内翻', '足的朝向']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">常见肌肉问题的手法处理<em>⑩</em></span><span class="issue">体态评估·背面</span></header>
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
  <div class="cv-head"><div class="cv-title">常见肌肉问题的<br>手法处理</div><div class="cv-no"><small>第</small>10<small>期</small></div></div>
  <div class="cv-topic">下肢体态评估　·　背面观</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('23')}"><img src="{b64('26')}"></div>
  <div class="cv-row3"><img src="{b64('20')}"><img src="{b64('32')}"><img src="{b64('33')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>骨盆边缘与坐骨</div><div><b>02</b>髂后上棘与臀横纹</div><div><b>03</b>骨盆旋转与髋内旋</div>
    <div><b>04</b>膝窝与小腿</div><div><b>05</b>跟腱与足跟</div><div><b>06</b>足的朝向</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 约翰逊《下肢软组织疗法》2025 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、骨盆 =================
page(0, '骨盆边缘：用手摸比用眼看准', '蹲在对方身后，双手轻放腰间', f'''
{row(F('17', 'a 骨盆中立　b 骨盆右侧抬高', '17'))}
<ol class="steps grid">
<li><span>1</span><div>蹲或坐在对方<b>身后</b>，双手轻放在腰两侧</div></li>
<li><span>2</span><div>先按进腰部的<b>软组织</b></div></li>
<li><span>3</span><div>再向下压到骨性的<b>髂嵴</b>（骨盆边缘）</div></li>
<li><span>4</span><div>感受左右两手是否<mark>一样高</mark></div></li>
</ol>
{two(box('为什么要摸', '骨盆侧倾在正面观已经看过一次；背面再用手确认，<b>新手</b>尤其适合这样做，比单凭眼睛判断稳妥。'),
     box('侧倾会带来什么', '腰向抬高侧侧屈，抬高侧髋内收、对侧外展，两侧腘绳肌不平衡（详见上期骨盆侧倾表）。'))}''')

page(0, '把骨盆想成一张桌子', '桌面倾斜，桌腿和桌面的夹角就变了', f'''
{row(F('18', '夸张演示：骨盆一侧抬高对右髋的影响', '18'))}
{box('桌子比喻', '把骨盆当作<b>桌面</b>，两条大腿是下面可以左右摆动的<b>桌腿</b>。桌面向左下、向右上倾斜时，桌腿仍然垂直向下，但和桌面的夹角变了：', '')}
<div class="stats"><div class="hot"><b>右腿</b><span>内侧夹角变小 → <b>内收</b></span></div><div class="hot"><b>左腿</b><span>外侧夹角变大 → <b>外展</b></span></div></div>
{box('对应到肌肉', '内收的一侧，<b>内收肌</b>相对变短、外展肌被拉长；外展的一侧正好相反。')}''')

page(0, '坐骨：腘绳肌的起点也跟着动', '骨盆右侧抬高，右侧坐骨也抬高', f'''
{row(F('19', 'a 骨盆中立时的坐骨　b 骨盆右侧抬高', '19'))}
{two(box('想一想', '腘绳肌起自<b>坐骨</b>。右侧坐骨抬高、两膝又一样高时，右侧腘绳肌被<mark>拉长</mark>，左侧相对<b>变短</b>。'),
     box('这说明什么', '两侧腘绳肌长度可能不一样，单侧腿后侧发紧、拉伸时两边感觉不同，可以从骨盆找原因。'))}
{box('提示', '骨盆侧倾的影响要和腰、髋、大腿后侧<b>一起看</b>：只盯着一块肌肉，容易漏掉真正的来源。')}''')

page(1, '髂后上棘：找腰下两个小窝', '拇指放上去，看两边是否等高', f'''
{row(F('20', 'a 髂后上棘的位置　b、c 两例右侧髂后上棘偏高', '20'))}
{two(box('在哪里', '有些人腰骶部有两个<b>小窝</b>，髂后上棘就在小窝正下方。'),
     box('图 b、c', '两人都是<b>右侧小窝偏高</b>。再看脊柱：是直的，还是稍向右侧屈？'))}
{box('小技巧', '两手<b>拇指</b>分别按在两个小窝上，退后一点看两个拇指是否在同一水平线。本该等高却一高一低，提示骨盆<mark>侧倾</mark>。')}''')

page(1, '臀横纹：两侧一样深吗', '臀部和大腿交界处的褶皱', f'''
{row(F('21', '臀横纹的位置', '21'), F('22', '两侧臀横纹不一样', '22'))}
{two(box('先说清楚', '臀横纹是臀部<b>脂肪</b>形成的褶皱，不代表臀大肌下缘在哪里。穿长裤、骑行短裤时看不到，不必勉强。'),
     box('图 1.22', '两侧臀横纹不对称，再看<b>内裤边</b>：是不是右侧骨盆更高？会不会是右侧胫骨或股骨更长？'))}
{box('哪侧更深', '<b>重心偏向哪侧</b>，哪侧臀横纹往往更深；骨盆侧倾的人也常见。骨盆右侧抬高时，<mark>左侧臀横纹</mark>可能看起来更深。')}''')

page(1, '腿长不一样，臀横纹也不一样', '股骨长还是胫骨长，表现不同', f'''
{row(F('23', 'a 中立　b 右股骨较长　c 右胫骨较长', '23'))}
<div class="three">
{box('a 中立', '臀横纹、膝窝、踝<b>三条线</b>都水平。')}
{box('b 股骨长', '右侧臀横纹和膝窝都抬高，<b>踝</b>一样高。')}
{box('c 胫骨长', '右侧臀横纹、膝窝<b>都</b>抬高，差别出在膝以下。')}
</div>
{box('怎么用', '从上往下依次比较<b>臀横纹、膝窝、内踝</b>三处高度，就能大致判断长出来的是大腿段还是小腿段。真正的骨长差异还需要<mark>测量</mark>确认。')}''')

page(2, '背面看骨盆旋转：和正面相反', '想象对方站在两块玻璃之间', f'''
{row(F('24', 'a 左髂后上棘离观察者更近　b 中立　c 右髂后上棘更近', '24'))}
{row(F('25', '同一体态，从背面看和从正面看的对比', '25'))}
{box('前后要对得上', '背面比较两侧<b>髂后上棘</b>哪侧离你更近。背面看左髂后上棘更近，正面看就一定是<mark>右髂前上棘</mark>更近。')}''')

page(2, '髋内旋：膝窝像车灯', '股骨外侧髁转向前，内侧髁转向后', f'''
{row(F('26', 'a 左髋内旋（股骨内扭转）　b 把膝窝想成车灯', '26'))}
{two(box('图 a', '左侧股骨<b>外侧髁</b>转到前面、从背面看不见；<b>内侧髁</b>转到后面、更突出。提示左髋内旋或左股骨内扭转。'),
     box('车灯想象法', '在对方身后约 <b>2 米</b>处正对着蹲下，想象两个膝窝是车灯：光束照向你是中立；偏向一侧，提示髋旋转或股骨扭转。'))}
{box('别被脚尖骗了', '正常站立时脚尖<b>外八约 6–8°</b>。脚尖正对前方，也可能有髋内旋、胫骨内扭转或股骨内扭转，或几种叠加；单看体态很难判断，要靠<mark>肌肉长度测试</mark>确认。', 'warn')}''')

page(2, '髋内旋会牵动哪些肌肉', '内旋肌变短，外旋肌被拉长，两边都可能变弱', f'''
<table class="tbl"><tr><th style="width:50%">变短的肌肉</th><th>被拉长的肌肉</th></tr>
<tr><td>阔筋膜张肌、臀小肌、臀中肌前部</td><td>臀大肌、臀中肌后部、梨状肌</td></tr>
<tr><td>长收肌、短收肌、大收肌</td><td>股方肌、闭孔肌、上下孖肌</td></tr>
<tr><td>耻骨肌、股薄肌</td><td>腰大肌、缝匠肌</td></tr></table>
<div class="three">
{box('膝', '髋外旋肌弱，与<b>髌股疼痛</b>、少女非接触性前交叉韧带损伤有关联。')}
{box('髋', '股骨头在髋臼里的受力改变，长期可能退变；内旋还可能<b>挤压髋前方</b>结构引起疼痛。')}
{box('足', '髋内旋常伴随距下关节<b>旋前</b>（足外翻）。')}
</div>
{two(box('股骨扭转角', '股骨颈轴线和股骨髁连线的夹角，通常约 <b>10–15°</b>，个体差异大；角度增大叫<mark>前倾</mark>，会影响负重、髋稳定，还可能波及膝和足。'),
     box('关节转 ≠ 骨头拧', '髋内旋发生在<b>髋关节</b>；股骨扭转是<b>骨头自身</b>拧了。两者都让股骨髁朝向改变，手法思路不同。'))}
{box('小提示', '髋屈曲到一定角度后，梨状肌、臀小肌后部、臀大肌前部会从外旋肌<b>变成内旋肌</b>。')}''')

page(3, '肌肉围度：背面再比一次', '大腿、小腿，两侧一样粗吗', f'''
{row(F('27', '比较 a 大腿　b 小腿 的围度', '27'))}
{two(box('一侧更粗', '多半是那侧腿<b>用得多</b>；也可能是淋巴回流不好（如<b>淋巴水肿</b>），这时看起来是“肿”，不是肌肉多。'),
     box('一侧更细', '生病、长期不活动后常见<b>肌肉萎缩</b>。跟腱断裂、踝骨折、脚趾开刀后，伤侧往往变细、对侧代偿变粗。'))}
{box('童年的伤', '儿童或青少年时期受伤，负重减少会影响<b>肌肉和骨骼发育</b>，成年后仍能看到两腿不对称；有的人还会不自觉地把重心<mark>移离旧伤一侧</mark>。')}''')

page(3, '膝后侧：看膝窝', '屈膝、过伸、肿胀，膝窝都会给提示', f'''
{side(row(F('28', '右膝轻度 X 型腿', '28'), cls='v w420'),
     box('膝窝更深', '褶皱比一般人深，可能是站立时<b>膝微屈</b>。') +
     box('膝窝鼓出', '膝窝饱满、腘肌好像略微突出，可能是<b>膝过伸</b>。') +
     box('明显隆起', '一个明显的包，要想到<mark>滑囊炎</mark>。'))}
{two(box('还要看', '有没有<b>水肿</b>？正面看过的 O 型腿、X 型腿，背面再确认一次。图 1.28：右膝轻度 X 型腿。'),
     box('还得看侧面', '膝屈曲还是过伸，<b>侧面观</b>看得更清楚，再结合关节活动度检查确认（下期）。'))}''')

page(3, '小腿中线：透露髋和胫骨的旋转', '从膝窝中点经跟腱向下画一条线', f'''
{side(row(F('29', '想象或画出小腿中线', '29'), cls='v w300'),
     '<ol class="steps">' +
     '<li><span>1</span><div>画出两侧<b>小腿中线</b></div></li>' +
     '<li><span>2</span><div>请对方一只脚<b>内八</b>站：这条线向外移，远离身体中线</div></li>' +
     '<li><span>3</span><div>再让这只脚<b>外八</b>：线向内移，靠近中线，因为髋外旋肌在收缩</div></li></ol>' +
     box('为什么要分清', '是<b>髋周肌肉</b>不平衡，还是<b>胫骨扭转</b>？手法完全不同。') +
     box('还要看', '胫骨有没有<b>弯曲</b>？可能提示骨软化，或凹侧受压增大。'))}
<table class="tbl"><tr><th style="width:22%"></th><th>中线偏外</th><th>中线偏内</th></tr>
<tr><td>提示</td><td>髋或胫骨<b>内旋</b></td><td>髋或胫骨<b>外旋</b></td></tr>
<tr><td>可能变短</td><td>髋<b>内旋肌</b>（臀小肌、臀中肌前部、内收肌等）</td><td>髋<b>外旋肌</b>（臀大肌、梨状肌、股方肌等）</td></tr></table>''')

page(4, '跟腱与足跟', '画一条线：跟腱—跟骨—地面', f'''
{row(F('30', '三个人的六只脚踝', '30'))}
{row(F('31', 'a 跟骨外翻　b 中立　c 跟骨内翻', '31'))}
{two(box('怎么看', '用皮肤笔沿<b>跟腱</b>向下画线，经过跟骨到地面，退后看：跟腱是直的、凹的还是凸的？脚是向外滚还是向内滚？'),
     box('跟骨外翻', '踝过度外翻（俗称<b>过度旋前</b>）的人，那条腿的<mark>腓骨肌</mark>可能变短。'))}
{box('不止是踝', '脚踝的样子，能提示<b>踝、足甚至膝</b>的疼痛和功能问题。')}''')

page(4, '足外翻（旋前足）：外踝更低', '跟骨离开中线，内侧足弓降低', f'''
{row(F('32', 'a 中立足　b 足外翻', '32'))}
{side(row(F('33', '内踝很突出', '33'), cls='v w300'),
     box('怎么认', '正常时外踝本就<b>略低于</b>内踝；足外翻时外踝<mark>更低</mark>。重心压在足跟内侧，鞋底<b>内侧</b>磨得多。') +
     box('画一条线', '想象穿过胫骨、距骨、跟骨的线：中立时垂直；足外翻时在踝外侧形成<b>钝角</b>。') +
     box('图 1.33', '两侧内踝都很突出：会不会是胫骨<b>内扭转</b>，连带膝也朝内？'))}''')

page(4, '足外翻的连锁反应', '踝内侧受拉、外侧受压', f'''
<table class="tbl"><tr><th style="width:18%">部位</th><th>变短的肌肉</th><th>被拉长的肌肉</th></tr>
<tr><td>踝与小腿</td><td>腓骨肌、腓肠肌、比目鱼肌</td><td>胫骨后肌、拇收肌、拇长屈肌、趾长屈肌</td></tr>
<tr><td>大腿</td><td>伴随髋膝改变时：股二头肌、髋内收肌、阔筋膜张肌</td><td>伴随髋膝改变时：臀大肌、臀中肌</td></tr></table>
<div class="flow"><span>足跟外翻</span><i>→</i><span>距骨内收、跖屈</span><i>→</i><span>胫骨内旋</span><i>→</i><span>股骨内旋</span><i>→</i><span>骨盆旋转</span></div>
<div class="three">
{box('足', '更易出现<b>拇外翻</b>、叠趾、跖痛、趾间神经炎、足底筋膜炎。')}
{box('踝', '内侧三角韧带受拉；外侧受压，可能影响上下<b>胫腓关节</b>。跟腱负担更大。')}
{box('膝', '膝内侧骨关节炎的人，足更旋前；常与 <b>X 型腿</b>一起出现。')}
</div>
{box('别吓自己', '静态下的力线测量，并<b>没有</b>被发现与业余运动员受伤有关；足型本身也不是崴脚的风险因素。外侧肌肉变短的同时，<mark>髂胫束</mark>也可能发紧。', 'warn')}''')

page(4, '足内翻（旋后足）：外踝抬高', '跟骨靠向中线，内侧足弓可能更高', f'''
{row(F('34', 'a 中立足　b 足内翻', '34'))}
{two(box('怎么认', '外踝位置<b>抬高</b>，和内踝接近平行；重心压在足跟外侧，鞋底<b>外侧</b>磨得多。穿过胫骨、距骨、跟骨的线在踝<b>内侧</b>形成钝角。'),
     box('连锁反应', '足跟内翻 → 距骨外展、背屈 → <b>胫骨外旋</b> → 股骨外旋 → 骨盆旋转。脚趾容易离地，拇趾会屈曲去“抓”地。'))}
<table class="tbl"><tr><th style="width:50%">变短的肌肉</th><th>被拉长的肌肉</th></tr>
<tr><td>拇长屈肌、趾长屈肌、胫骨前肌；<b>足底筋膜</b></td><td>腓骨肌、趾长伸肌、拇长伸肌</td></tr></table>
{box('可能出现', '足底筋膜炎、跟骨骨刺、跟腱炎、跖痛；后足内翻增大与下肢<mark>劳损</mark>有关联。')}''')

page(5, '足的朝向：数一数能看到几根脚趾', '背面看，脚外侧露出越多，外八越明显', f'''
{side(row(F('35', '右下肢外旋', '35'), cls='v w420'),
     box('图 1.35', '和左脚相比，右脚<b>稍微外八</b>。') +
     box('数脚趾', '从背面看，脚的<b>外侧</b>露出越多（能看到的脚趾越多），那一侧外八越明显。'))}
<table class="tbl"><tr><th style="width:24%"></th><th>外八</th><th>内八</th></tr>
<tr><td>髋</td><td>外旋</td><td>内旋</td></tr>
<tr><td>胫骨</td><td>外扭转</td><td>内扭转</td></tr>
<tr><td>可能变短</td><td>股骨外旋肌、髂胫束</td><td>股骨内旋肌</td></tr></table>
{two(box('简单验证', '怀疑内旋肌紧？请平常<b>内八</b>的人改成芭蕾舞者那样<b>外八</b>站。内旋肌真的紧，会觉得<mark>有点不舒服</mark>。'),
     box('其他观察', '收尾时记下皮肤上的<b>疤痕</b>、斑痕和不寻常印记；有没有贴扎或绑带，可能是在处理旧伤。'))}''')

page(None, '本期回顾', '原书章末问题（背面观部分）', f'''
<ol class="steps">
<li><span>1</span><div>背面看骨盆旋转，用哪个骨性标志？<br><b>两侧髂后上棘。</b></div></li>
<li><span>2</span><div>背面看左髂后上棘更近，正面看哪侧髂前上棘更近？<br><b>右侧。</b></div></li>
<li><span>3</span><div>观察小腿中线，能看出什么？<br><b>髋或胫骨的内旋、外旋。</b></div></li>
<li><span>4</span><div>足外翻时，外踝和内踝哪个更低？<br><b>外踝。</b></div></li>
</ol>
{two(box('记住', '背面的发现要和<b>正面</b>对上；对不上时，再查一遍或换个方法测。'),
     box('下期预告', '侧面观：铅垂线、骨盆前倾与后倾、膝过伸与膝屈曲、高弓足与扁平足。'))}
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
