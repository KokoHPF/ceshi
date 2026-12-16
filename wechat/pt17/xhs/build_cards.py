#!/usr/bin/env python3
"""常见肌肉问题的手法处理 ① 臀部 · 腹股沟 · 髋屈肌 —— 图文卡片（1080×1440）。
内容整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（Soft Tissue Therapy for the Lower Limb, Human Kinetics 2025）第 3 章。
照片为原书图按图框裁切、未改动；图 3.1、3.17、3.19 为原图去除英文标注、原位换成中文。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64
from PIL import Image

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []


def src(n): return os.path.join(WORK, f'fig3_{n}.png')


def b64(n): return 'data:image/png;base64,' + base64.b64encode(open(src(n), 'rb').read()).decode()


def asp(n):
    w, h = Image.open(src(n)).size; return w / h


def F(n, cap, no=None):
    return (n, cap, no or n.replace('zh', ''))


def row(*figs, cls=''):
    sa = sum(asp(f[0]) for f in figs); gaps = 22 * (len(figs) - 1)
    inner = ''.join(f'<figure style="flex:{asp(f[0]):.4f} 1 0"><img src="{b64(f[0])}"><figcaption><b>图 3.{f[2]}</b><i>｜</i>{f[1]}</figcaption></figure>' for f in figs)
    return f'<div class="frow {cls}" style="--sa:{sa:.4f};--gp:{gaps}px">{inner}</div>'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><span>{i+1}</span><div>{t}</div></li>' for i, t in enumerate(items)) + '</ol>'


def box(label, html, kind=''):
    return f'<div class="box {kind}"><b class="lab">{label}</b>{html}</div>'


def side(fig_html, text_html, rev=False):
    return f'<div class="side{" rev" if rev else ""}">{fig_html}<div class="txt">{text_html}</div></div>'


SECS = ['臀肌扳机点', '梨状肌综合征', '腹股沟拉伤', '髋内收肌紧张', '髋屈肌紧张']
NUM = '一二三四五'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">常见肌肉问题的手法处理<em>①</em></span><span class="issue">臀部 · 腹股沟 · 髋屈肌</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 约翰逊《下肢软组织疗法》第 3 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">下肢软组织疗法 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">常见肌肉问题的<br>手法处理</div><div class="cv-no"><small>第</small>1<small>期</small></div></div>
  <div class="cv-topic">臀部　·　腹股沟　·　髋屈肌</div>
</div>
<div class="cv-mid">
  <div class="cv-main"><img src="{b64('19zh')}"></div>
  <div class="cv-stack"><img src="{b64('2')}"><img src="{b64('24')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>臀肌扳机点</div><div><b>02</b>梨状肌综合征</div><div><b>03</b>腹股沟拉伤</div>
    <div><b>04</b>髋内收肌紧张</div><div><b>05</b>髋屈肌紧张</div><div class="cv-toc-n">全章 25 幅图<br>一图不落</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 约翰逊《下肢软组织疗法》2025 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、臀肌扳机点 =================
page(0, '三块臀肌的扳机点', '扳机点遍布三块臀肌；久坐、久站等长时间不动都会加重', f'''
{row(F('1zh', '臀肌扳机点（白圈所示）', '1'))}
<table class="tbl">
<tr><th>肌肉</th><th>位置</th><th>牵涉痛</th><th>加重 / 维持因素</th></tr>
<tr><td>臀大肌</td><td>骶骨外缘附近</td><td>骶髂关节、同侧臀底</td><td>久坐；<b>反复搬重物</b>等伸髋伸脊动作</td></tr>
<tr><td>臀中肌</td><td>髂嵴下方</td><td>骶骨、骶髂关节、同侧臀部</td><td><mark>步态异常</mark>（腿长差、第二趾长于拇趾）；久坐、久屈髋</td></tr>
<tr><td>臀小肌</td><td>上部广泛分布</td><td>同侧臀部、大腿及小腿外侧</td><td>位置深，<b>难精确定位</b></td></tr>
</table>
<p class="tight">触诊臀中肌：侧卧或俯卧，手指从髂嵴<b>向下滑</b>；臀小肌：仰卧，先找到阔筋膜张肌，再向后探入。臀肌扳机点常与<mark>腰方肌</mark>扳机点相伴。</p>''')

page(0, '手法：前臂压，再用肘', '先大面积、后小范围，压力循序加深',
    row(F('2', '前臂轻压，放松扳机点'), F('3', '屈肘，把压力集中到小范围')) + '<div class="two"><div>' +
    steps(['患者 <b>3/4 侧卧</b>，比俯卧更易触及臀肌', '先用<b>前臂</b>均匀压紧张区，暂不用肘', '可抹油盖毛巾，隔毛巾<b>拧转</b>，边压边拉', '要更深：前臂试探后，<mark>缓慢屈肘</mark>']) + '</div><div class="col">' +
    box('常见错误', '<span class="red">压得太重、太早、太集中。</span>3/4 侧卧对压力更敏感，屈肘几度压力就猛增。', 'warn') +
    box('研究速递', '30 名臀区扳机点患者，单点渐进压迫 <b>1 分钟</b>，疼痛全部显著下降（2020 年研究）。') + '</div></div>')

page(0, '教患者自己放松，再拉伸', '扳机点放松之后，主动拉伸尽量坚持',
    row(F('4', '靠墙网球'), F('5', 'a、b 主动拉伸；c 被动拉伸')) + '<div class="two"><div class="col">' +
    '<h3>靠墙网球</h3>' + steps(['<b>背靠墙</b>站，球放在一侧臀部与墙之间', '身体后倚，找到紧绷点<mark>保持压住</mark>']) +
    box('别把“压着疼”当诊断', '深压梨状肌本身就可能疼，<span class="red">有不适不等于梨状肌综合征</span>。', 'warn') + '</div><div class="col">' +
    '<h3>拉伸</h3><p><b>主动 a、b：</b>扳机点放松后让患者自己做。</p><p><b>被动 c：</b>髋、膝屈 90°，把下肢推向躯干；臀肌力量大，床上施力较难。</p>' +
    box('注意', '部分人会觉得<b>髋前方受压</b>（压到股直肌肌腱）。', 'warn') + '</div></div>')

page(0, '软组织松解：侧卧与俯卧两种做法', '锁定组织，再让关节动起来', side(
    row(F('6', 'a 骶骨旁锁定；b 主动屈髋'), cls='v'),
    '<h3>侧卧 · 主动屈髋</h3>' + steps(['髋中立位，前臂锁定臀肌，压向<b>骶骨</b>', '保持锁定，让患者<mark>膝靠胸口</mark>', '换锁定点，重复数分钟']) +
    '<p class="note">侧卧不易平衡、锁定点难找；多练能找到拉伸感明显的“小点”，还能触及臀小肌。</p>') +
    side(row(F('7', 'a 肘部锁定；b 被动旋转股骨')),
         '<h3>俯卧 · 被动旋转</h3>' + steps(['握近侧踝，屈膝', '肘、拳或拇指锁定臀中肌', '踝向内外推拉，<mark>旋转股骨</mark>'])))

page(0, '患者自我软组织松解', '网球压住臀部，再屈髋抬腿', row(F('8', 'a 网球静态压迫；b 主动屈髋带来拉伸')) +
     '<div class="two">' +
     box('想拉到臀中肌、臀小肌', '<b>背离墙</b>或<b>侧身对墙</b>，屈髋同时<mark>内收</mark>；压住后内旋髋，也能拉到部分臀肌。') +
     box('谁要小心', '需要<b>单腿站</b>，<span class="red">平衡差的人慎用</span>，可只做静态压迫。', 'warn') + '</div>' +
     box('为什么重视臀部', '急性损伤后人会过度使用对侧：右髋有问题，<b>左膝常常跟着疼</b>。尽早减轻髋痛、恢复步态，几乎所有情况都要配合<b>力量训练</b>。'))

# ================= 二、梨状肌综合征 =================
page(1, '按着疼，不等于确诊', '坐骨神经可从梨状肌上方、下方或中间穿过；神经受压，引起臀部和下肢疼痛', f'''
<div class="vs"><div class="myth"><b class="lab">常见做法</b><p>侧卧位按压臀部中间，一按就疼 → “梨状肌综合征”</p></div>
<div class="fact"><b class="lab">书中观点</b><p>这里正是<mark>触及坐骨神经</mark>的位置，按着疼很正常，<span class="red">不能当诊断依据</span></p></div></div>
<div class="two">
{box('更有用的线索', '<b>屈髋 + 内收 + 内旋</b>试验多为阳性；疗效差者需转诊，排查<b>椎管狭窄</b>等。')}
{box('处理要点', '推揉<b>周围</b>肌肉而非梨状肌本身；臀肌扳机点放松、软组织松解；臀肌常萎缩，要<b>练力量</b>；减少<b>久坐</b>。')}
</div>
{box('拉伸：逐步建立耐受', '拉伸初期肌肉先绷紧，可能压到神经，<span class="red">看起来像加重</span>，要循序渐进，否则患者容易放弃。', 'warn')}
<div class="stats"><div><b>7</b><small>人</small><span>女性患者 · CT 测量</span></div><div><b>20–30</b><small>秒</small><span>每次保持，5 分钟内重复 7–14 次</span></div><div class="hot"><b>+15</b><small>%</small><span>拉伸后梨状肌长度</span></div></div>
<p class="tight">效果更好的髋位：<mark>屈 115°、外旋 40°、内收 25°</mark>，或<mark>屈 120°、外旋 50°、内收 30°</mark>（2014 年研究，样本仅 7 人）。</p>''')

# ================= 三、腹股沟拉伤 =================
page(2, '腹股沟拉伤：先分期，再动手', '多见于长收肌、股薄肌：撞击、突然收缩或过度拉伸所致', f'''
<div class="stages">
 <div class="st r"><b>急性期</b><p><span class="red">避免一切深层推揉和拉伸</span></p></div>
 <div class="st t"><b>亚急性期</b><p>开始轻柔推揉与<b>主动</b>拉伸（不痛为前提）</p></div>
 <div class="st k"><b>恢复预防</b><p>内收肌<mark>力量训练</mark>，预防再拉伤</p></div>
</div>
<p class="tight"><b>体征：</b>耻骨处内收肌止点压痛；<b>抗阻内收</b>痛；<b>拉伸</b>内收肌痛。</p>
{row(F('9', 'a 前臂推揉内收肌；b 毛巾支撑'))}
<h3>亚急性期 · 仰卧推揉</h3>
<ol class="steps grid">{''.join(f'<li><span>{i+1}</span><div>{t}</div></li>' for i, t in enumerate(['调低床，大腿轻度外展，<b>搁在复健师大腿上</b>', '必要时腿下垫折叠毛巾', '处理左侧用<b>左臂</b>', '从膝上方起，前臂<mark>缓慢滑向腹股沟</mark>']))}</ol>''')

page(2, '侧卧推揉与主动拉伸进阶', '拉伸要保守：只做主动，不做被动', side(
    row(F('10', '3/4 侧卧，前臂滑向坐骨')),
    '<p>处理右侧：患者右侧卧，左髋屈曲、膝放床上，暴露右侧内收肌。</p>' + box('注意', '<span class="red">别压腘窝</span>；前倾施力时护好自己的腰。', 'warn')) +
    row(F('11', 'a 盘腿坐 → b 脚掌相对'), F('12', '需要腘绳肌柔韧')) +
    '<div class="flow"><span>仰卧伸膝分腿</span><i>→</i><span>盘腿坐<br><small>膝下可垫枕</small></span><i>→</i><span>脚掌相对</span><i>→</i><span>轻压膝盖<br><small>加强</small></span></div>' +
    '<p class="tight">图 3.12：身体<b>前倾</b>加强、后仰减弱。<span class="red">不推荐被动拉伸</span>，早期主动拉伸更合适。</p>')

# ================= 四、髋内收肌紧张 =================
page(3, '内收肌紧张：推揉由浅入深', '跑步、足球、游泳人士常需放松；走得多、长期制动后也易紧',
    row(F('13', 'a、b 前臂温热组织；c 拳加深；d 肘精细处理')) + '<div class="two"><div>' +
    '<h3>三档力度</h3>' + steps(['<b>前臂</b>：仰卧或侧卧，先温热组织', '<b>拳</b>：需要更深压力时', '<b>肘</b>：针对具体部位精细处理']) + '</div><div class="col">' +
    box('为什么要放松', '内收肌在行走时持续收缩；运动后拉伸可减轻僵硬；长期制动后变紧，可致<mark>骨盆与下肢肌力失衡</mark>。') + '</div></div>')

page(3, '拉伸：稳住骨盆，护好腰', '被动拉伸两种姿势，外加两个自我拉伸', row(F('14', 'a 按住对侧髂前上棘，拉伸左侧；b 伸膝托膝，拉伸右侧')) + f'''
<div class="three">
{box('a · 稳骨盆', '按住<b>髂前上棘</b>；手与髋之间可<mark>垫海绵或小毛巾</mark>。')}
{box('b · 托膝', '外展时<b>托住膝部</b>；<span class="red">腰椎伸展可能加大</span>，可诱发腰痛。', 'warn')}
{box('b · 防拉偏', '非拉伸侧腿<b>勾在床沿</b>，膝与床沿间可垫海绵。')}
</div>
{row(F('15', '站立拉伸：平衡差者不适合'), F('16', '跪姿拉伸：压到非拉伸侧膝'))}
<p class="tight">两者都较稳妥，但比盘腿、脚掌相对的拉伸，对<mark>膝内侧副韧带</mark>压力更大。<b>力量训练：</b>练对侧拮抗肌<b>髋外展肌</b>。</p>''')

# ================= 五、髋屈肌紧张 =================
page(4, '髂肌扳机点：先更新一个观念', '髋屈肌包括腰大肌、髂肌、股直肌、阔筋膜张肌', side(
    row(F('17zh', '髂肌扳机点（白圈）', '17'), cls='v'),
    box('常见观念', '髋屈肌短 → 臀肌无力 → 影响运动', 'warn') +
    box('研究结论（2021）', '<span class="red">没有发现这种关系</span>；但髋屈肌张力仍可能参与<b>骨盆前倾、腰痛</b>，也是老年澳式足球运动员<b>腘绳肌损伤</b>的危险因素。') +
    '<h3>髂肌扳机点</h3><p>位于髂嵴下方、髂骨前面，痛向<b>大腿前上部</b>放射；侧卧，手指勾过髂嵴触诊；<mark>久屈髋</mark>加重。</p>'))

page(4, '髂肌软组织松解：侧卧位', '侧卧时腹部自然下垂，比仰卧更稳妥', row(F('18', 'a 侧卧锁定髂肌；b 保持锁定，主动伸髋')) +
     '<div class="two"><div>' + steps(['侧卧屈髋，在髂骨前面锁定髂肌', '保持锁定，让患者<b>伸直腿</b>', '原处或旁开 1 厘米重复，<mark>约 3 次</mark>即缓解']) + '</div><div>' +
     box('动手前', '有人会觉得有侵入感：<span class="red">先说明手放哪里，取得同意</span>。', 'warn') +
     box('要更强拉伸', '让患者在末端<b>再伸髋</b>（“往我手指上压”），而不是加大指压。') +
     box('怕痒', '患者<b>自己的手</b>垫在下面，或隔一块<b>四折毛巾</b>。') + '</div></div>')

page(4, '阔筋膜张肌：找到它，用工具处理', '省力、护拇指的小技巧', side(
    row(F('19zh', '阔筋膜张肌与股四头肌', '19'), cls='v'),
    '<h3>怎么找</h3><p>仰卧，触诊<b>髂嵴</b>；让患者抬腿并<mark>内旋髋</mark>，肌肉会收缩。自己也能试：站立屈髋、内旋，膝伸直。</p>') +
    side(row(F('20', '用推揉工具处理扳机点')),
         '<h3>怎么做</h3><p>工具贴住肌肉，用力找痛点；找到后轻压 <b>60 秒</b>，等“舒服的痛”散去。</p>' +
         box('注意', '<span class="red">避开股骨大转子</span>；工具要练熟再用。', 'warn'), rev=True))

page(4, '被动拉伸：俯卧还是仰卧', '关键在于别让腰椎过度伸展', row(F('21', '俯卧：膝下垫毛巾增加伸髋'), F('22', '仰卧：大腿悬空，便于伸髋')) + f'''
{box('俯卧的风险', '可能<b>加大腰椎前凸</b>；<span class="red">有腰部外伤史者，俯卧拉股直肌可能有害</span>。', 'warn')}
<div class="two">
{box('办法一', '复健师保持腿位，患者主动<mark>骨盆后倾</mark>，自己完成拉伸；也是做肌肉能量技术的好起始位。')}
{box('办法二', '屈膝前先把手<b>按在骨盆上</b>，固定骨盆和脊柱。')}
</div>''')

page(4, '主动拉伸：教给患者', '准备几种动作，按患者情况示范', row(F('23', '床边垂腿：患侧腿垂于床边')) + row(F('24', '跪姿'), F('25', '举臂转体加强')) + f'''
<div class="two">
{box('关键口令', '把腰压平、骨盆后倾，简单的说法：<mark>“夹紧臀部”</mark>。')}
{box('加强', '跪姿基础上<b>举臂、转向对侧屈膝一侧</b>，拉到髋前、大腿和体侧筋膜。')}
</div>
{box('力量训练', '练拮抗肌<b>伸髋肌</b>，借交互抑制降低髋屈肌张力。')}''')

# ================= 小结 =================
page(None, '这些事，别做', '本章五个问题的手法红线', f'''
<div class="redlines">
<div><b>臀肌</b><p>压得太重、太早、太集中</p></div>
<div><b>梨状肌</b><p>把侧卧按着疼当诊断；疗效差不转诊</p></div>
<div><b>腹股沟拉伤</b><p>急性期深按、拉伸；做被动拉伸</p></div>
<div><b>内收肌</b><p>平衡差者站立拉伸；忽视腰椎伸展</p></div>
<div><b>髂肌</b><p>未经同意就动手</p></div>
<div><b>股直肌</b><p>有腰伤史者俯卧拉伸</p></div>
</div>
{box('来源与说明', '整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（人体运动出版社，2025）第 3 章。照片按原书图框裁切、未改动；图 3.1、3.17、3.19 的英文标注已原位换成中文。原书受版权保护，本卡片为读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体手法请在专业人员指导下进行。')}''')

CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cards.css')).read().replace('{FONTS}', FONTS)
total = len(CARDS)
html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, (cls, b) in enumerate(CARDS, 1):
    html += f'<section class="card {cls}">' + b.replace('{N}', f'{i:02d} / {total:02d}') + '</section>'
open(os.path.join(OUT, 'cards.html'), 'w').write(html + '</body></html>')
print('cards', total)
