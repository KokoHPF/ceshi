#!/usr/bin/env python3
"""肌骨查体⑦ 肘部肌腱病、间室综合征与儿童肘 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 19、21、22 章。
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


SECS = ['肘部肌腱病','筋膜间室综合征','儿童肘']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑦</em></span><span class="issue">肘部肌腱病、间室综合征与儿童肘</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 19、21、22 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>7<small>期</small></div></div>
  <div class="cv-topic">肘　·　网球肘、间室综合征与儿童肘</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('19_1')}"><img src="{b64('19_6')}"></div>
  <div class="cv-row3"><img src="{b64('19_10')}"><img src="{b64('22_4')}"><img src="{b64('19_4')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>网球肘试验</div><div><b>02</b>高尔夫球肘</div><div><b>03</b>二、三头肌腱</div>
    <div><b>04</b>间室综合征</div><div><b>05</b>儿童肘查体</div><div><b>06</b>儿童肘骨折</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、肌腱病 =================
page(0, '肘部肌腱病：先问五个问题', '多见于 35–55 岁的体力劳动者和运动人士', f'''
<table class="tbl"><tr><th style="width:18%">问</th><th>内容</th></tr>
<tr><td>怎么开始</td><td>痛是怎么出现的？有没有受伤动作？</td></tr>
<tr><td>在哪里</td><td>哪里痛？能用一根手指指出来吗？</td></tr>
<tr><td>什么时候</td><td>什么时候开始？时有时无还是一直痛？</td></tr>
<tr><td>多严重</td><td>有多痛？影响日常和运动吗？</td></tr>
<tr><td>什么诱发</td><td>哪些动作加重？什么药物或方法能缓解？</td></tr></table>
<table class="tbl"><tr><th style="width:16%">部位</th><th style="width:26%">常见肌腱病</th><th>要鉴别</th></tr>
<tr><td>外侧</td><td>外上髁炎（网球肘）</td><td>颈神经根病、肱桡关节炎、桡管综合征、后外侧旋转不稳、滑膜皱襞、肱骨小头剥脱性骨软骨炎、Panner 病</td></tr>
<tr><td>内侧</td><td>内上髁炎（高尔夫球肘）</td><td>内侧不稳、肘管综合征、弹响三头肌、尺侧副韧带撕裂</td></tr>
<tr><td>后方</td><td>三头肌腱损伤</td><td>鹰嘴滑囊炎</td></tr>
<tr><td>前方</td><td>二头肌远端腱损伤</td><td>二头肌桡骨滑囊炎</td></tr></table>
{box('病史还要问', '职业、运动、利手、有无赔偿纠纷；风湿病、代谢病；用药史：<b>合成类固醇、皮质类固醇、喹诺酮类抗菌药</b>。病史、查体和诱发试验越一致，判断越可靠。')}''')

page(0, '网球肘：痛在外上髁前下方', '桡侧腕短伸肌起点的退变性腱病', f'''
{two(box('典型的人', '中年、反复用手、手臂振动或别扭姿势：体力劳动者、业余运动人士。男女相当，<b>利手侧</b>多见；起病隐匿、逐渐加重。'),
     box('典型的痛', '外上髁及周围痛，沿伸肌向前臂放射；旋后和伸腕时加重。可从间断隐痛到持续锐痛，影响睡眠、握力，有时伸肘末段受限。'))}
{two(box('查体', '从颈椎、肩开始，再到肘、腕、手，和健侧比。压痛在外上髁<b>稍前、稍远</b>处，即桡侧腕短伸肌起点。多次局部注射皮质类固醇后，可见皮肤色素减退、软组织萎缩。'),
     box('想想别的病', '年龄 <b>&lt;25 岁或 &gt;65 岁</b>；明确外伤后急性起病；痛在软点或更远的前臂而不在外上髁；旋转前臂有摩擦音。出现这些情况，要先排除其他问题。', 'warn'))}
<div class="stats"><div class="hot"><b>35–55</b><span>岁，多见年龄段</span></div><div><b>1:1</b><span>男女比例相当</span></div><div><b>80%</b><span>握力测试敏感度；伸肘位握力比屈肘位低约 8% 即有提示意义</span></div></div>
<p class="note">常与桡管综合征、颈神经根病、同侧肩僵硬或肩胛运动障碍并存，后两者改变肘的运动方式，导致肘过度使用</p>''')

page(0, '网球肘的诱发试验', '主动收缩或被动牵拉伸肌，外上髁处痛', f'''
{row(F('19_1', 'Cozen 试验：伸肘、旋前、桡偏位抗阻伸腕'), F('19_2', 'Maudsley 试验：抗阻伸中指'))}
{row(F('19_3', 'Mill 试验：伸肘、充分旋前，被动屈腕'), F('19_4', 'Polk 试验：屈肘、旋前提重物'), F('19_5', '提椅试验'))}
<table class="tbl"><tr><th style="width:20%">试验</th><th>做法</th></tr>
<tr><td>Cozen</td><td>手臂前伸、伸肘、伸腕、旋前，抗阻背伸腕；腕保持桡偏时更针对桡侧腕长、短伸肌</td></tr>
<tr><td>Maudsley</td><td>伸肘、腕中立、旋前，抗阻伸中指；合并桡管综合征时更痛，痛点在更远处</td></tr>
<tr><td>Mill</td><td>手臂贴身、伸肘、充分旋前，检查者被动屈腕</td></tr>
<tr><td>Polk / 提椅</td><td>旋前位提约 2.5 kg 的物体；或旋前、伸肘、用三指提起椅背</td></tr>
</table>''')

page(0, '高尔夫球肘：屈肌—旋前肌起点', '同样的思路，方向反过来', f'''
{row(F('19_6', '反向 Mill 试验：伸肘、旋后，被动伸腕'), F('19_7', '抗阻屈腕'), F('19_8', '抗阻旋前'))}
{row(F('19_9', 'Polk 试验：屈肘、旋后提重物'), F('19_10', '脸颊试验：肩部分外展，用手指按压自己的脸颊'))}
{two(box('表现', '中年运动人士或工人，反复屈腕、旋前。内上髁屈肌—旋前肌起点压痛，<b>伸肘、旋后位抗阻屈腕</b>时加重；痛可向前臂放射。'),
     box('抗阻旋前比屈腕更痛', '提示<b>旋前圆肌</b>受累更多。高尔夫球肘可与网球肘、肘管综合征并存：要查 Tinel 征、完整的感觉运动检查，并评估尺侧副韧带稳定性。'))}''')

page(0, '二、三头肌腱：补充几项', '详细试验见第⑤期，这里补充本章的数据', f'''
{row(F('19_12', '主动旋转试验：旋前时肌腹被拉长，旋后时变短变鼓'), F('19_13', '三头肌跌落试验（仰卧做法）'), F('19_14', '三头肌挤压试验'))}
<table class="tbl"><tr><th style="width:30%">二头肌远端腱</th><th>数据或要点</th></tr>
<tr><td>钩拉试验</td><td>完全断裂：敏感度 80%–1.00，特异度 1.00；摸到索状结构不能排除部分撕裂</td></tr>
<tr><td>被动旋转试验</td><td>敏感度 95%，特异度 1.00</td></tr>
<tr><td>滞后征</td><td>检查者把前臂放到充分旋后后松手，前臂滑向旋前即阳性</td></tr>
<tr><td>BCI &gt;6 cm / BCR &gt;1.2</td><td>BCI 敏感度 90%；BCR 敏感度 96%、特异度 80%</td></tr></table>
{box('三头肌腱病', '多见于肌肉发达的男性运动人士或体力劳动者，是肘部肌腱病中少见的一类。慢性腱病：鹰嘴止点反复痛，抗阻伸肘加重。完全断裂时外侧扩张部或肘肌仍可提供部分伸肘，只有<b>少数人</b>完全不能抗重力伸肘，容易漏诊。')}''')

# ================= 二、筋膜间室综合征 =================
page(1, '上肢筋膜间室综合征', '“时间就是肌肉”', f'''
<table class="tbl"><tr><th style="width:18%">部位</th><th style="width:30%">间室</th><th>要点</th></tr>
<tr><td>上臂</td><td>前、后两个</td><td>正中、尺、桡神经和前臂内外侧皮神经都在前间室内走行</td></tr>
<tr><td>前臂</td><td>掌侧（浅、深）、背侧（浅、深）、外侧（活动肌团）</td><td>掌侧深层受累多，外侧活动肌团受累少；掌侧间室与腕管相通</td></tr></table>
{two(box('急性 ACS', '成人多见于高能量损伤和长骨骨折；儿童多见于<b>肱骨髁上骨折、尺桡骨双骨折和“漂浮肘”</b>。也可来自过紧的敷料或石膏、长时间受压、挤压伤、高压注射伤、血管损伤、出血性疾病、静脉输液外渗、蛇咬伤、烧伤等。'),
     box('劳力性 ECS', '活动中逐渐痛，停下来缓解。前臂慢性劳力性间室综合征与<b>摩托车运动</b>相关，多为双侧。坚持带痛运动仍可能造成不可逆损害。'))}
<div class="stats"><div class="hot"><b>4 h</b><span>持续高压下肌肉可在 4 小时内失活</span></div><div><b>≤30</b><span>ΔP = 舒张压 − 间室压，常用界值（mmHg）</span></div><div><b>30–40</b><span>部分机构以间室压为界（mmHg）</span></div></div>
<p class="note">机制：组织肿胀 → 间室压升高 → 薄壁小静脉先塌陷 → 回流受阻 → 压力继续升高 → 动脉灌注受阻 → 缺血</p>''')

page(1, '早期信号：别等到“没有脉搏”', '经典的 6P 里，很多是晚期表现', f'''
<table class="tbl"><tr><th style="width:50%">成人：3P（早期）</th><th>儿童：3A</th></tr>
<tr><td>被动牵拉受累间室时痛</td><td>需要的镇痛药越来越多</td></tr>
<tr><td>疼痛与查体不相称</td><td>焦虑不安</td></tr>
<tr><td>按压间室张力高，且随时间加重</td><td>越来越烦躁哭闹</td></tr></table>
{two(box('6P 的问题', '痛、压、苍白、无脉、瘫痪、感觉异常。<b>无脉</b>通常是晚期表现，出现时软组织往往已不可逆；苍白、瘫痪、感觉异常也不特异。'),
     box('疼痛会“好转”', '疼痛一般在缺血 <b>2–6 小时</b>达到高峰，随后神经功能变差反而不那么痛。“烧尽”的间室综合征可能比早期更不痛。注意其他伤口的疼痛干扰。'))}
{side(row(F('21_1', '间室测压装置'), cls='v w420'),
      box('多次复查', '同一人或同一组多次查体，看趋势；意识不清、无法配合或查体不明确时测间室压。<b>临床高度怀疑时不要因为等测压而延误。</b>') +
      box('测压要点', '在骨折或损伤处 5 cm 以内测；前臂放在心脏水平、减少活动；不确定哪个间室时先测掌侧。'))}''')

page(1, '慢性劳力性间室综合征', '门诊查体可以完全正常', f'''
<div class="stats"><div class="hot"><b>≥10</b><span>运动前静息压（mmHg）</span></div><div><b>≥20</b><span>运动后 1 或 5 分钟（mmHg）</span></div><div><b>&gt;15 min</b><span>回到 10 mmHg 以下需要的时间</span></div></div>
{two(box('怎么诊断', '在诱发动作前后测间室压是金标准。前臂正常静息压 &lt;10 mmHg；满足上面任一条即可诊断。前臂要测<b>掌侧浅层和背侧</b>。门诊动态测压不易做准，有作者主张主要依靠病史和查体。'),
     box('要动起来查', '症状在持续活动中出现并加重，停下后还可能持续一段时间，所以需要在诱发活动中或活动后检查。慢性者可能感到耐力和表现逐渐下降。'))}
<table class="tbl"><tr><th style="width:30%">类型</th><th>特点</th></tr>
<tr><td>急性劳力性</td><td>剧烈运动后长时间疼痛，与查体不相称；症状超过 24 小时才处理的，肌肉失活和功能障碍明显</td></tr>
<tr><td>磁共振</td><td>握力器训练 10 分钟或出现症状后做，T2 上肌肉信号增高；无创，但不一定可及</td></tr></table>''')

# ================= 三、儿童肘 =================
page(2, '儿童肘：先记住骨化中心', 'CRITOE：出现有顺序，闭合也有顺序', f'''
<table class="tbl"><tr><th style="width:12%"></th><th style="width:30%">骨化中心</th><th style="width:26%">出现（岁）</th><th>闭合（岁）</th></tr>
<tr><td>C</td><td>肱骨小头</td><td>1–2</td><td>约 14</td></tr>
<tr><td>R</td><td>桡骨头</td><td>4–5</td><td>约 16</td></tr>
<tr><td>I</td><td>内上髁</td><td>5–7</td><td>约 15</td></tr>
<tr><td>T</td><td>滑车</td><td>8–9</td><td>约 14</td></tr>
<tr><td>O</td><td>鹰嘴</td><td>8–10</td><td>约 14</td></tr>
<tr><td>E</td><td>外上髁</td><td>女孩约 11，男孩约 12</td><td>约 16</td></tr></table>
{two(box('为什么要记', '儿童肘 X 线上很多是软骨，看不到的不一定是骨折块，看到的也不一定是正常骨化中心。按顺序判断<b>该不该出现</b>，并拍<b>健侧</b>对照。男孩闭合普遍比女孩晚。'),
     box('慢性痛的年龄差', '骨化中心还没出现的低龄儿童，反复过度使用多伤及骨化中心和骨骺，<b>内上髁</b>多见；青少年则多是肌肉反复牵拉内上髁，导致撕脱或尺侧副韧带损伤。'))}''')

page(2, '儿童肘查体：望、摸、动', '孩子说不清，望诊更重要', f'''
{row(F('22_2', '上肢力线（携带角）与健侧对比'), F('22_3', '肱骨骨折后遗肘内翻（“枪托样”畸形）'))}
{row(F('22_4', '主动、被动屈伸和旋转，与健侧对比'))}
{two(box('望诊和触诊', '看淤青、擦伤、组织缺损、肿胀；比对携带角，先天性桡骨头脱位等也会改变携带角。依次摸肱骨远端、内外上髁、鹰嘴、桡骨头、肱骨小头和肱桡关节间隙；<b>外侧软点</b>饱满提示关节内血肿。'),
     box('急性外伤问什么', '高能量损伤，还是伸肘位手撑地？要考虑复杂的骨折脱位和神经血管损伤；年龄和骨骼成熟度决定骨折类型。稳定性和神经检查与成人一样要两侧对比。'))}''')

page(2, '儿童肘 X 线：看两条线和脂肪垫', '对侧片是好帮手', f'''
{side(row(F('22_6', '肱骨前线偏离，提示髁上骨折'), cls='v w420'),
      box('肱骨前线', '沿肱骨远端前皮质画线，正常穿过肱骨小头<b>中 1/3</b>；偏离提示髁上骨折。') +
      box('桡骨—小头线', '沿桡骨近端长轴画线，正常穿过肱骨小头<b>中心</b>；偏离提示桡骨头脱位。') +
      box('脂肪垫', '前、后脂肪垫正常看不到；看到提示关节内积血。'))}
{row(F('22_7', '桡骨—小头线：a 偏离 b 正常'), F('22_5', '侧位片与健侧对比'))}
<p class="note">还要看关节对合、内外上髁有无移位；必要时超声、磁共振、CT，动态透视看稳定性</p>''')

page(2, '儿童肘骨折（一）', '髁上骨折、外髁骨折、桡骨颈骨折', f'''
{row(F('22_12', 'Milch Ⅰ 型：滑车嵴完整，稳定'), F('22_13', 'Milch Ⅱ 型：延伸到小头—滑车沟，累及滑车，不稳定'))}
<table class="tbl"><tr><th style="width:20%">骨折</th><th style="width:36%">机制与表现</th><th>分型与处理思路</th></tr>
<tr><td>肱骨髁上骨折</td><td>儿童多见的肘部骨折；过伸暴力，远端骨块向后成角或移位</td><td>Gartland Ⅰ 无移位：制动；Ⅱ 移位、后侧皮质完整；Ⅲ 完全移位。神经血管受累或闭合复位失败需切开复位</td></tr>
<tr><td>外髁骨折</td><td>第二多见；旋后位手撑地、内翻力，外侧痛</td><td>Milch 分型，看是否累及滑车</td></tr>
<tr><td>桡骨颈骨折</td><td>平均 9–10 岁；手撑地外翻力；外侧痛、旋转受限</td><td>无移位者初次 X 线常看不出，注意前脂肪垫；成角 &lt;30° 保守</td></tr></table>
<p class="note">桡骨颈骨折的关节内积血可在外侧软点摸到，侧位片上可见前脂肪垫；外髁骨折起于肱骨远端外侧干骺端，斜向关节面延伸</p>''')

page(2, '儿童肘骨折（二）', '投掷少年的内上髁，当心骨块卡进关节', f'''
{row(F('22_14', '撕脱骨块被屈肌—旋前肌牵拉，可移入关节内'), F('22_15', '&lt;14 岁：骨块常为整个骨突'))}
{two(box('内上髁撕脱', '投掷少年中多见的骨折：急性外翻 + 屈肌—旋前肌强力收缩。内侧急痛、不能继续运动，可有<b>尺神经麻木</b>；内上髁压痛、肿胀，疼痛限制伸肘，外翻应力不易做。青少年的薄弱点是<b>内上髁骺板</b>，骨骼成熟后才多见韧带断裂。'),
     box('影像与分型', '健侧对照、重力应力位片或动态透视。Woods–Tullos：Ⅰ 型 &lt;14 岁，骨块为整个骨突，常移位旋转；Ⅱ 型 &gt;15 岁，大骨块可含尺侧副韧带前束；Ⅲ 型 &gt;15 岁，骨块更小。合并尺神经功能障碍需探查。'))}
<table class="tbl"><tr><th style="width:26%">鹰嘴</th><th>要点</th></tr>
<tr><td>骨突损伤</td><td>投掷加速期三头肌反复强力收缩；后方痛、肿、活动减少，鹰嘴压痛、抗阻伸肘痛；X 线见骺板增宽或碎裂</td></tr>
<tr><td>鹰嘴骨折</td><td>儿童少见；常合并桡骨头脱位、桡骨颈骨折或内外髁骨折</td></tr></table>''')

page(2, '孟氏骨折、Panner 病与 OCD', '外侧痛的孩子：看年龄', f'''
{side(row(F('22_23', 'Bado 分型 Ⅰ–Ⅳ'), cls='v w420'),
      box('孟氏骨折', '尺骨骨折 + 上尺桡关节脱位。单纯桡骨头脱位在侧位片上表现为桡骨—小头线偏离；看到上尺桡脱位要找尺骨骨折。') +
      box('Bado 分型', 'Ⅰ 桡骨头前脱位；Ⅱ 后脱位；Ⅲ 外侧脱位；Ⅳ 前脱位 + 尺桡骨近端骨折。'))}
<table class="tbl"><tr><th style="width:20%"></th><th style="width:40%">Panner 病</th><th>剥脱性骨软骨炎 OCD</th></tr>
<tr><td>年龄</td><td><b>&lt;10 岁</b>多见</td><td><b>11–16 岁</b></td></tr>
<tr><td>病变</td><td>肱骨小头骨化中心变性、失活后再生</td><td>小头软骨下骨与表面软骨分离</td></tr>
<tr><td>多见于</td><td>低龄儿童外侧痛常见原因</td><td>反复外翻、外侧挤压的运动少年</td></tr>
<tr><td>病程</td><td>多为自限性，小头形态可恢复</td><td>难以判断是否会塌陷；若能愈合，多在骺板闭合前</td></tr></table>''')

page(None, '本期小结', '把试验放回到问题里', f'''
<table class="tbl"><tr><th style="width:30%">想查</th><th>首选</th></tr>
<tr><td>网球肘</td><td>外上髁前下方压痛；Cozen、Maudsley、Mill；握力伸屈对比</td></tr>
<tr><td>高尔夫球肘</td><td>反向 Mill、抗阻屈腕、抗阻旋前、脸颊试验；查尺神经和尺侧副韧带</td></tr>
<tr><td>急性间室综合征</td><td>被动牵拉痛、痛与查体不相称、张力逐渐升高；儿童看 3A</td></tr>
<tr><td>慢性劳力性</td><td>诱发活动前后测间室压</td></tr>
<tr><td>儿童肘外伤</td><td>望诊、软点；肱骨前线、桡骨—小头线、脂肪垫；健侧对照</td></tr></table>
{two(box('三个提醒', '外上髁痛出现在 &lt;25 岁或 &gt;65 岁时，先想别的病；间室综合征不要等到无脉；儿童肘 X 线要按 CRITOE 读。', 'warn'),
     box('来源与说明', '整理自 Lane、Gobbi 等主编《肌骨体格检查的艺术》（Springer/ISAKOS，2023）第 19、21、22 章，图片为原书插图。读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体检查请在专业人员指导下进行。'))}''')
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
