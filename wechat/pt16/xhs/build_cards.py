#!/usr/bin/env python3
"""梨状肌综合征 · 顶刊风格图文卡片（1080×1440）。
内容整理自 Johnson J.《Soft Tissue Therapy for the Lower Limb》(Human Kinetics, 2025) 第 3 章；
照片为原书图片按图框裁切、未改动。用法：python3 build_cards.py <work> <fonts> <out>
生成 out/cards.html，再用 render.js 截图。"""
import sys, os, base64

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)


def img(name):
    return 'data:image/png;base64,' + base64.b64encode(open(os.path.join(WORK, name + '.png'), 'rb').read()).decode()


SRC = 'Johnson J. Soft Tissue Therapy for the Lower Limb. Human Kinetics, 2025 · Ch.3'
CARDS = []


def card(body, cls=''):
    CARDS.append((body, cls))


def page(sec, title, dek, inner):
    n = len(CARDS) + 1
    card(f'''
<header class="mast"><span class="brand">SOFT&nbsp;TISSUE&nbsp;REVIEW</span><span class="issue">No.01 · 梨状肌专题</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
<p class="dek">{dek}</p>
<main>{inner}</main>
<footer><span>{SRC}</span><span class="pg">{{N}}</span></footer>''')


def fig(no, name, title, cap, h=None, w=None):
    st = (f'height:{h}px;' if h else '') + (f'width:{w}px;' if w else '')
    return f'''<figure><img src="{img(name)}" style="{st}"><figcaption><b>Fig. {no}</b><span class="bar">|</span><b>{title}</b>　{cap}</figcaption></figure>'''


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><i>{i+1:02d}</i><div>{t}</div></li>' for i, t in enumerate(items)) + '</ol>'


def box(label, html, kind=''):
    return f'<div class="box {kind}"><div class="lab">{label}</div><div>{html}</div></div>'


# ---------------- 01 封面 ----------------
card(f'''
<div class="cv-top">
  <div class="cv-mast">SOFT TISSUE<br>REVIEW</div>
  <div class="cv-issue"><span>VOL.01</span><span>下肢软组织 · 精读</span><span>梨状肌专题</span></div>
</div>
<div class="cv-body">
  <div class="cv-kicker">Piriformis Syndrome</div>
  <div class="cv-title">屁股疼，<br><mark>未必</mark>是梨状肌<br>在作怪</div>
  <div class="cv-sub">按着疼不算诊断 · 靠墙网球放松 · 拉多久、拉什么角度</div>
  <div class="cv-grid">
    <div class="cv-fig"><img src="{img('f31')}"><span>臀部肌肉与扳机点示意（原书图 3.1）</span></div>
    <ul class="cv-lines">
      <li><b>01</b>坐骨神经从梨状肌<br>上方、下方或中间穿过</li>
      <li><b>02</b>侧躺按臀部中间会疼<br>本来就正常</li>
      <li><b>03</b>两个网球动作<br>在家就能做</li>
    </ul>
  </div>
</div>
<div class="cv-foot">学习笔记 · 整理自 Johnson《Soft Tissue Therapy for the Lower Limb》2025 · 仅供学习交流</div>''', 'cover')

# ---------------- 02 要点速览 ----------------
page('ABSTRACT · 要点速览', '先看结论', '门诊上常听到一句话：“屁股疼，是不是梨状肌综合征？”', f'''
<div class="kp">
 <div class="kp-lab">KEY POINTS</div>
 <ol>
  <li><b>梨状肌综合征</b>指梨状肌一带的<mark>坐骨神经受压</mark>，引起臀部和下肢疼痛。</li>
  <li>侧躺时按压臀部中间会疼，是因为那里正是坐骨神经经过的地方，<span class="red">不能据此下诊断</span>。</li>
  <li>这一带疼也可能来自<b>椎管狭窄</b>等问题；处理后效果不好，要找医生排查。</li>
  <li>处理思路：放松<b>周围</b>肌肉、循序渐进地拉伸、练<b>臀肌力量</b>、减少<b>久坐</b>。</li>
 </ol>
</div>
<div class="toc">
 <div class="toc-lab">IN THIS ISSUE</div>
 <div class="toc-row"><b>03–05</b>解剖 · 误区 · 加重因素</div>
 <div class="toc-row"><b>06–07</b>网球自我放松</div>
 <div class="toc-row"><b>08–09</b>拉伸与研究数据</div>
 <div class="toc-row"><b>10–11</b>日常习惯 · 何时就医</div>
</div>''')

# ---------------- 03 解剖 ----------------
def svg(mode):
    # 从身体后方看：红带=梨状肌；黄线=坐骨神经；黑点=神经从深处穿出的位置
    m = '<path d="M14 78 L206 112 L206 152 L14 118 Z" fill="#C9564E"/>'
    start = {'above': 40, 'through': 112, 'below': 160}[mode]
    n = f'<path d="M110 {start} L110 214" stroke="#E2B013" stroke-width="16" stroke-linecap="round"/>'
    dot = f'<circle cx="110" cy="{start}" r="13" fill="#141414"/>'
    return f'<svg viewBox="0 0 220 220">{m}{n}{dot}</svg>'


page('ANATOMY · 解剖', '梨状肌和坐骨神经，挨得太近', '坐骨神经从骶骨往下走，要经过梨状肌这一关', f'''
<div class="three">
 <div><div class="ill">{svg('above')}</div><b>从上方经过</b></div>
 <div><div class="ill">{svg('below')}</div><b>从下方经过</b></div>
 <div><div class="ill">{svg('through')}</div><b>从肌肉中间穿过</b></div>
</div>
<p class="note">编者示意（后面观，非解剖比例），黑点为神经穿出处。<span class="sw r"></span>梨状肌　<span class="sw y"></span>坐骨神经</p>
<p>书中写道：坐骨神经下行时，可从梨状肌的<mark>上方、下方或穿过</mark>肌肉。当梨状肌压迫到神经时，就会出现臀部和下肢的疼痛，这就是<b>梨状肌综合征</b>。</p>
{box('所以', '神经离得近，<b>这一带本来就敏感</b>。按摩时压得太深，人会本能地绷紧肌肉，反而<span class="red">适得其反</span>。')}''')

# ---------------- 04 误区 ----------------
page('MYTH vs FACT · 误区', '按着疼，不等于确诊', '临床上常见的一种“检查”，书里专门点了名', f'''
<div class="vs">
 <div class="myth"><div class="tag">常见做法</div><p>让人侧躺，按压臀部中间，<br>一按就疼 →<br>“梨状肌综合征 / 有扳机点”</p></div>
 <div class="fact"><div class="tag">书中观点</div><p>这里正是<mark>触及坐骨神经的位置</mark>，局部按压会疼，<b>一点也不意外</b>，<span class="red">不能作为诊断依据</span></p></div>
</div>
<h3>更有参考价值的线索</h3>
<p>梨状肌综合征的人，<b>屈髋 + 内收 + 内旋</b>试验多为阳性，可以帮助决定治疗方向。</p>
{box('需要排查', '臀部这一带的疼痛，也可能来自<b>椎管狭窄</b>等其他问题。<span class="red">处理后反应不好的，应转诊医生。</span>', 'warn')}''')

# ---------------- 05 加重因素 ----------------
page('RISK FACTORS · 诱因', '哪些情况会让它更难受', '书中提到的几类加重因素与伴随问题', f'''
<div class="grid2">
 <div class="cell"><div class="num">01</div><h3>久坐</h3><p>长时间坐着，是梨状肌综合征的<mark>加重因素</mark>；臀肌扳机点也会因久坐、久站而加重。</p></div>
 <div class="cell"><div class="num">02</div><h3>臀肌萎缩</h3><p>梨状肌综合征常伴<b>臀肌萎缩</b>，所以力量训练要跟上。</p></div>
 <div class="cell"><div class="num">03</div><h3>步态问题</h3><p>腿长不一、第二趾比大脚趾长（Morton 足）等<b>步态异常</b>，会让臀中肌扳机点持续存在。</p></div>
 <div class="cell"><div class="num">04</div><h3>长时间屈髋</h3><p>久坐、长时间屈髋，也会加重臀中肌扳机点。</p></div>
</div>
{box('对应的处理', '减少久坐 · 练臀肌 · 放松周围肌肉 · 循序渐进地拉伸')}''')

# ---------------- 06 网球① ----------------
page('SELF-CARE 1 · 自我放松', '靠墙放一个球', '书中教给患者的扳机点自我放松方法', f'''
<div class="side">
 {fig(1, 'f34', '靠墙网球', '原书图 3.4', h=760)}
 <div class="col">
  {steps(['<b>背靠墙</b>站好', '把球放在<b>一侧臀部</b>和墙之间', '身体往后倚，找到紧绷的点，<mark>保持压住</mark>', '压力以能忍受为限，换几个点试试'])}
  {box('提醒', '深压梨状肌本身就可能疼。书里建议优先处理<b>周围</b>的臀肌，而不是死磕梨状肌。')}
 </div>
</div>''')

# ---------------- 07 网球② ----------------
page('SELF-CARE 2 · 自我放松进阶', '压住，再抬腿', '静态压迫之后加上屈髋，变成自我“软组织松解”', f'''
<div class="pair">
 {fig('2a', 'f38a', '静态压迫', '原书图 3.8a', h=560)}
 {fig('2b', 'f38b', '压住后屈髋', '原书图 3.8b', h=560)}
</div>
<div class="two">
 {box('想拉到臀中肌、臀小肌', '<b>背离墙</b>或<b>侧身对墙</b>，屈髋的同时<mark>往内收</mark>；压住后内旋髋关节，也能拉到部分臀肌。')}
 {box('谁要小心', '这个动作需要<b>单腿站</b>，<span class="red">平衡不好的人不建议做</span>，可以只做上一张的静态版本。', 'warn')}
</div>''')

# ---------------- 08 拉伸 ----------------
page('STRETCHING · 拉伸', '拉伸：慢慢来，别硬拉', '书中给出的主动拉伸示例', f'''
<div class="pair">
 {fig('3a', 'f35a', '坐姿拉伸', '原书图 3.5a', h=520)}
 {fig('3b', 'f35b', '仰卧拉伸', '原书图 3.5b', h=520)}
</div>
<p><b>为什么要拉：</b>一是增加梨状肌的静息长度，二是<mark>减轻对坐骨神经的压迫</mark>。</p>
{box('别被“越拉越疼”吓到', '刚开始拉时，肌肉会先绷紧，可能压到神经，<b>看起来像加重了</b>。所以要<span class="red">逐步建立耐受</span>，否则很多人会就此放弃拉伸。', 'warn')}''')

# ---------------- 09 研究 ----------------
page('EVIDENCE · 研究速递', '拉多久？拉成什么角度？', 'Gulledge 等 2014 年的一项小样本 CT 研究', f'''
<div class="stats">
 <div><div class="big">7<small>人</small></div><span>确诊梨状肌综合征的女性</span></div>
 <div><div class="big">20–30<small>秒</small></div><span>每次保持，5 分钟内重复 7–14 次</span></div>
 <div class="hot"><div class="big">+15<small>%</small></div><span>拉伸后梨状肌长度</span></div>
</div>
<h3>效果更好的两种髋关节位置</h3>
<table class="tbl">
 <tr><th></th><th>屈髋</th><th>外旋</th><th>内收</th></tr>
 <tr><td>位置 A</td><td>115°</td><td>40°</td><td>25°</td></tr>
 <tr><td>位置 B</td><td>120°</td><td>50°</td><td>30°</td></tr>
</table>
<p class="note">拉伸时轻柔加压，以<b>仍能耐受</b>为限。样本只有 7 人，结论仅供参考。</p>''')

# ---------------- 10 习惯与力量 ----------------
page('DAILY LIFE · 日常', '少坐一点，多练臀肌', '拉伸和放松之外，还有两件事', f'''
<div class="two tall">
 <div class="cell"><div class="num">A</div><h3>改掉久坐</h3><p>工作需要久坐的人，安排<mark>短而频繁的休息</mark>；习惯性久坐的人，要从生活方式上做调整。</p></div>
 <div class="cell"><div class="num">B</div><h3>练臀肌力量</h3><p>梨状肌综合征常伴臀肌萎缩，书中强调<b>臀肌力量训练非常重要</b>（原书第 7 章有具体动作）。</p></div>
</div>
{box('编者整理：一天可以这样安排', '久坐每段之间起身活动 → 下午做一组靠墙网球放松 → 晚上做 2–3 次轻柔拉伸 → 每周几次臀肌训练。<br><span class="muted">具体强度请遵医生或治疗师建议。</span>')}''')

# ---------------- 11 何时就医 ----------------
page('WHEN TO SEE A DOCTOR · 就医', '这些情况，别自己扛', '自我放松不是万能的', f'''
<ul class="checks">
 <li><b>处理一段时间效果不好</b>：书中明确建议转诊医生，排查椎管狭窄等问题</li>
 <li><b>不确定是不是梨状肌的问题</b>：按着疼不能当诊断，交给专业评估</li>
 <li><b>出现下肢麻木、无力，或大小便异常</b>：<span class="red">尽快就医</span>（编者补充）</li>
</ul>
<div class="kp small">
 <div class="kp-lab">TAKE-HOME</div>
 <ol>
  <li>屁股疼 ≠ 梨状肌综合征</li>
  <li>放松周围肌肉，别死按梨状肌</li>
  <li>拉伸要循序渐进</li>
  <li>少坐、练臀肌</li>
 </ol>
</div>''')

# ---------------- 12 来源 ----------------
page('REFERENCES · 来源', '资料来源与说明', '', f'''
<ol class="refs">
 <li>Johnson J. <i>Soft Tissue Therapy for the Lower Limb</i> (Hands-On Guides for Therapists). Champaign, IL: Human Kinetics; 2025. Chapter 3: Gluteal, Groin and Hip Flexor Muscles, pp. 77–96.</li>
 <li>Gulledge BM, et al. 2014（梨状肌拉伸 CT 研究，转引自上书）.</li>
</ol>
<div class="box"><div class="lab">说明</div><div>文中照片为原书图 3.1、3.4、3.5、3.8，按图框裁切、未作改动；第 3 页解剖示意图为编者绘制；文字为编者翻译整理，“编者补充”处为书外内容。原书受版权保护，本卡片为学习笔记，<b>仅供学习交流，如有侵权请联系删除</b>。具体治疗请在医生或治疗师指导下进行。</div></div>''')

CSS = f'''
@font-face{{font-family:SerifSC;src:url(file://{FONTS}/NotoSerifSC-Black.otf);font-weight:900}}
@font-face{{font-family:SerifSC;src:url(file://{FONTS}/NotoSerifSC-Bold.otf);font-weight:700}}
@font-face{{font-family:SerifSC;src:url(file://{FONTS}/NotoSerifSC-Regular.otf);font-weight:400}}
@font-face{{font-family:SansSC;src:url(file://{FONTS}/NotoSansSC-Regular.otf);font-weight:400}}
@font-face{{font-family:SansSC;src:url(file://{FONTS}/NotoSansSC-Medium.otf);font-weight:500}}
@font-face{{font-family:SansSC;src:url(file://{FONTS}/NotoSansSC-Bold.otf);font-weight:700}}
@font-face{{font-family:SansSC;src:url(file://{FONTS}/NotoSansSC-Black.otf);font-weight:900}}
:root{{--ink:#141414;--red:#A3122B;--gray:#6E6A64;--paper:#FAF8F4;--line:#1A1A1A;--soft:#EFEAE1;--hl:#FFE89A}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#ccc}}
.card{{width:1080px;height:1440px;background:var(--paper);position:relative;padding:64px 76px 0;font-family:SansSC;color:var(--ink);overflow:hidden;margin-bottom:20px;display:flex;flex-direction:column}}
.mast{{display:flex;justify-content:space-between;align-items:baseline;font-family:Georgia,'DejaVu Serif',serif}}
.brand{{font-size:26px;letter-spacing:6px;font-weight:700}}
.issue{{font-family:SansSC;font-size:22px;color:var(--gray)}}
.rule2{{border-top:4px solid var(--line);border-bottom:1px solid var(--line);height:9px;margin:14px 0 40px}}
.sec{{font-size:24px;letter-spacing:3px;color:var(--red);font-weight:700;margin-bottom:14px}}
h1{{font-family:SerifSC;font-weight:900;font-size:68px;line-height:1.18;letter-spacing:1px}}
.dek{{font-family:SerifSC;font-size:30px;color:var(--gray);margin:16px 0 34px;line-height:1.5}}
main{{flex:1;font-size:32px;line-height:1.62}}
main>p{{margin:18px 0}}
h3{{font-family:SerifSC;font-weight:900;font-size:36px;margin:28px 0 8px}}
mark{{background:linear-gradient(transparent 52%,var(--hl) 52%);color:inherit;font-weight:700;padding:0 2px}}
.red{{color:var(--red);font-weight:700}}
.muted{{color:var(--gray);font-size:26px}}
footer{{display:flex;justify-content:space-between;border-top:1px solid var(--line);padding:18px 0 34px;font-size:19px;color:var(--gray);font-family:Georgia,'DejaVu Serif',serif;font-style:italic}}
.pg{{font-style:normal;font-weight:700;color:var(--ink)}}
figure{{display:flex;flex-direction:column;align-items:flex-start}}
figure img{{display:block;border:1px solid #d8d2c7}}
figcaption{{font-size:22px;color:var(--gray);margin-top:12px;line-height:1.4}}
figcaption b{{color:var(--ink)}} .bar{{color:var(--red);margin:0 10px}}
.box{{border-left:8px solid var(--ink);background:var(--soft);padding:22px 28px;margin:22px 0;font-size:29px;line-height:1.6}}
.box.warn{{border-color:var(--red);background:#F6E3E1}}
.box .lab{{font-weight:900;font-size:25px;letter-spacing:2px;color:var(--red);margin-bottom:6px}}
.box:not(.warn) .lab{{color:var(--ink)}}
.steps{{list-style:none}}
.steps li{{display:flex;gap:22px;padding:16px 0;border-bottom:1px solid #d8d2c7;font-size:31px;line-height:1.5}}
.steps i{{font-style:normal;font-family:Georgia,serif;font-weight:700;color:var(--red);font-size:38px;line-height:1.15;min-width:52px}}
.side{{display:flex;gap:40px}} .side .col{{flex:1}}
.pair{{display:flex;gap:28px;justify-content:center;margin-bottom:10px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:26px}} .two .box{{margin:10px 0;font-size:27px}}
.kp{{border-top:6px solid var(--red);background:#fff;padding:26px 34px 20px;box-shadow:0 1px 0 #d8d2c7}}
.kp-lab,.toc-lab{{font-family:Georgia,serif;font-weight:700;letter-spacing:4px;font-size:24px;color:var(--red);margin-bottom:10px}}
.kp ol{{padding-left:40px;font-size:30px;line-height:1.55}} .kp li{{margin:8px 0;padding-left:6px}}
.kp li::marker{{font-family:Georgia,serif;font-weight:700;color:var(--red)}}
.kp.small ol{{font-size:30px}} .kp.small{{margin-top:30px}}
.toc{{margin-top:26px;border-top:2px solid var(--ink)}}
.toc-lab{{margin-top:16px;color:var(--ink)}}
.toc-row{{display:flex;gap:26px;font-size:27px;padding:6px 0;border-bottom:1px solid #d8d2c7}}
.toc-row b{{font-family:Georgia,serif;color:var(--red);min-width:96px}}
.three{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;text-align:center;font-size:28px}}
.ill{{background:#fff;border:1px solid #d8d2c7;padding:18px;margin-bottom:10px}} .ill svg{{width:100%;height:220px}}
.note{{font-size:23px!important;color:var(--gray);line-height:1.5}}
.sw{{display:inline-block;width:26px;height:14px;margin:0 8px 0 18px;vertical-align:middle}} .sw.r{{background:#C9564E}} .sw.y{{background:#E2B013}}
.vs{{display:grid;grid-template-columns:1fr 1fr;gap:0;border:2px solid var(--ink)}}
.vs>div{{padding:26px 28px;font-size:30px;line-height:1.55}} .myth{{background:#ECE7DE;color:#555}} .myth p{{text-decoration:line-through;text-decoration-color:var(--red);text-decoration-thickness:3px}}
.fact{{background:#fff}}
.tag{{font-weight:900;font-size:24px;letter-spacing:2px;margin-bottom:10px;color:var(--red)}} .myth .tag{{color:#555}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:2px solid var(--ink)}}
.cell{{padding:22px 26px 26px 0;border-bottom:1px solid #d8d2c7}} .grid2 .cell:nth-child(odd){{border-right:1px solid #d8d2c7}} .grid2 .cell:nth-child(even){{padding-left:26px}}
.cell h3{{margin:4px 0 8px;font-size:38px}} .cell p{{font-size:28px;line-height:1.6}}
.num{{font-family:Georgia,serif;font-weight:700;font-size:46px;color:var(--red);line-height:1}}
.two.tall .cell{{border-top:2px solid var(--ink);padding-right:0}}
.stats{{display:grid;grid-template-columns:repeat(3,1fr);border-top:2px solid var(--ink);border-bottom:2px solid var(--ink)}}
.stats>div{{padding:26px 20px;border-right:1px solid #d8d2c7}} .stats>div:last-child{{border-right:none}}
.stats .hot{{background:var(--red);color:#fff}} .stats .hot span{{color:#fff}}
.big{{font-family:Georgia,serif;font-weight:700;font-size:78px;line-height:1.05}} .big small{{font-family:SansSC;font-size:28px;margin-left:6px}}
.stats span{{font-size:25px;color:var(--gray);line-height:1.4;display:block;margin-top:8px}}
.tbl{{width:100%;border-collapse:collapse;font-size:34px;text-align:center;margin:8px 0 18px}}
.tbl th{{font-size:26px;color:var(--gray);font-weight:500;border-bottom:2px solid var(--ink);padding:10px}}
.tbl td{{padding:18px 10px;border-bottom:1px solid #d8d2c7;font-family:Georgia,serif;font-weight:700}} .tbl td:first-child{{font-family:SansSC;font-size:28px;text-align:left;color:var(--red)}}
.checks{{list-style:none}} .checks li{{position:relative;padding:20px 0 20px 64px;border-bottom:1px solid #d8d2c7;font-size:30px;line-height:1.55}}
.checks li::before{{content:'!';position:absolute;left:0;top:22px;width:42px;height:42px;border-radius:50%;background:var(--red);color:#fff;font-weight:900;text-align:center;line-height:42px;font-size:28px}}
.refs{{padding-left:36px;font-size:27px;line-height:1.6;margin-bottom:30px}} .refs li{{margin:12px 0}}
/* cover */
.cover{{padding:0}}
.cv-top{{background:var(--red);color:#fff;padding:46px 70px 26px;display:flex;justify-content:space-between;align-items:flex-end}}
.cv-mast{{font-family:Georgia,'DejaVu Serif',serif;font-weight:700;font-size:86px;line-height:.95;letter-spacing:2px}}
.cv-issue{{display:flex;flex-direction:column;align-items:flex-end;font-size:24px;gap:6px;opacity:.95;white-space:nowrap}} .cv-issue span:first-child{{font-family:Georgia,serif;font-weight:700;letter-spacing:3px}}
.cv-body{{padding:34px 70px 0;flex:1;display:flex;flex-direction:column}}
.cv-kicker{{font-family:Georgia,serif;font-style:italic;font-size:32px;color:var(--red);border-bottom:2px solid var(--ink);padding-bottom:14px}}
.cv-title{{font-family:SerifSC;font-weight:900;font-size:100px;line-height:1.12;margin:22px 0 14px}}
.cv-title mark{{background:linear-gradient(transparent 55%,var(--hl) 55%)}}
.cv-sub{{font-size:29px;color:var(--gray);margin-bottom:26px}}
.cv-grid{{display:flex;gap:34px;flex:1}}
.cv-fig{{width:540px;background:#fff;border:1px solid #d8d2c7;padding:18px;display:flex;flex-direction:column;justify-content:center}} .cv-fig img{{width:100%}} .cv-fig span{{font-size:20px;color:var(--gray);margin-top:10px}}
.cv-lines{{list-style:none;flex:1;border-top:4px solid var(--ink)}} .cv-lines li{{font-size:26px;line-height:1.4;padding:12px 0;border-bottom:1px solid #d8d2c7;font-weight:500}}
.cv-lines b{{display:block;font-family:Georgia,serif;color:var(--red);font-size:30px}}
.cv-foot{{font-size:21px;color:var(--gray);padding:20px 70px 30px;border-top:1px solid var(--line);margin:24px 70px 0;padding-left:0;padding-right:0}}
'''
total = len(CARDS)
html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, (b, cls) in enumerate(CARDS, 1):
    html += f'<section class="card {cls}" id="c{i:02d}">' + b.replace('{N}', f'{i:02d} / {total:02d}') + '</section>'
html += '</body></html>'
open(os.path.join(OUT, 'cards.html'), 'w').write(html)
print('cards', total)
