#!/usr/bin/env python3
"""常见肌肉问题的手法处理 ⑤ 足与踝 —— 图文卡片（1080×1440）。
内容整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（Soft Tissue Therapy for the Lower Limb, Human Kinetics 2025）第 6 章。
照片为原书图按图框裁切、未改动（本章图中无英文标注）。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64
from PIL import Image

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []


def src(n): return os.path.join(WORK, f'fig6_{n}.png')


def b64(n): return 'data:image/png;base64,' + base64.b64encode(open(src(n), 'rb').read()).decode()


def asp(n):
    w, h = Image.open(src(n)).size; return w / h


def F(n, cap, no=None):
    return (n, cap, no or n.replace('zh', ''))


def row(*figs, cls=''):
    sa = sum(asp(f[0]) for f in figs); gaps = 22 * (len(figs) - 1)
    inner = ''.join(f'<figure style="flex:{asp(f[0]):.4f} 1 0"><img src="{b64(f[0])}"><figcaption><b>图 6.{f[2]}</b><i>｜</i>{f[1]}</figcaption></figure>' for f in figs)
    return f'<div class="frow {cls}" style="--sa:{sa:.4f};--gp:{gaps}px">{inner}</div>'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><span>{i+1}</span><div>{t}</div></li>' for i, t in enumerate(items)) + '</ol>'


def box(label, html, kind=''):
    return f'<div class="box {kind}"><b class="lab">{label}</b>{html}</div>'


def side(fig_html, text_html, rev=False):
    return f'<div class="side{" rev" if rev else ""}">{fig_html}<div class="txt">{text_html}</div></div>'


def two(a, b): return f'<div class="two"><div class="col">{a}</div><div class="col">{b}</div></div>'


SECS = ['踝扭伤', '踝骨折', '跟腱病', '踝僵硬', '足底筋膜炎', '扁平足', '高弓足', '足外翻', '足内翻']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">常见肌肉问题的手法处理<em>⑤</em></span><span class="issue">足与踝</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 约翰逊《下肢软组织疗法》第 6 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">下肢软组织疗法 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">常见肌肉问题的<br>手法处理</div><div class="cv-no"><small>第</small>5<small>期</small></div></div>
  <div class="cv-topic">踝扭伤　·　跟腱　·　足底　·　足形态</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('2a')}"><img src="{b64('2b')}"><img src="{b64('2c')}"><img src="{b64('3a')}"><img src="{b64('3b')}"></div>
  <div class="cv-row3"><img src="{b64('11')}"><img src="{b64('9b')}"><img src="{b64('15c')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>踝扭伤</div><div><b>02</b>踝骨折</div><div><b>03</b>跟腱病</div>
    <div><b>04</b>踝僵硬</div><div><b>05</b>足底筋膜炎</div><div><b>06</b>扁平足</div>
    <div><b>07</b>高弓足</div><div><b>08</b>足外翻</div><div><b>09</b>足内翻</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 约翰逊《下肢软组织疗法》2025 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、踝扭伤 =================
page(0, '踝扭伤：别当成小伤', '多为内翻扭伤，外侧韧带受损；外翻扭伤伤的是内侧三角韧带', f'''
{two(box('常见表现', '疼痛、肿胀，有时瘀青，<b>不敢负重而跛行</b>。严重内翻扭伤可能把<b>第五跖骨</b>撕脱骨折；严重外翻可伤及腓骨远端。'),
     box('冰敷加压抬高，还用吗', '荷兰共识（2018）：<b>不建议</b>冰敷、加压、抬高加制动，主张<mark>尽早开始有指导的训练</mark>；英国国家指南（2020）仍建议伤后 24–48 小时内做“保护 + 冰敷加压抬高”。'))}
{side(row(F('1', '抬高休息位，在这个姿势下活动踝'), cls='v w420'),
      box('手法的定位', '只作为<b>训练的配合</b>，不单独使用。急性期、亚急性期<span class="red">不推揉、不被动拉伸</span>，避免撕开正在修复的组织。', 'warn') +
      box('为什么要动', '踝活动能让新生胶原<b>排列得更顺</b>，比完全制动更好。'))}
<div class="stats"><div><b>19</b><small>项研究</small><span>系统综述</span></div><div><b>6567</b><small>人</small><span>外侧踝扭伤</span></div><div class="hot"><b>再扭伤</b><span>崴过一次，就是再崴的危险因素</span></div></div>
<p class="tight">恢复的一大障碍是大众觉得<mark>“崴个脚而已，不用管”</mark>，要跟对方讲清楚。</p>''')

page(0, '踝扭伤：先勾绷，再内外翻', '不负重、在不痛范围内，尽早开始活动', f'''
{row(F('2a', 'a 勾脚', '2'), F('2b', 'b 中立', '2'), F('2c', 'c 绷脚', '2'), F('3a', 'a 内翻', '3'), F('3b', 'b 外翻', '3'))}
{two('<h3>活动顺序</h3>' + steps(['抬高脚（图 6.1），先做<b>勾脚、绷脚</b>', '再逐步加入<b>内翻、外翻</b>', '所有方向的活动度都要找回来']) +
     box('为什么先勾绷', '休息时踝自然下垂，久了踝后侧会僵、小腿后侧肌肉变短；勾绷也更容易做。内外翻难，但<b>迟早要练</b>。'),
     box('仰卧做更好', '利于淋巴回流、帮助消肿。') +
     box('推揉', '早期只做<b>非常轻的推抚</b>；能耐受主动活动后，<b>俯卧屈膝</b>，从踝推向膝，借重力消肿。') +
     box('护踝', '综述（2022）：有证据支持用护踝，<mark>软性护踝</mark>更利于早点回到日常活动。'))}''')

# ================= 二、踝骨折 =================
page(1, '踝骨折：先获同意，再慢慢动', '胫腓骨远端或距骨骨折，常伴韧带损伤；骨质疏松者可能轻微受力就骨折', f'''
<div class="stages">
 <div class="st r"><b>急性期</b><p><span class="red">禁止推揉和拉伸</span></p></div>
 <div class="st t"><b>亚急性期</b><p>痛、肿减轻，但远没长好，<b>仍需谨慎</b></p></div>
 <div class="st k"><b>愈合后</b><p>活动、拉伸<mark>足部和脚趾关节</mark></p></div>
</div>
{two(box('能动的时候', '无并发症、<b>主诊医师同意</b>后，按亚急性期踝扭伤处理：做图 6.2、6.3 的主动活动，<span class="red">不做负重拉伸</span>。打石膏、戴支具时不一定能做。'),
     box('对方不敢动', '很多人怕再伤到。可以告诉对方：<b>有些不适是愈合的正常现象，剧痛不是</b>；从慢、轻的动作开始，往往就能进步。'))}
{two(box('别忘了脚', '踝制动后，<b>足部和脚趾关节</b>也会变僵：骨折愈合后要活动、拉伸，方法见足底筋膜炎部分。'),
     box('力量和平衡', '骨折后下肢力量普遍下降，<mark>力量和平衡训练必不可少</mark>。'))}
<div class="stats"><div><b>50</b><small>人</small><span>不稳定踝骨折，6 周部分负重</span></div><div><b>+器械</b><span>常规复健加持续被动活动器械</span></div><div class="hot"><b>更早</b><span>问卷、平衡都更好，返岗更早（2018）</span></div></div>''')

# ================= 三、跟腱病 =================
page(2, '跟腱病：先减负荷，再谈手法', '人体粗壮、强韧的肌腱，血供却差；多因过度使用、负荷过大', f'''
{two(box('常见表现', '<b>早晨起床一负重</b>就痛，有时肿；重复动作加重，影响运动。不只运动人士，<b>职业负荷</b>也会导致；足过度内旋可能是诱因。'),
     box('先做的事', '动手前，先帮对方找出并<mark>减少让跟腱超负荷的活动</mark>，调整运动方式。'))}
<div class="flow"><span>大腿后侧</span><i>→</i><span>小腿</span><i>→</i><span>跟腱</span><i>→</i><span>足底</span></div>
<p class="tight">筋膜一路相连：跟腱僵硬、缺乏弹性会增加跟腱病风险，所以<b>腘绳肌、小腿、足底</b>的推揉、扳机点放松和拉伸都有帮助。</p>
<div class="three">
{box('推揉', '拉伸前先推小腿；横向摩擦证据有限，但慢性期<b>经验上有用</b>。')}
{box('拉伸', '<span class="red">急性期禁止主动、被动拉伸</span>；亚急性期两种都做，腓肠肌、比目鱼肌都要拉。', 'warn')}
{box('松解', '亚急性期可用小腿、腘绳肌的软组织松解。')}
</div>
{two(box('力量', '与踝扭伤不同，亚急性和慢性期<b>负重可能有益</b>：跟腱能承受很大的力，关键是<mark>可控的渐进加载</mark>。'),
     box('转介', '可找物理复健师、整骨师等做<b>步态分析</b>；关节功能有问题，转介做关节松动。'))}''')

# ================= 四、踝僵硬 =================
page(3, '踝僵硬：先找出哪个方向受限', '久坐、伤后制动、当年没好好恢复，都会留下僵硬', f'''
{row(F('4a', 'a 主动绷脚', '4'), F('4b', 'b 被动绷脚', '4'))}
{row(F('5a', 'a 站在毛巾上，主动外翻', '5'), F('5b', 'b 侧卧被动外翻', '5'))}
{two(box('先推再拉', '整条腿和踝先推揉，让组织活动开。判断是<b>某个方向</b>受限还是整个踝都僵。'),
     box('绷脚与外翻', '被动绷脚时<span class="red">别把踝前侧拉过头</span>；外翻难，站在毛巾上能拉内翻肌；平衡差的人用被动外翻，<b>侧卧、踝下垫小毛巾卷</b>。', 'warn'))}''')

page(3, '踝僵硬：勾脚要超过 90°', '只恢复到 90° 能站平，但会影响正常走路', f'''
{row(F('6a', 'a 休息时踝自然下垂', '6'), F('6b', 'b 用力被动拉也只到 90° 左右', '6'))}
{side(row(F('7a', 'a 脚尖垫木块', '7'), F('7b', 'b 一腿后撤', '7')),
      box('常见错误', '<span class="red">只把背屈练到 90°</span>：站得平，走路却受限。', 'warn') +
      box('借体重', '小腿很强，被动拉很难超过 90°；<mark>主动拉伸借体重</mark>，踝角能小于 90°。') +
      box('卧床的人', '将来还要走路的，可以先做被动背屈拉伸。'))}
<p class="tight"><b>别漏了脚趾：</b>长屈趾肌的肌腱跨过踝关节，会影响踝的活动度，拉脚趾（尤其屈肌）也很重要。</p>''')

# ================= 五、足底筋膜炎 =================
page(4, '足底筋膜炎：不只是“炎”', '病因仍不清楚：过度牵拉致微损伤、炎症、退变，称“筋膜病”或许更准确', f'''
{side(row(F('8', '用拳轻推足底'), cls='v w420'),
      box('推揉', '足底经跟骨与小腿筋膜相连：推、拉一处，另一处也会更有延展性。用手指<b>分开、拉伸跖骨头</b>附近的组织；很多人足底很痛，<span class="red">可只推小腿</span>。'))}
<div class="stats"><div><b>100</b><small>人</small><span>内侧腓肠肌、足底方肌扳机点与足底筋膜炎强相关</span></div><div><b>42</b><small>人</small><span>放松腓肠肌、比目鱼肌和足底筋膜</span></div><div class="hot"><b>3×4</b><small>周</small><span>每周 3 次，走路痛明显减轻</span></div></div>
<p class="tight">另外，比目鱼肌、胫骨后肌、拇收肌、长收肌的扳机点也与之相关（2020）；42 人研究中，<b>站立、上下楼时的疼痛</b>也下降了（2018）。</p>
{row(F('9a', 'a 主动伸趾', '9'), F('9b', 'b 被动伸趾', '9'))}''')

page(4, '足底筋膜炎：拉伸与小球', '美国足踝外科学会共识：拉伸稳妥有效', f'''
{row(F('10', '借体重伸趾，拉伸足底'), F('11', '坐着用小球滚足底'))}
<div class="flow"><span>推小腿</span><i>→</i><span>拉腘绳肌<br><small>和小腿</small></span><i>→</i><span>伸趾<br><small>绷紧足底</small></span><i>→</i><span>坐着滚小球</span></div>
{two(box('一起拉', '筋膜从大腿后侧连到足底：<b>腘绳肌、小腿拉伸</b>都要做；把脚趾往上伸，能绷紧足底筋膜。') +
     box('足部僵硬', '可转介物理复健、整骨、脊骨神经专科，<b>逐块松动</b>足部和脚趾的骨头。'),
     box('借体重', '图 6.10 力量大，但对部分人、急性期<b>可能太痛</b>。', 'warn') +
     box('小球', '用高尔夫球这类硬球，<mark>坐着慢慢滚</mark>，拉开一小块一小块筋膜；<span class="red">别站上去踩</span>。', 'warn'))}''')

# ================= 六、扁平足 =================
page(5, '扁平足：控制跟骨外翻', '常痛在胫骨后肌腱附近，单腿提踵困难', f'''
{two(box('僵硬型', '结构异常导致的僵硬扁平足，手法无效', 'warn'), box('柔软型', '重点是负重时<mark>防止过度内旋</mark>，也就是控制跟骨外翻'))}
{two(box('推揉与拉伸', '足和腿的推揉都可缓解疼痛；小腿拉伸，加上图 6.9–6.11 的足底拉伸。') +
     box('足趾灵活训练', '常用来练足内在肌，但<b>效果并不比一般运动更好</b>（2009）。'),
     box('牵一发动全身', '足骨位置一变，<b>整条运动链</b>都会受影响：别处的症状可能减轻，也可能加重。', 'warn') +
     box('体重', '美国足踝外科学会（2023）：超重者<mark>减重</mark>，足弓负担小，症状可减轻；必要时转介营养师。'))}
{two(box('鞋垫', '中等证据：改善步行功能、省力；减痛、减少后足外翻的证据较弱（2014）。'),
     box('胫骨后肌功能不全', '穿<b>平底、系带、能放鞋垫</b>的鞋可能有帮助。转介足踝专科、手法专科松动足骨。'))}''')

# ================= 七、高弓足 =================
page(6, '高弓足：练平衡，配鞋垫', '前脚掌和足跟受力大，跖骨头处疼痛，有人觉得站不稳', f'''
{two(box('手法能改足形吗', '神经系统疾病导致的高弓足，手法无效；除鞋垫外，其他方法缺乏有效证据（2007）', 'warn'), box('能做的', '减痛、练平衡，配合<mark>定制鞋垫</mark>（研究显示获益明显）'))}
<div class="three">
{box('推揉', '推揉拉伸足底筋膜、被动伸趾，可能缓解疼痛，但<b>很少证据显示能改变足形</b>。')}
{box('拉伸', '拉伸<b>腓肠肌</b>被推荐为非开刀的有用方法（2005），见上一期小腿拉伸。')}
{box('平衡训练', '改变不了足形，但能提高平衡，<mark>减少崴脚等损伤</mark>。')}
</div>
<table class="tbl"><tr><th></th><th>扁平足</th><th>高弓足</th></tr>
<tr><td>受力</td><td>足弓塌陷，胫骨后肌腱附近痛</td><td>前脚掌、足跟受力大，跖骨头处疼</td></tr>
<tr><td>手法</td><td>柔软型可做，僵硬型无效</td><td>神经性无效，主要减痛</td></tr>
<tr><td>拉伸</td><td>小腿 + 足底</td><td>腓肠肌为主</td></tr>
<tr><td>鞋垫目的</td><td>控制过度内旋</td><td>对线后足、给外侧减负</td></tr></table>
{two(box('足踝专科', '鞋垫、改鞋、支具可能有帮助（2023）；目的是<b>重新对线后足、给足外侧减负</b>。'),
     box('同样要提醒', '足骨位置改变会影响整条运动链，<span class="red">别处症状可能加重</span>。', 'warn'))}''')

# ================= 八、足外翻 =================
page(7, '足外翻：放松腓骨肌，加强内翻', '跟骨外翻、足内旋、内侧纵弓塌陷；踝外侧受压，内侧被拉紧', f'''
{row(F('12', '侧卧，松解腓骨肌'), F('13', '主动拉伸腓骨肌'))}
{two(box('推揉', '推偏短的<b>腓骨肌</b>，可能还有腓肠肌、比目鱼肌，能减轻张力，但<b>改不了足结构</b>。') +
     box('松解', '对方先外翻；静压小腿外侧，保持压力让对方内翻，由近到远。腿可垫枕。<span class="red">别压到腓骨头处的神经</span>。', 'warn'),
     box('拉伸与力量', '主动拉腓骨肌；腘绳肌、内收肌紧也一起拉。练<b>足内翻肌</b>和无力的<b>臀肌</b>，改善整体力量和平衡。') +
     box('贴布', '研究结论不一：一项发现弹力贴布纠正不了过度内旋（2014），另一项发现走路、慢跑时有效（2005）。'))}
{side(row(F('14', '要避免的坐姿（摄影：Emma Kelly）')),
      box('日常提醒', '坐时别把脚勾在椅子腿上，会把足推向外翻。小腿外侧整体做肌筋膜放松；<mark>鞋垫控制内旋</mark>对下肢疼痛和功能影响很大，转介足踝专科。'))}''')

# ================= 九、足内翻 =================
page(8, '足内翻：处理内侧，加强外翻', '跟骨向中线移、内侧纵弓更高；踝内侧受压，外侧被拉紧', f'''
{row(F('15a', 'a 侧卧推小腿内侧', '15'), F('15b', 'b 毛巾垫高，暴露踝内侧', '15'), F('15c', 'c 用大腿垫高', '15'))}
{row(F('16a', 'a 站在毛巾上拉内翻肌', '16'), F('16b', 'b 主动拉长屈拇肌', '16'), F('16c', 'c 被动拉长屈拇肌', '16'))}
{two(box('推揉与拉伸', '偏短的是<b>足底内侧</b>和踝内侧：推、拉这里，<span class="red">压力别太大</span>。教对方把折小毛巾垫在<b>足外侧</b>下站着，拉内侧和内翻肌。') +
     box('力量', '练<b>足外翻肌</b>。'),
     box('鞋垫', '控制支撑期旋后，对下肢疼痛和功能影响很大；外侧楔形鞋垫能减轻膝内侧骨关节炎症状（2012）。') +
     box('注意', '若同时有 X 型腿，纠正旋后的鞋垫<span class="red">可能加重 X 型腿</span>。', 'warn'))}''')

# ================= 小结 =================
page(None, '这些事，别做', '本期九个问题的手法红线', f'''
<div class="redlines">
<div><b>踝扭伤</b><p>当成小伤不恢复；急性期推揉、被动拉伸</p></div>
<div><b>踝骨折</b><p>急性期推揉、拉伸；未获同意就活动</p></div>
<div><b>跟腱病</b><p>不减负荷只做手法；急性期拉伸</p></div>
<div><b>踝僵硬</b><p>背屈只练到 90°；绷脚拉过头</p></div>
<div><b>足底筋膜炎</b><p>站在小球上踩；足底太痛还硬推</p></div>
<div><b>扁平足 / 高弓足</b><p>以为手法能改变足形</p></div>
<div><b>足外翻</b><p>坐时勾椅子腿；压腓骨头附近</p></div>
<div><b>足内翻</b><p>内侧压太重；忽视 X 型腿</p></div>
</div>
{box('来源与说明', '整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（人体运动出版社，2025）第 6 章。照片按原书图框裁切、未改动；图 6.14 摄影 Emma Kelly。原书受版权保护，本卡片为读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体手法请在专业人员指导下进行。')}''')

EXTRA = '''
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
