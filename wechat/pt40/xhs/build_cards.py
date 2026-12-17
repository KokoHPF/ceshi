#!/usr/bin/env python3
"""肌骨查体⑫ 髋的解剖、发育不良与骨关节炎 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 35–39 章。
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


SECS = ['解剖与生物力学','髋发育不良','骨关节炎','弹响髋与关节外撞击']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑫</em></span><span class="issue">髋的解剖、发育不良与骨关节炎</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 35–39 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>12<small>期</small></div></div>
  <div class="cv-topic">髋　·　解剖、发育不良与骨关节炎</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('38_1')}"></div>
  <div class="cv-row3"><img src="{b64('36_2')}"><img src="{b64('37_5')}"><img src="{b64('35_1')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>盂唇与关节囊</div><div><b>02</b>单腿站立的力学</div><div><b>03</b>新生儿髋筛查</div>
    <div><b>04</b>成人髋发育不良</div><div><b>05</b>FABER 与 FADIR</div><div><b>06</b>弹响髋与撞击</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、解剖与生物力学 =================
page(0, '髋关节：几个要记住的数字', '球窝关节，股骨头大半被髋臼包住', f'''
<div class="stats"><div><b>125°</b><span>颈干角（±5°）</span></div><div><b>15–20°</b><span>股骨颈前倾</span></div><div class="hot"><b>&gt;55°</b><span>α 角，提示凸轮形态</span></div></div>
{side(row(F('35_1', '关节镜下：蓝箭头示髂耻沟，红箭头示髋臼盂唇（FH 为股骨头）'), cls='v w420'),
      box('髋臼', '由髂骨、坐骨、耻骨组成，各占约 40%、40%、20%，融合前以 Y 形软骨分隔。少数成人可见<b>髂耻沟</b>，可能是 Y 形软骨融合不全。') +
      box('软骨', '股骨侧平均厚 0.94 mm，髋臼侧 1.1 mm。髋臼窝内侧无软骨，充填脂肪垫。'))}
{two(box('α 角', '股骨颈轴线与“股骨头中心到头颈交界处开始超出股骨头半径那一点”连线的夹角；大于 55° 视为异常，是判断<b>凸轮（CAM）形态</b>的关键。'),
     box('别误认为软骨缺损', '部分人髋臼面有软骨较薄的“星状皱褶”；高分辨率 MRI 上 12 点方向的<b>髋臼上窝</b>是正常变异，不要当成软骨缺损。'))}''')

page(0, '盂唇、圆韧带和关节囊韧带', '前方盂唇更容易撕裂', f'''
{two(box('盂唇', '三角形纤维软骨，与髋臼横韧带一起环绕股骨头赤道，<b>封住关节液</b>。前方盂唇的胶原纤维与骨缘平行，后方则垂直，后方更抗剪切，所以<b>前方盂唇更易损伤</b>。Kelly 分区：靠关节囊一侧血供较好，靠关节软骨的 2B 区相对无血管。'),
     box('圆韧带', '髋臼侧有 6 个附着区，股骨侧 1 个。强度与膝前交叉韧带相当，在屈曲外旋、伸直内旋、屈曲外展时参与稳定，关节囊或骨性稳定不足时作用更明显；还可能帮助滑液分布（“雨刷效应”）。'))}
<table class="tbl"><tr><th style="width:24%">韧带</th><th style="width:36%">附着</th><th>加固方向</th></tr>
<tr><td>髂股韧带（Bigelow 韧带）</td><td>倒 Y 形，髂前下棘 → 转子间线</td><td><b>外旋、伸直</b></td></tr>
<tr><td>坐股韧带</td><td>坐骨（髋臼缘后下方）→ 转子间后线</td><td>中立位<b>内旋</b>；屈曲 + 内收 + 内旋</td></tr>
<tr><td>耻股韧带</td><td>耻骨上支 → 与另两条韧带汇合</td><td><b>外展</b>；伸直位外旋</td></tr>
<tr><td>轮匝带</td><td>环绕股骨颈的环形纤维</td><td>伸直时稳定前方，屈曲时稳定后方</td></tr></table>
<p class="note">髋的血供来自臀上、臀下动脉及旋股内、外侧动脉，在股方肌附近形成“十字吻合”</p>''')

page(0, '单腿站立时，髋要扛多少力', '外展肌是骨盆的“平衡杆”', f'''
{row(F('36_1', '单腿站立的力平衡：绿 = 体重，紫 = 外展肌，蓝 = 地面反作用力，红 = 用手杖'), F('36_2', 'HAT = 头臂躯干重量，GRF = 地面反作用力，MA = 力臂；颈上方受张应力，下方受压应力'))}
{two(box('杠杆', '单腿支撑时，体重让骨盆向对侧倾倒，靠同侧臀中肌、臀小肌拉住。髋就像一个以股骨头为支点、两边都有负荷的杠杆。<b>外展肌力臂</b>约等于股骨颈长度。'),
     box('Trendelenburg 步态', '外展肌无力时，单腿支撑期骨盆向对侧下沉，躯干需要向支撑侧倾斜来代偿。地面反作用力从双腿站立时的 ½ 体重，可升到单腿支撑时的约 <b>3 倍体重</b>。'))}
<p class="note">摆动期外展肌也在收缩控制髋，所以髋在不负重阶段也从未完全“卸载”</p>''')

page(0, '髋周肌肉的“主导方向”', '同一块肌肉，股骨固定与否作用不同', f'''
<table class="tbl"><tr><th style="width:18%">方向</th><th style="width:41%">主导肌肉</th><th>对应方向</th></tr>
<tr><td>外展 / 内收</td><td>外展：阔筋膜张肌、臀小肌、臀中肌、臀大肌（止于阔筋膜部分）、梨状肌、闭孔内肌</td><td>内收：内收肌、股薄肌、臀大肌（止于臀肌粗隆部分）、耻骨肌、股方肌、闭孔外肌</td></tr>
<tr><td>屈 / 伸</td><td>屈：髂腰肌、股四头肌、缝匠肌、内收肌、股薄肌、阔筋膜张肌、耻骨肌</td><td>伸：腘绳肌、臀肌、梨状肌</td></tr>
<tr><td>内旋 / 外旋</td><td>内旋：半腱肌、半膜肌、大收肌、股薄肌、臀中小肌前部纤维、阔筋膜张肌</td><td>外旋：内收肌、股二头肌、缝匠肌、臀大肌、臀中小肌后部纤维、髂腰肌、股方肌、闭孔内肌、梨状肌</td></tr></table>
{two(box('股骨活动 vs 股骨固定', '股骨可自由活动时，屈肌主导的是<b>屈髋</b>；股骨固定（负重）时，同样的张力表现为<b>骨盆前倾、腰椎前凸增加</b>。'),
     box('单关节短肌', '力线短的单关节肌更偏向稳定关节，张力过高时把股骨头“压”向髋臼；长期张力失衡可致关节对线改变。查软组织问题时，也要把骨性异常考虑进去。'))}''')

# ================= 二、发育性髋发育不良 =================
page(1, '新生儿髋：先看再做手法', 'Ortolani 复位，Barlow 脱位', f'''
<div class="stats"><div><b>0.7–2.5</b><span>% · 发生率</span></div><div><b>45%</b><span>为双侧</span></div><div class="hot"><b>8–12 周</b><span>之后手法不再可靠</span></div></div>
{two(box('看什么', '家族史、臀位、羊水过少等。皮纹不对称、患侧肢体略细略短、倾向外旋、臀部稍扁平、<b>外展受限</b>。发育不良的髋“还没脱位，但很容易被推脱”。可合并马蹄内翻足等畸形；女孩多见。'),
     box('Ortolani 试验（复位）', '仰卧，屈髋屈膝，检查者拇指在大腿内侧、其余手指轻压大转子，<b>外展外旋</b>，感到股骨头复位的“咔嗒”声为阳性，说明髋已半脱位。'))}
{two(box('Barlow 试验（脱位）', '屈髋 90°，握住膝部，拇指在大腿内侧、手指在大转子，把大腿向中线内收，沿前后方向轻压。属激发脱位的手法，可能损伤本已不稳的结构，一般<b>更推荐 Ortolani</b>。'),
     box('其他体征', '<b>Trelat 征</b>：俯卧屈膝 90°，患侧内旋更多。<b>Savariaud 征</b>：由仰卧坐起（膝伸直）时患肢显短。'))}''')

page(1, '超声：3 个月内的首选', 'Graf 分型看 α 角和 β 角', f'''
{row(F('37_1', '超声：左为正常髋，右为发育不良髋'))}
<table class="tbl"><tr><th style="width:16%">Graf 分型</th><th style="width:28%">角度</th><th>含义</th></tr>
<tr><td>Ⅰ</td><td>α &gt;60°</td><td>成熟髋，骨缘有棱角，髋臼深</td></tr>
<tr><td>Ⅱa</td><td>α 50–59°，&lt;3 个月</td><td>生理性不成熟</td></tr>
<tr><td>Ⅱb</td><td>α 50–59°，&gt;3 个月</td><td>已属发育不良，需要干预</td></tr>
<tr><td>Ⅱc</td><td>α 43–49°，β 70–77°</td><td>严重发育不良，接近偏心</td></tr>
<tr><td>Ⅱd</td><td>α 43–49°，β &gt;77°</td><td>已偏心，软骨顶向上翻</td></tr>
<tr><td>Ⅲ / Ⅳ</td><td>Ⅳ 型 α &lt;43°</td><td>股骨头脱位；Ⅳ 型盂唇嵌入</td></tr></table>
<p class="note">α 角反映骨性髋臼顶深度（≥60° 正常），β 角反映软骨部分（&gt;55° 异常）。超声无创可重复，敏感度高，也可能高估</p>''')

page(1, '会走路以后：X 线和步态', '4–5 个月后股骨头骨化核才看得见', f'''
{row(F('37_4', 'a Hilgenreiner 线 b Perkin 线，骨化核位于外上象限'), F('37_5', '髋臼角增大，Shenton 线中断'))}
{two(box('画线', '<b>Hilgenreiner 线</b>：经两侧 Y 形软骨上缘的水平线。<b>Perkin 线</b>：经髋臼外缘的垂线。正常骨化核在内下象限；发育不良时移到<b>外上象限</b>，<b>Shenton 线</b>中断。'),
     box('三联征', '股骨近端向外上移位、髋臼角增大、股骨头骨骺小。还可见假臼形成、髋外翻（颈干角 &gt;130°）、前倾增大。新生儿颈干角 130–135°、前倾约 35°，成人分别约 125°、15–20°。'))}
{box('10–12 个月开始走路后', '未及时发现者进入脱位期：肢体外旋、短缩，<b>Trendelenburg 征</b>或摇摆步态，肌肉发育差。<b>Galeazzi 征</b>：仰卧屈膝 90°，患侧膝较低。4–5 岁后形成陈旧性脱位。')}''')

page(1, '青少年和成人的髋发育不良', '活动后腹股沟痛，大转子周围酸', f'''
{two(box('症状线索', '隐匿起病的活动相关<b>腹股沟痛</b>和 / 或髋外侧痛。外展肌疲劳引起的大转子周围轻痛几乎是普遍表现。久坐、屈髋痛更像股骨髋臼撞击；交锁卡顿提示盂唇撕裂、软骨瓣或游离体。'),
     box('查体顺序', '看全身情况、坐姿、步态；<b>站立位</b>评估骨盆平衡和下肢长度差。仰卧看静息旋转，正常外旋 10–30°。一手固定骨盆，查屈曲和屈 90°、伸直位的内外旋。'))}
<table class="tbl"><tr><th style="width:26%">检查</th><th>做法与意义</th></tr>
<tr><td>活动度</td><td>典型发育不良<b>屈曲和内旋正常</b>；典型撞击则屈曲、内旋受限</td></tr>
<tr><td>前方撞击试验</td><td>仰卧，被动屈曲 + 内收 + 内旋，复现疼痛为阳性；对前缘病变很敏感，但特异度不高</td></tr>
<tr><td>恐惧试验</td><td>仰卧，下肢伸直后<b>快速外旋</b>，出现恐惧或前方痛；提示前方不稳，盂唇损伤也可阳性</td></tr>
<tr><td>外展肌</td><td>Trendelenburg 征：患侧单腿站立时向对侧倾；或健侧卧位抗阻外展</td></tr></table>''')

page(1, '成人发育不良的影像', '骨盆正位片是关键', f'''
{row(F('37_2', '发育不良的骨盆正位片'), F('37_3', 'MRI：盂唇反应性肥厚'))}
<div class="stats"><div class="hot"><b>&lt;22°</b><span>外侧中心边缘角</span></div><div><b>&gt;14°</b><span>髋臼指数</span></div><div><b>&gt;27%</b><span>股骨头外露指数</span></div></div>
{two(box('前倾还是后倾', '发育不良髋臼整体浅，多为前外侧覆盖不足，看起来前倾过大；若后外侧壁不足，则显得后倾（后壁与臼顶交点在前壁交点内侧）。判断后倾看髋臼<b>上 1/3</b> 前后壁的关系。'),
     box('其他检查', '<b>假斜位片</b>：站立，足平行于片盒，骨盆旋转 65°，是髋臼的真侧位，评估前方覆盖。CT 用于测量覆盖和前倾。有机械症状时做 MRI 或 MR 关节造影看盂唇；软骨损伤多在上方。'))}''')

# ================= 三、骨关节炎 =================
page(2, '髋骨关节炎：问诊和 FABER', '痛在腹股沟，可放射到膝', f'''
{row(F('38_1', 'FABER 试验：左髋（b）因腹股沟和臀部痛、早期骨赘不能充分外旋，右髋（a）接近正常'))}
{two(box('问什么', '出生时髋检查、2 个月内超声、学站学走的年龄、亲属有无髋发育不良；股骨髋臼撞击、肥胖、全身疾病、外伤、股骨头缺血性病变、下肢畸形、用药、职业和运动。'),
     box('疼痛特点', '主要在<b>腹股沟</b>，可放射到大转子、臀部或<b>膝</b>。早期间歇，逐渐加重，伴晨起或傍晚僵硬，影响负重和行走。晚期活动很少，轻微活动就痛，可有弹响或摩擦感。'))}
{box('FABER（Patrick）试验', '仰卧，髋屈曲、外展、外旋摆成“4”字，固定对侧骨盆，向下施加外旋力，测<b>膝到床面的距离</b>和疼痛，与对侧比较。阳性可见于撞击、盂唇撕裂、游离体、软骨损伤和骨关节炎；单一试验都不能确诊。')}
<p class="note">有症状的髋骨关节炎可达人口的 5%，女性多见；影像学上可见者可达 27%</p>''')

page(2, 'FADIR、Thomas 试验和站立评估', '坐下、站起，也是在查旋转', f'''
{row(F('38_2', 'FADIR 试验：同一位受检者，左髋（b）内旋受限并疼痛'))}
<table class="tbl"><tr><th style="width:22%">检查</th><th>做法与意义</th></tr>
<tr><td>FADIR</td><td>又称前方撞击试验：屈髋 + 内收 + 内旋并施加内旋力；活动度减少、疼痛甚至弹响</td></tr>
<tr><td>Thomas 试验</td><td>受检者抱一侧膝到胸前，另一腿尽量伸直；腰椎离开床面为阳性，提示<b>屈髋挛缩</b></td></tr>
<tr><td>站立和行走</td><td>下肢长度差、脊柱侧凸、疼痛姿势；跛行和 Trendelenburg 征</td></tr>
<tr><td>坐下和起身</td><td>可看出内外旋丢失，骨关节炎时典型减少</td></tr>
<tr><td>鉴别</td><td>查腰骶椎和膝，排除其他来源的腹股沟痛</td></tr></table>
<table class="tbl"><tr><th style="width:22%">Tönnis 分级</th><th>X 线（站立位）</th></tr>
<tr><td>0–1</td><td>正常到轻度改变</td></tr>
<tr><td>2–4</td><td>逐渐出现关节间隙变窄、骨赘、股骨头和髋臼软骨下硬化、囊变，直至骨形态丢失、间隙消失</td></tr></table>''')

# ================= 四、弹响髋与关节外撞击 =================
page(3, '弹响髋：内侧听得到，外侧看得见', '请受检者自己“弹”给你看', f'''
<table class="tbl"><tr><th style="width:18%"></th><th style="width:41%">外侧弹响</th><th>内侧弹响</th></tr>
<tr><td>结构</td><td>髂胫束后部或臀大肌前缘增厚，在大转子上滑过</td><td>髂腰肌腱滑过髂耻隆起、耻骨上支、髋臼前缘等</td></tr>
<tr><td>特点</td><td><b>看得见</b>多于听得见；大转子处可摸到</td><td><b>听得见</b>多于看得见；在腹股沟前方</td></tr>
<tr><td>诱发</td><td>侧卧、髂胫束绷紧时屈伸髋；伸直内收位内外旋；Ober 试验比较两侧紧张度</td><td>仰卧屈髋 &gt;90° 再伸到中立；屈曲时外展外旋、伸直时内收内旋可加重；手放在腹股沟可摸到</td></tr>
<tr><td>多见于</td><td>反复屈膝的跑者、舞者、骑行者；大转子和大腿外侧痛</td><td>有症状时总伴有恐惧反应</td></tr></table>
{two(box('髂胫束为什么会弹', '伸髋时髂胫束在大转子后方，屈髋时滑到前方，正常靠滑囊顺滑通过。增厚后就会在大转子上“跳”，滑囊再发炎，跑步、从坐位起身都会痛。'),
     box('易感因素', '髋内翻、转子滑囊增生、双髂宽较窄、大转子突出、两侧大转子间距大；也有多次肌内注射后纤维化的报道。关节内原因（游离体、盂唇损伤、不稳）要与内侧弹响鉴别。'))}''')

page(3, '其他关节外撞击', '髂前下棘、坐股间隙、大转子与骨盆', f'''
{side(row(F('39_1', '轴位片：髂前下棘明显突出'), cls='v w300'),
      box('髂前下棘下撞击', '突出的髂前下棘使屈髋时前方软组织空间变小，前关节囊或髂关节囊肌被挤在股骨头颈交界处。<b>髂前下棘压痛</b>复现疼痛，直腿或长时间屈髋时前方痛，屈曲受限；关节内注射后屈曲受限常仍在（常合并凸轮形态）。') +
      box('股直肌撕脱和骨化', '青少年多见，足球、技巧类运动、舞蹈等。屈曲受限、内旋较对侧少，其他方向正常；腹股沟压痛、淤青。屈髋肌拉伤多为踢球时离心收缩，起点压痛，抗阻屈髋无力或痛。'))}
<table class="tbl"><tr><th style="width:24%">类型</th><th>查体要点</th></tr>
<tr><td>坐股撞击</td><td>髋后方痛；MRI 坐股间隙 ≤15 mm、股方肌间隙 ≤8 mm。<b>坐骨结节外侧</b>压痛（内侧压痛多为闭孔内肌或阴部神经问题）；伸髋、外旋、内收痛，负重屈伸时可弹响</td></tr>
<tr><td>大转子—骨盆撞击</td><td>大转子高或突出、股骨颈短（如 Perthes 样髋）；外展和伸髋时外侧和腹股沟痛，可有卡住感、肢体短缩、Trendelenburg 步态。<b>“换挡杆”征</b>：侧卧，伸直位被动外展复现症状；屈曲位外展可正常</td></tr></table>''')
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
