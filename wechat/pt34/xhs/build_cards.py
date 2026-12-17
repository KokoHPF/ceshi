#!/usr/bin/env python3
"""肌骨查体⑥ 肘关节不稳与神经卡压 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 17、18、20 章。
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


SECS = ['不稳的机制','外侧不稳试验','内侧不稳试验','肘部神经卡压']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑥</em></span><span class="issue">肘关节不稳与神经卡压</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 17、18、20 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>6<small>期</small></div></div>
  <div class="cv-topic">肘　·　关节不稳与神经卡压</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('17_4')}"><img src="{b64('20_3')}"></div>
  <div class="cv-row3"><img src="{b64('17_8')}"><img src="{b64('18_4')}"><img src="{b64('20_2')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>两类不稳</div><div><b>02</b>轴移与抽屉</div><div><b>03</b>撑椅与俯卧撑</div>
    <div><b>04</b>外翻应力试验</div><div><b>05</b>桡神经分支</div><div><b>06</b>正中与尺神经</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、不稳的机制 =================
page(0, '肘关节不稳：两种常见类型', '一种多来自脱位，一种多来自反复投掷', f'''
<table class="tbl"><tr><th style="width:22%">约束</th><th style="width:39%">静态</th><th>动态</th></tr>
<tr><td>主要</td><td>肱尺关节、内侧副韧带、<b>外侧尺副韧带</b></td><td rowspan="2">周围肌肉及其筋膜：屈肌—旋前肌、伸肌起点</td></tr>
<tr><td>次要</td><td>桡骨头、关节囊</td></tr></table>
{two(box('后外侧旋转不稳 PLRI', '多见的肘不稳类型，O’Driscoll 1991 年提出。手撑地、肩外展时肘受轴向力，身体在手上内旋，肘承受<b>外旋 + 外翻</b>。损伤由外向内分三期（Horii 环）：外侧尺副韧带 → 其余外侧结构和前后关节囊 → 内侧副韧带。'),
     box('外翻不稳', '多见于<b>过顶投掷</b>，也见于技巧类运动、格斗、橄榄球。反复外翻应力让内侧副韧带被拉长、变薄；韧带不足后，桡骨头和屈肌—旋前肌成为主要的抗外翻结构。'))}
{side(row(F('17_1', '肘内侧淤青：提示内侧副韧带断裂，可能脱位过'), cls='v w300'),
      box('脱位后的“后遗症”', '急性脱位时内外侧韧带都可能断，但慢性残留不稳多来自<b>外侧尺副韧带愈合不良</b>，表现为反复 PLRI。另一方面，有后外侧脱位史的人，多达 58% 存在外翻松弛，内侧也别忽视。'))}''')

page(0, '问诊、望诊、触诊', '不稳不一定表现为“脱出来”', f'''
{two(box('PLRI 的病史', '可能有一次或多次脱位，不少人学会自己复位。主诉可以很模糊：疼、不舒服、打软、卡住、滑动、弹响；在<b>旋后、轻度屈肘并轴向承重</b>时更明显，比如撑着扶手从椅子上站起来。'),
     box('内侧副韧带的病史', '急性：投掷时突然疼，可伴“啪”一声，无法继续投。慢性：后期上举和加速期<b>内侧逐渐疼</b>，球速和准度下降；可伴尺神经症状。'))}
<table class="tbl"><tr><th style="width:22%">步骤</th><th>看什么</th></tr>
<tr><td>望诊</td><td>内侧淤青；积液时肘停在屈曲 70–80°，外侧“软点”（鹰嘴尖、桡骨头、外上髁围成的三角）凹陷消失；伸直位比对携带角</td></tr>
<tr><td>触诊外侧</td><td>软点饱满提示积液或积血；被动旋转前臂摸桡骨头，局部压痛警惕骨折；外上髁压痛可能是外侧尺副韧带撕脱</td></tr>
<tr><td>触诊内侧</td><td>屈肘 <b>50–70°</b>，屈肌—旋前肌移到前方，露出内侧副韧带，从内上髁下缘摸到尺骨高耸结节</td></tr>
<tr><td>活动度</td><td>屈 90° 时可能对合良好，伸直时才失去对合，动态透视或超声见肱尺间隙 &gt;4 mm</td></tr></table>
<div class="stats"><div class="hot"><b>94%</b><span>内侧副韧带压痛的敏感度</span></div><div><b>22%</b><span>特异度很低</span></div><div><b>2 cm</b><span>内上髁远端约 2 cm 处压痛更像韧带</span></div></div>''')

# ================= 二、外侧不稳试验 =================
page(1, '外侧轴移试验与后外侧旋转抽屉', '先让受检者放松，被抱稳了才敢配合', f'''
{two(box('放松是前提', '把受检者手臂夹在检查者上臂与胸壁之间，让对方放心；先说明要做什么、会有什么感觉，动作<b>慢、轻、重复</b>。'),
     box('轴移恐惧试验', '仰卧、患肢举过头，检查者站在床头握住腕和肘：前臂旋后，屈肘过程中施加轻度外翻和轴向压力。出现恐惧、复现症状即阳性。'))}
{row(F('17_3', 'a 伸直位外翻 + 轴向加压，桡骨头向后外半脱位 b 屈到 40° 以上突然复位'), F('17_4', '后外侧旋转抽屉：旋后屈肘 40°，向后推尺桡骨'))}
{two(box('外侧轴移试验', '从完全伸直开始，外翻 + 轴向加压：桡骨头后外侧突起、与肱骨小头之间出现凹陷；屈到 <b>40° 以上</b>时尺桡骨突然复位，可看到、摸到“咔哒”。'),
     box('清醒时不敏感', '清醒状态下轴移试验敏感度仅约 <b>38%</b>，麻醉下可到 1.00；真正的半脱位和复位常需麻醉或关节内注射利多卡因后才能复现。'))}''')

page(1, '撑椅、俯卧撑与桌面复位试验', '门诊就能做的主动恐惧试验', f'''
{row(F('17_5', '撑椅试验：屈肘 90°、前臂旋后、双臂外展宽于肩，只用上肢撑起'), F('17_6', '俯卧撑试验：同样旋后、宽于肩'))}
{row(F('17_7', '桌面复位试验 a 起始 b 下压 c 检查者拇指托住桡骨头'))}
<table class="tbl"><tr><th style="width:24%">试验</th><th style="width:42%">阳性</th><th>敏感度</th></tr>
<tr><td>撑椅试验</td><td>撑起时恐惧、不敢完全伸肘</td><td>87.5%</td></tr>
<tr><td>俯卧撑试验</td><td>完全伸肘时恐惧、保护</td><td>87.5%，与撑椅联合可达 1.00</td></tr>
<tr><td>桌面复位试验</td><td>约屈肘 40° 时痛和恐惧；拇指托住桡骨头后缓解，松开后再现</td><td>原作者报道 1.00</td></tr></table>
<p class="note">三者在清醒受检者中都比轴移试验敏感（88% 到 1.00）；俯卧撑试验受检者感受较差，可放在后面</p>''')

# ================= 三、内侧不稳试验 =================
page(2, '外翻应力试验', '内侧开口只有 1–2 mm，一定要和健侧比', f'''
{row(F('17_8', '屈肘 20–30°、前臂旋前，施加外翻力'), F('20_1', '肱骨外旋、屈肘 20–30°、前臂旋前'))}
{two(box('做法', '固定肱骨，屈肘 <b>20–30°</b> 让鹰嘴离开鹰嘴窝，前臂<b>旋前</b>后施加外翻力。阳性：没有坚实的终点，内侧关节面分开，较健侧多开 ≥2 mm；部分撕裂可能只有内侧痛。'),
     box('为什么要旋前', '旋后位做时，轻度的后外侧旋转不稳会表现得像内侧松弛（假性外翻不稳）。旋前可以排除这种干扰。'))}
<div class="stats"><div class="hot"><b>1–2 mm</b><span>前束完全切断后内侧开口仅增加这么多</span></div><div><b>1.00</b><span>以松弛为标准的特异度</span></div><div><b>18.8%</b><span>以松弛为标准的敏感度</span></div></div>
<p class="note">以疼痛为标准：敏感度约 50%–65%，特异度约 50%–65%。即使经验丰富的检查者，术前也只能在 26%–82% 的确诊者中查出外翻松弛</p>''')

page(2, '动态外翻应力试验与挤奶试验', '在投掷的角度上复现疼痛', f'''
{row(F('17_9', '动态外翻应力试验 a 充分屈肘 b 维持外翻快速伸到 30°'), F('20_3', '坐位，受检者自己托住手臂，检查者腾出手摸内侧'))}
{row(F('17_10', '挤奶试验 a 受检者自己做 b 检查者牵拉拇指'), F('20_2', '仰卧位做法'))}
<table class="tbl"><tr><th style="width:24%">试验</th><th style="width:48%">做法</th><th>要点</th></tr>
<tr><td>动态外翻应力</td><td>肩外展 90°，充分屈肘后加外翻直到肩外旋到头，维持外翻快速伸到 20–30°</td><td>在 <b>120°–70°</b> 之间痛（平均 90°）为阳性；敏感度 1.00、特异度 0.75</td></tr>
<tr><td>挤奶试验</td><td>屈肘超过 90°、前臂旋后，对侧手从肘下抓住患侧拇指往下拉</td><td>查前束后部；痛、恐惧、不稳为阳性，敏感度约 87.5%</td></tr></table>''')

page(2, '运动员的肘：八步走', '两侧都做，别忘了肩和腕', f'''
{box('顺序', '<b>病史 → 望诊 → 触诊 → 被动活动 → 主动活动 → 抗阻活动 → 神经检查 → 利多卡因试验</b>。按这八步，多数运动员的肘不稳能在门诊得出临床判断；每一步都两侧对比。')}
{two(box('和内上髁炎怎么分', '屈肌—旋前肌起点问题：伸肘位<b>抗阻屈腕痛</b>，痛点在屈肌总起点前下方；内侧副韧带问题：内上髁远端约 2 cm 处点状压痛。把腕被动屈曲、旋前再做外翻应力，仍痛更像韧带。两者可以并存。'),
     box('顺带要看', '高、重的投手内侧副韧带损伤更多。老投手可有固定的屈曲外翻畸形，易刺激尺神经；患侧肩外旋增多，<b>盂肱内旋不足</b>与外翻不稳相关；颈部牵涉痛也要排除。'))}
<table class="tbl"><tr><th style="width:30%">附加</th><th>说明</th></tr>
<tr><td>掌长肌在不在</td><td>拇指对小指并屈腕看肌腱；它是重建的移植物来源，北美白人单侧缺如约 3%，双侧约 2.5%</td></tr>
<tr><td>外翻伸直过载</td><td>旋前、外翻并快速伸到底，后内侧痛提示鹰嘴尖骨赘撞入鹰嘴窝</td></tr>
<tr><td>后内侧轴移</td><td>旋前 + 内翻 + 轴向加压；多见于冠突骨折或缺损，清醒时难以完成</td></tr></table>''')

page(2, '内翻应力与外侧微不稳', '顽固的肘外侧痛，可能是轻度不稳', f'''
{side(row(F('20_4', '内翻应力：肱骨充分内旋、屈肘 20–30°'), cls='v w300'),
      box('内翻应力试验', '一手固定肱骨远端内侧，一手在前臂远端外侧施加内收力，查桡侧副韧带。内翻不稳少见，因为身体通常护住肘内侧，很难受到内侧直接撞击。') +
      box('为什么内侧开口小', '内外翻的转动中心在滑车中心，位于中线内侧；所以内侧结构受损时的外翻开口，比外侧受损时的内翻开口<b>小</b>。'))}
<table class="tbl"><tr><th style="width:18%">试验</th><th style="width:48%">做法</th><th>提示</th></tr>
<tr><td>SALT</td><td>拇指沿桡骨头前外侧面滑动按压前关节囊，同时旋后前臂</td><td>关节内滑膜炎；敏感度高、特异度低</td></tr>
<tr><td>PEPPER</td><td>屈肘 90°，拇指按在桡骨头上，伸展肱桡关节加压</td><td>桡骨头软骨病变；敏感、特异</td></tr></table>
<div class="stats"><div class="hot"><b>90%</b><span>顽固外侧肘痛者至少一项阳性</span></div><div><b>20–30°</b><span>内外翻应力的屈肘角度</span></div><div><b>40°</b><span>轴移复位的屈肘角度</span></div></div>''')

# ================= 四、神经卡压 =================
page(3, '肘部神经卡压：先分清是哪根', '电生理和影像不一定能查出来，查体更关键', f'''
<table class="tbl"><tr><th style="width:21%">神经</th><th style="width:34%">常见卡压部位</th><th>表现与关键检查</th></tr>
<tr><td>前臂外侧皮神经</td><td>上臂远端 1/3，肱二头肌与肱肌筋膜之间</td><td>前臂前外侧烧灼痛，被动旋前、过伸加重；局部感觉减退</td></tr>
<tr><td>骨间后神经</td><td>Frohse 弓（多见）、桡侧腕短伸肌腱缘、旋后肌远端</td><td>只有运动症状：伸指、伸拇无力；抗阻旋后痛</td></tr>
<tr><td>桡管综合征</td><td>同上</td><td>外上髁远端约 5 cm 处痛，无力不明显，肌电图阴性</td></tr>
<tr><td>桡神经浅支</td><td>前臂中远段，肱桡肌与桡侧腕长伸肌之间</td><td>手背桡侧麻；Tinel 征</td></tr>
<tr><td>正中神经</td><td>髁上突、Struthers 韧带、腱膜、旋前圆肌两头之间、指浅屈肌弓</td><td>前臂痛麻、乏力；抗阻旋前、中指 PIP 抗阻屈曲</td></tr>
<tr><td>骨间前神经</td><td>旋前圆肌两头之间（多见）</td><td>只有运动：拇、示指末节不能屈，“OK”手势做不圆</td></tr>
<tr><td>尺神经</td><td>Struthers 弓、肌间隔、肘管、Osborne 筋膜</td><td>环指尺侧和小指麻；屈肘试验、Tinel 征</td></tr></table>
<p class="note">怀疑神经卡压时，颈椎和腕部都要查，警惕“双卡”</p>''')

page(3, '桡神经：骨间后神经与桡管', '有麻木想浅支，没有麻木的外侧痛想骨间后神经', f'''
{side(row(F('18_1', 'Maudsley 试验 a 侧面 b 背面'), cls='v w420'),
      box('走行', '桡神经在外上髁上方约 10 cm 处转到前方，在肱桡关节平面分为浅支和深支；深支穿过旋后肌两头之间后称为骨间后神经，在肘下 6–8 cm 出旋后肌。') +
      box('Maudsley 试验', '伸肘、抗阻伸<b>中指</b>，桡侧腕短伸肌起点痛。需要和网球肘鉴别。'))}
<table class="tbl"><tr><th style="width:30%">抗阻旋后</th><th>提示</th></tr>
<tr><td>屈肘位更痛</td><td>屈肘时旋后主要靠旋后肌，提示 <b>Frohse 弓处骨间后神经卡压</b></td></tr>
<tr><td>伸肘位更痛</td><td>伸肘时肱二头肌主导旋后，更像远端腱部分损伤、腱病或滑囊炎</td></tr></table>
{two(box('骨间后神经', '只有运动症状：伸指、伸拇无力，腕伸时偏向桡侧；内侧支受累可出现“假性尺侧爪形手”。压痛点在外上髁前下方 5–10 cm，要和健侧比。'),
     box('桡管综合征', '又称“顽固网球肘”。疼痛在外上髁外下方约 5 cm，旋后时加重；没有明显无力，肌电图阴性，检查方法与骨间后神经相同。'))}''')

page(3, 'Wartenberg 综合征', '桡神经浅支：手表、手镯也能压到它', f'''
{two(box('在哪里', '桡神经浅支在肱桡肌深面下行，在<b>桡骨茎突近端约 9 cm</b> 处从肱桡肌与桡侧腕长伸肌之间穿出到皮下。'),
     box('原因', '外在：手表、手镯、橡皮筋。内在：肿物、外伤、纤维束带、异常肌肉。'))}
<table class="tbl"><tr><th style="width:30%">检查</th><th>做法与提示</th></tr>
<tr><td>被动牵拉</td><td>前臂旋前、腕被动屈曲并尺偏，维持 <b>1 分钟</b>，手背桡侧麻加重</td></tr>
<tr><td>主动抗阻</td><td>前臂旋后、腕背伸抗阻 30 秒</td></tr>
<tr><td>Tinel 征</td><td>茎突近端约 9 cm 处阳性；只在茎突处阳性，提示只是背侧分支受压</td></tr>
<tr><td>Finkelstein 试验</td><td>也可阳性（牵拉神经），所以要和桡骨茎突狭窄性腱鞘炎鉴别</td></tr></table>
{box('前臂外侧皮神经', '来自肌皮神经，管前臂前外侧到大鱼际的感觉。卡压少见：前臂前外侧烧灼痛，被动旋前和肘过伸时加重；轻触找感觉减退区。要和网球肘、桡管综合征鉴别；肌电图阴性也不能排除。')}
<p class="note">这几种情况电生理价值有限，局部利多卡因阻滞后症状暂时缓解，有助于判断</p>''')

page(3, '正中神经：旋前圆肌综合征', '常被当成“不典型腕管综合征”', f'''
{row(F('18_2', 'a 中指 PIP 抗阻屈曲 b 抗阻旋前'), F('18_3', '前臂旋后位抗阻屈肘，检查者避开腕管'))}
{two(box('和腕管怎么分', '症状和活动相关，<b>夜间麻木不突出</b>，Phalen 征阴性；手掌感觉异常提示卡压点在腕管以上（掌皮支在腕管近端发出）。约 5% 的正中神经症状来自这里。'),
     box('四个卡压点', '髁上突与 Struthers 韧带（髁上突约见于 1%–3% 的人，在内上髁近端约 5 cm）；肱二头肌腱膜；<b>旋前圆肌两头之间</b>（多见，内上髁远端 2–4 cm）；指浅屈肌弓。'))}
<table class="tbl"><tr><th style="width:34%">试验</th><th>牵拉的卡压点</th></tr>
<tr><td>中指 PIP 抗阻屈曲</td><td>指浅屈肌弓</td></tr>
<tr><td>抗阻旋前 30 秒</td><td>旋前圆肌；伸肘做时肱骨头更紧</td></tr>
<tr><td>旋后位抗阻屈肘</td><td>肱二头肌腱膜</td></tr>
<tr><td>肘窝下约 5 cm 按压 + 抗阻旋前</td><td>旋前圆肌近端</td></tr></table>''')

page(3, '骨间前神经：OK 手势做不圆', '只有运动障碍，没有感觉改变', f'''
{side(row(F('18_4', 'Kiloh–Nevin 征 a 正常 b 骨间前神经受损'), cls='v w420'),
      box('支配', '拇长屈肌、示指和中指的指深屈肌、旋前方肌。真正的骨间前神经卡压只有运动障碍，主诉是前臂说不清的痛，加上拇指、示指无力。') +
      box('OK 手势', '受检者用拇指尖碰示指尖。末节不能屈，指腹相贴、做不成圆形，即 <b>Kiloh–Nevin 征</b>。'))}
{two(box('旋前方肌单独测', '<b>屈肘位</b>抗阻旋前，让旋前圆肌肱骨头放松，再和健侧比。'),
     box('解剖变异', 'Martin–Gruber 吻合（正中与尺神经运动支相连）见于 7%–23% 的人；Struthers 韧带见于 0.6%–2.7%，由它引起的卡压约占 0.5%。'))}
<div class="stats"><div class="hot"><b>3</b><span>块肌肉：拇长屈肌、指深屈肌（示、中指）、旋前方肌</span></div><div><b>0</b><span>感觉改变</span></div><div><b>OK</b><span>做不圆即阳性</span></div></div>''')

page(3, '尺神经：肘管综合征', '上肢第二多见的神经卡压，仅次于腕管', f'''
<div class="stats"><div class="hot"><b>7 倍</b><span>屈肘时肘管内压力可升高到这么多</span></div><div><b>20–30 岁</b><span>多与外伤有关</span></div><div><b>50–60 岁</b><span>多与退变有关</span></div></div>
{two(box('表现', '环指尺侧半和小指间断麻木、刺痛，与肩、肘姿势有关；系扣子等精细动作困难，交叉手指困难；手内在肌和拇收肌萎缩，尺侧爪形手。<b>疼痛不多见</b>，前臂感觉正常。'),
     box('诱因', '睡觉时长时间屈肘、尺神经在屈肘时滑到内上髁前方、滑车上肘肌等异常肌肉、肿物、肘外翻畸形、骨折和脱位后遗、骨关节炎；运动员内侧副韧带松弛也会牵拉尺神经。'))}
<table class="tbl"><tr><th style="width:28%">检查</th><th>要点</th></tr>
<tr><td>屈肘试验</td><td>屈肘维持 30 秒，复现麻木刺痛</td></tr>
<tr><td>Tinel 征</td><td>沿神经叩击，帮助确定主要卡压点</td></tr>
<tr><td>神经滑脱</td><td>先完全伸肘，两指按在内上髁上，让受检者屈肘，可摸到神经滑出；同法可发现弹响的三头肌</td></tr>
<tr><td>外翻应力</td><td>屈肘 30°，旋前、旋后各做一次；旋后位可因后外侧旋转不稳出现假阳性</td></tr>
<tr><td>影像</td><td>动态超声看滑脱和狭窄；磁共振 T2 上尺神经信号增高较常见</td></tr></table>''')

page(None, '本期小结', '把试验放回到问题里', f'''
<table class="tbl"><tr><th style="width:30%">想查</th><th>首选</th></tr>
<tr><td>后外侧旋转不稳</td><td>撑椅、俯卧撑、桌面复位（清醒时）；轴移、旋转抽屉（放松或麻醉下）</td></tr>
<tr><td>内侧副韧带</td><td>屈肘 50–70° 触诊；旋前位外翻应力；动态外翻应力；挤奶试验</td></tr>
<tr><td>投掷者后内侧痛</td><td>外翻伸直过载试验</td></tr>
<tr><td>顽固外侧痛</td><td>SALT、PEPPER；Maudsley；屈伸两种位置抗阻旋后</td></tr>
<tr><td>前臂痛麻</td><td>按卡压点逐个加压和牵拉；颈椎、腕部一起查</td></tr></table>
{two(box('三个容易错的地方', '外翻应力在旋后位做，容易把外侧不稳当成内侧松弛；外翻松弛不明显不等于韧带完好；肌电图阴性不能排除神经卡压。', 'warn'),
     box('来源与说明', '整理自 Lane、Gobbi 等主编《肌骨体格检查的艺术》（Springer/ISAKOS，2023）第 17、18、20 章，图片为原书插图。读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体检查请在专业人员指导下进行。'))}''')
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
