#!/usr/bin/env python3
"""肌骨查体⑬ 运动员腹股沟痛与儿童跛行 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 40–42 章。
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


SECS = ['运动员髋痛的系统检查','儿童跛行','长期腹股沟痛']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑬</em></span><span class="issue">运动员腹股沟痛与儿童跛行</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 40–42 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>13<small>期</small></div></div>
  <div class="cv-topic">髋　·　运动员腹股沟痛与儿童跛行</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('42_3')}"><img src="{b64('40_1')}"></div>
  <div class="cv-row3"><img src="{b64('42_8')}"><img src="{b64('41_2')}"><img src="{b64('42_5')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>痛在哪先分清</div><div><b>02</b>五个姿势查髋</div><div><b>03</b>不同年龄的跛行</div>
    <div><b>04</b>Kocher 标准</div><div><b>05</b>腹股沟触诊</div><div><b>06</b>四种挤压试验</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、运动员髋痛 =================
page(0, '“髋痛”到底痛在哪', '前方、外侧、后方，指向不同', f'''
<div class="stats"><div class="hot"><b>10%</b><span>运动医学门诊以腹股沟痛为主诉</span></div><div><b>5–9%</b><span>青少年运动员有髋或骨盆带问题</span></div><div><b>38%</b><span>单纯盂唇损伤者有后方痛</span></div></div>
<table class="tbl"><tr><th style="width:16%">部位</th><th>常见来源</th></tr>
<tr><td>前方</td><td>多为关节内：股骨髋臼撞击、盂唇撕裂、游离体、骨关节炎；关节外的内收肌、髂腰肌也可引起</td></tr>
<tr><td>外侧</td><td>可来自关节内，更常见于关节外：大转子滑囊炎、阔筋膜张肌或外旋肌腱病</td></tr>
<tr><td>后方</td><td>不特异：髋发育不良 17%、单纯盂唇损伤 38%、撞击 29% 有后方痛；还要想到骶髂关节、腘绳肌、腰骶椎</td></tr></table>
{two(box('疼痛性质的线索', '主动收缩或被动牵拉某块肌肉时痛 → 肌腱或肌肉损伤；咳嗽、打喷嚏加重 → 腹壁疝或椎间盘问题；弹响、卡住 → 关节内或关节外机械问题；<b>烧灼痛</b> → 神经源性。'),
     box('鉴别要宽', '关节内（撞击、发育不良、盂唇、Perthes 病、股骨头缺血性病变、应力骨折、滑膜炎、感染、肿瘤）、关节外（拉伤、肌腱病、滑囊炎、撕脱、弹响髋、腰骶神经根、骶髂关节、盆底、周围神经卡压），以及阑尾炎、肠病、泌尿系统和妇科问题。'))}''')

page(0, '站立位：C 征、长度和步态', '按固定顺序：站、坐、俯卧、仰卧、侧卧', f'''
{two(box('C 征', '让受检者用一根手指指出痛点。若他把手弯成 <b>C 形</b>扣在大转子上方，拇指在后、四指伸向腹股沟，描述的多是<b>髋关节深部痛</b>，别误当成外侧软组织问题。'),
     box('下肢长度', '看髂嵴和肩的高度；脚下垫木板，把两侧肩和髂棘垫平，就能估计长度差。同时看有无脊柱侧凸，以及负重时的异常。'))}
<table class="tbl"><tr><th style="width:24%">观察项目</th><th>要点</th></tr>
<tr><td>步态</td><td>从前、后各看 6–8 步；看足偏角（骨性或旋转对线）、髌骨朝向</td></tr>
<tr><td>疼痛步态</td><td>患侧<b>支撑期缩短</b>，减少负重时间</td></tr>
<tr><td>短腿步态</td><td>肩向短腿一侧下沉</td></tr>
<tr><td>外展肌不足步态</td><td>两种：骨盆向远离身体方向“掉出去”；或上身移到内收的患髋上方</td></tr>
<tr><td>Trendelenburg 试验</td><td>两侧都做，<b>先查健侧</b>建立基线</td></tr>
<tr><td>大步试验</td><td>迈大步引起疼痛，提示坐股撞击</td></tr></table>''')

page(0, '坐位与俯卧位', '坐着查旋转，骨盆更稳', f'''
{side(row(F('40_1', '髂腰肌挛缩试验：屈患侧髋，注意对侧髋内旋'), cls='v w420'),
      box('坐位', '查神经血管和软组织，抗阻伸膝和髌腱反射。坐位时坐骨平放在床面，屈髋 90° 时骨盆稳定，适合查<b>被动内外旋</b>：内旋增多、外旋减少提示股骨前倾过大；<b>内旋减少</b>提示关节内问题。') +
      box('俯卧位', '触诊臀大肌起点、骶髂关节上方、骶髂关节和腰椎小关节。<b>Craig 试验</b>：屈膝 90°，旋转小腿直到大转子向外突出到极点，测胫骨轴与垂线夹角，正常 10–20°。<b>Ely 试验</b>：屈髋受限提示股直肌挛缩。'))}
<table class="tbl"><tr><th style="width:18%">动作</th><th style="width:16%">正常</th><th>注意</th></tr>
<tr><td>屈</td><td>110–120°</td><td>屈膝位量，避免腘绳肌紧张限制</td></tr>
<tr><td>伸</td><td>0–15°</td><td>腰椎前凸增加会掩盖伸髋不足</td></tr>
<tr><td>外展 / 内收</td><td>30–50° / 30°</td><td>手放在髂前上棘，骨盆一动即到极限</td></tr>
<tr><td>外旋 / 内旋</td><td>40–60° / 30–40°</td><td>受股骨颈前倾或后倾影响</td></tr></table>''')

page(0, '仰卧位：试验多集中在这一步', '从长度、活动度到诱发试验', f'''
<table class="tbl"><tr><th style="width:24%">检查</th><th>做法与意义</th></tr>
<tr><td>长度和活动度</td><td>量髂前上棘到内踝距离；屈膝查屈髋，同时看骨盆是否开始旋转代偿；Thomas 试验查屈髋挛缩</td></tr>
<tr><td>腹部</td><td>触诊排除腹股沟疝；让受检者仰卧起身同时触诊，排除腹壁筋膜疝</td></tr>
<tr><td>弹响</td><td>反复复现，分内外；髂腰肌引起的内侧弹响，同时收紧腹肌常会消失；侧卧<b>蹬车试验</b>帮助区分</td></tr>
<tr><td>FABER</td><td>帮助区分髋和腰的问题</td></tr>
<tr><td>DIRI</td><td>动态内旋撞击试验，复现同样的痛为阳性</td></tr>
<tr><td>股神经 Tinel</td><td>屈髋挛缩 &gt;25° 时可阳性（腰大肌腱靠近股神经）</td></tr>
<tr><td>叩跟 / 支点试验</td><td>突然叩击足跟痛，或把手臂垫在大腿下当支点、借体重加压时痛，警惕<b>应力骨折</b></td></tr>
<tr><td>滚木试验</td><td>伸直位被动内外旋股骨，两侧差异提示松弛、积液或关节内紊乱</td></tr>
<tr><td>Stinchfield 试验</td><td>抗阻直腿抬高，复现疼痛或无力提示关节内问题</td></tr>
<tr><td>后方撞击试验</td><td>受检者在床边抱双膝消除腰椎前凸，患腿垂下床沿充分伸髋，再外展外旋；评估股骨颈与髋臼后壁</td></tr></table>''')

page(0, '侧卧位：触诊和 Ober 三个位置', '先查健侧', f'''
{side(row(F('40_2', '主动梨状肌试验'), cls='v w420'),
      box('触诊顺序', '骶髂关节上下、外展肌、臀大肌走行；<b>坐骨结节</b>（排除腘绳肌近端撕脱）；沿坐骨神经的 Valleix 点；梨状肌、臀中肌、阔筋膜张肌。两侧都查。') +
      box('主动梨状肌试验', '受检者足跟压向床面，抗阻外展外旋，检查者触诊梨状肌。'))}
<table class="tbl"><tr><th style="width:30%">Ober 试验位置</th><th>查的是</th></tr>
<tr><td>伸髋位</td><td>阔筋膜张肌挛缩</td></tr>
<tr><td>中立位（屈膝放松髂胫束）</td><td>臀中肌紧张</td></tr>
<tr><td>屈髋位（伸膝）</td><td>臀大肌挛缩：此位置不能内收即为阳性</td></tr></table>
{two(box('侧卧 FADIR', '仰卧位消除了腰椎前凸，侧卧位保留正常的动态骨盆倾斜；骨盆倾斜会影响结果，两个姿势都有价值。'),
     box('外侧缘撞击试验', '髋外旋、被动外展，检查者托住小腿，另一手感受髋关节，在持续外展外旋下由屈到伸大弧度活动；复现疼痛为阳性。'))}''')

# ================= 二、儿童跛行 =================
page(1, '儿童跛行：先按年龄想', '膝痛的孩子，一定要查髋', f'''
<div class="stats"><div class="hot"><b>35%</b><span>痛在髋</span></div><div><b>20%</b><span>痛在膝</span></div><div><b>18%</b><span>整条腿痛</span></div></div>
<table class="tbl"><tr><th style="width:18%">年龄</th><th style="width:44%">更可能</th><th>其他可能</th></tr>
<tr><td>&lt;3 岁</td><td>化脓性关节炎、骨髓炎</td><td>髋发育不良、暂时性滑膜炎</td></tr>
<tr><td>3–10 岁</td><td>暂时性滑膜炎、Perthes 病</td><td>化脓性关节炎、骨髓炎</td></tr>
<tr><td>10–18 岁</td><td>股骨头骨骺滑脱</td><td>骨髓炎、化脓性关节炎、Perthes 病</td></tr></table>
{two(box('问和看', '起病时间、病程、既往史和<b>发热</b>。全身查：关节肿胀、肌肉、脊柱侧凸、髋膝固定屈曲、皮疹和淤青；包括上肢和脊柱。查下肢所有关节活动度，髋痛常牵涉到膝。'),
     box('两种步态', '<b>疼痛步态</b>：单侧肢体痛，见于感染性关节炎、骨折。<b>Trendelenburg 步态</b>：不痛，因外展肌无力或不稳，骨盆向健侧倾，典型见于髋发育不良。骨骺滑脱和 Perthes 病可混合出现。'))}
{box('辅助检查', '怀疑感染查血常规、CRP、血沉；CRP &lt;1.0 mg/dL 时，87% 的可能<b>不是</b>化脓性关节炎。髋痛都应拍骨盆正位和蛙式位，膝痛也要考虑。超声发现髋积液敏感度和特异度都很高，还可引导穿刺。')}''')

page(1, '化脓性关节炎还是暂时性滑膜炎', '髋轻度屈曲外旋，提示有积液', f'''
<table class="tbl"><tr><th style="width:40%">Kocher 标准（每项 1 分）</th><th>界值</th></tr>
<tr><td>体温</td><td>&gt;38.5 ℃</td></tr><tr><td>白细胞</td><td>&gt;12×10⁹/L</td></tr><tr><td>血沉</td><td>&gt;40 mm/h</td></tr><tr><td>负重</td><td>不能负重</td></tr></table>
<div class="stats"><div class="hot"><b>99%</b><span>4 分时为化脓性关节炎的概率</span></div><div><b>93%</b><span>3 分</span></div><div><b>43%</b><span>2 分（1 分时为 3%）</span></div></div>
{two(box('3 岁以下', '无外伤的痛性跛行，要先排除<b>骨髓炎和化脓性关节炎</b>。髋静息时轻度屈曲外旋（关节囊张力较低）提示痛性积液。化脓性关节炎多为单关节、金黄色葡萄球菌，发热、关节肿痛、活动严重受限，确诊靠关节穿刺。不痛的 Trendelenburg 步态应拍骨盆片排除陈旧性髋发育不良。'),
     box('暂时性滑膜炎', '3–10 岁常见，多在上呼吸道病毒感染之后，自限。疼痛步态，患髋活动受限，尤其<b>外展和内旋</b>。X 线正常，超声常见积液。休息和抗炎药，一般 7–10 天缓解。'))}''')

page(1, 'Perthes 病和股骨头骨骺滑脱', '一个多见于小男孩，一个多见于偏胖的大孩子', f'''
{row(F('41_1', 'Perthes 病：左股骨头骨骺碎裂、变扁'), F('41_2', '蛙式位：左股骨头骨骺滑脱（箭头）'))}
{two(box('Perthes 病', '多见于 6–8 岁男孩，股骨头骨骺缺血，2–4 年内再血管化、新骨形成，自限。亚急性跛行（Trendelenburg 步态），大腿近端肌肉萎缩，痛常在<b>腹股沟、大腿或膝</b>。血检正常；早期可像暂时性滑膜炎，X 线可正常，症状持续时考虑 MRI。'),
     box('股骨头骨骺滑脱', '10 岁以上要想到。多见于<b>超重男孩</b>或有内分泌异常者。急性跛行，下肢外旋，外展和内旋逐渐丢失。按能否负重分为稳定型和不稳定型。拍髋和骨盆正位 + 蛙式位。'))}
<div class="stats"><div class="hot"><b>25%</b><span>骨骺滑脱为双侧</span></div><div><b>1.5 年</b><span>单侧者对侧多在此期间出现症状</span></div><div><b>膝痛</b><span>无外伤者高度怀疑髋</span></div></div>
<p class="note">怀疑化脓性关节炎、骨髓炎或骨骺滑脱，应尽快转骨科</p>''')

# ================= 三、长期腹股沟痛 =================
page(2, '运动员的长期腹股沟痛', '多种问题叠在一起', f'''
{two(box('定义与分类', '腹股沟—耻骨—内收肌区域的任何症状，影响运动或日常生活并需要处理。分三类：<b>外伤性</b>；<b>功能性过载</b>（隐匿、渐进，无明确外伤）；<b>长期型</b>（超过 12 周，保守处理无效）。'),
     box('冰山一角', '足球中每年发生率 10–18%。只按“缺赛”统计，只能记录约 1/3 的病例：很多球员带痛训练比赛。'))}
{box('“腹股沟结构破坏”包括', '腹股沟疝、腹股沟后壁薄弱、联合腱损伤、腹股沟韧带损伤、腹直肌远端止点损伤、腹外斜肌 / 腹内斜肌 / 锥状肌损伤、腹直肌—长收肌共同腱膜损伤等。')}
{two(box('凸轮撞击的连锁反应', '凸轮形态（Dunn 位 α 角 ≥55°）使髋内旋受限，由<b>耻骨联合过度活动</b>代偿，进而牵拉腹股沟后壁。耻骨联合不稳还常伴“耻骨骨病”和长收肌肌腱病。'),
     box('300 例长期腹股沟痛', '84% 有凸轮或混合型撞击；68% 有腹股沟结构病变；46% 有长收肌肌腱病（其中 87% 为双侧）；82% 同时有凸轮撞击和腹股沟病变；31% 三者并存。'))}''')

page(2, '腹股沟触诊：外环价值高', '看似然比，不只看敏感度', f'''
<table class="tbl"><tr><th style="width:34%">触诊部位</th><th style="width:16%">敏感度</th><th style="width:16%">特异度</th><th style="width:12%">LR</th><th>价值</th></tr>
<tr><td>腹股沟管外环</td><td>0.97</td><td>0.95</td><td><b>19.4</b></td><td>结论性</td></tr>
<tr><td>耻骨结节</td><td>0.92</td><td>0.89</td><td>8.4</td><td>中等</td></tr>
<tr><td>耻骨梳线</td><td>0.91</td><td>0.88</td><td>7.6</td><td>中等</td></tr>
<tr><td>腹直肌耻骨止点</td><td>0.93</td><td>0.30</td><td>1.3</td><td>很少有用</td></tr></table>
<table class="tbl"><tr><th style="width:26%">阳性似然比</th><th>验后概率变化</th></tr>
<tr><td>&gt;10</td><td>大，结论性</td></tr><tr><td>5–10</td><td>中等，较有用</td></tr><tr><td>2–5</td><td>小，有时有用</td></tr><tr><td>&lt;2</td><td>很小，很少有用</td></tr></table>
{box('耻骨骨病', '以退变为主，不是炎症，所以不宜叫“耻骨炎”。影像 5 项：骨髓水肿、联合硬化、联合不规则、软骨下囊变、中央盘突出；<b>5 项中有 3 项</b>并有查体支持即可诊断。')}''')

page(2, '内收肌：四种挤压试验', '单个试验价值有限，要连起来看', f'''
{row(F('42_1', '挤压试验 1：阻力在膝'), F('42_2', '挤压试验 2：阻力在踝'))}
{row(F('42_3', '挤压试验 3：阻力在踝，双腿分开'), F('42_4', '挤压试验 4：阻力在踝，双腿屈曲'), F('42_5', '长收肌起点触诊'))}
<table class="tbl"><tr><th style="width:28%">试验</th><th style="width:30%">敏感度 / 特异度</th><th>LR</th></tr>
<tr><td>挤压 1 / 2</td><td>0.85–0.86 / 0.45–0.46</td><td>1.5 / 1.6，很少有用</td></tr>
<tr><td>挤压 3</td><td>0.86 / 0.45</td><td>5.7，有时有用</td></tr>
<tr><td>挤压 4</td><td>0.65 / 0.46</td><td>1.2，更针对股薄肌</td></tr>
<tr><td><b>长收肌起点触诊</b></td><td>0.93 / 0.89</td><td><b>8.5</b>，中等</td></tr></table>
<p class="note">内收肌腱病时，挤压 1→2→3 疼痛逐级加重：阻力臂变长，试验 3 还加上被动牵拉</p>''')

page(2, '髋的三个试验：FABER 价值高', '与腹股沟、内收肌检查一起看', f'''
{row(F('42_6', 'FABER（Patrick）试验'), F('42_7', 'FADIR 试验'), F('42_8', 'DIRI 动态内旋撞击试验'))}
<table class="tbl"><tr><th style="width:24%">试验</th><th style="width:30%">敏感度 / 特异度</th><th>LR 与价值</th></tr>
<tr><td>FABER</td><td>0.90 / 0.93</td><td><b>12.9</b>，结论性</td></tr>
<tr><td>FADIR</td><td>0.93 / 0.42</td><td>1.6，单独很少有用</td></tr>
<tr><td>DIRI</td><td>0.58 / 0.90</td><td>5.8，中等</td></tr></table>
{two(box('怎么做', '<b>FADIR</b>：髋膝被动屈 90°，内收并内旋。<b>DIRI</b>：仰卧屈髋屈膝 90°，被动带髋经过一段内收 + 内旋的弧。FABER 用于评估盂唇损伤或撞击。'),
     box('思路', '长期腹股沟痛常是撞击、腹股沟结构和内收肌问题互为因果。既可能来自腹壁，也可能来自肌骨，需要多学科一起判断。'))}''')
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
