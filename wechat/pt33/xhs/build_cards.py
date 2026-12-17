#!/usr/bin/env python3
"""肌骨查体⑤ 肘关节活动度与肌腱 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 12–16 章。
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


SECS = ['解剖与力学','活动度','肱三头肌腱','肱二头肌远端腱']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑤</em></span><span class="issue">肘关节活动度与肌腱</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 12–16 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>5<small>期</small></div></div>
  <div class="cv-topic">肘　·　活动度与肱二、三头肌腱</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('16_1zh')}"><img src="{b64('16_4')}"></div>
  <div class="cv-row3"><img src="{b64('13_3')}"><img src="{b64('16_2zh')}"><img src="{b64('15_4')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>骨与韧带</div><div><b>02</b>稳定与受力</div><div><b>03</b>携带角与活动度</div>
    <div><b>04</b>肱三头肌腱</div><div><b>05</b>肱二头肌远端腱</div><div><b>06</b>钩拉等试验</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、解剖与力学 =================
page(0, '肘：三个关节，一个关节囊', '肱桡关节、肱尺关节、上尺桡关节', f'''
<div class="stats"><div class="hot"><b>20 mL</b><span>屈肘 80° 时关节囊容量大</span></div><div><b>70–80°</b><span>有积液时肘常停在这个角度</span></div><div><b>6</b><span>个骨化中心</span></div></div>
{two(box('骨性角度', '肱骨髁相对肱骨干<b>前屈 30°</b>、外翻 6–8°、相对上髁轴内旋 5°；桡骨颈与桡骨长轴成 15°；滑车切迹与尺骨干成 30°。'),
     box('骨化顺序 CRITOE', '肱骨小头 → 桡骨头 → 内上髁 → 滑车 → 鹰嘴 → 外上髁。看儿童肘部 X 线时，按这个顺序判断哪个骨化中心该出现了。'))}
<table class="tbl"><tr><th style="width:24%">韧带复合体</th><th style="width:36%">组成</th><th>要点</th></tr>
<tr><td>内侧副韧带</td><td>前束、后束、横束</td><td><b>前束</b>是抗外翻的主力：前部纤维管 90° 以内，后部纤维管 60° 到屈曲末</td></tr>
<tr><td>外侧副韧带</td><td>外侧尺副韧带、副外侧尺韧带、桡侧副韧带、环状韧带</td><td>环状韧带环绕桡骨头，稳定上尺桡关节</td></tr>
<tr><td>前关节囊</td><td>—</td><td>伸直位时抗内外翻</td></tr></table>
<p class="note">冠突骨折要警惕外翻不稳；后束是前束断裂后抗外翻的第二道防线</p>''')

page(0, '肘的稳定：骨、韧带、肌肉分工', '伸直位和屈曲位，分工不一样', f'''
{row(F('13_2', '内翻应力：主要靠骨性结构'), F('13_3', '外翻应力：内侧副韧带为主，桡骨头为辅'))}
<table class="tbl"><tr><th style="width:22%"></th><th style="width:39%">伸直位</th><th>屈曲 90°</th></tr>
<tr><td>抗内翻</td><td>关节、外侧副韧带、关节囊<b>各占约 1/3</b></td><td>关节面占 <b>75%</b></td></tr>
<tr><td>抗外翻</td><td>内侧副韧带、关节、关节囊各占约 1/3</td><td>内侧副韧带占 <b>54%</b></td></tr>
<tr><td>抗牵拉</td><td>前关节囊占软组织的 70%</td><td>内侧副韧带为主</td></tr></table>
{two(box('骨性结构', '去掉桡骨头、冠突，肘会越来越不稳。冠突缺损超过 50% 时，即使侧副韧带完好也会内外翻松弛；鹰嘴切除不超过 80% 一般不影响稳定。'),
     box('韧带与肌肉', '内侧副韧带前束 0–85° 绷紧，后束 55–140° 绷紧。尺侧腕屈肌与前束同一走向，是动态的<b>抗外翻</b>帮手；有症状的外翻不稳投手，屈肌—旋前肌活动减弱。'))}''')

page(0, '肘也是承重关节', '肱桡关节承担的比肱尺关节还多', f'''
{side(row(F('13_4', '伸直时力量更偏前方'), cls='v w420'),
      box('受力分配', '肱尺关节约 <b>43%</b>，肱桡关节约 <b>57%</b>。肱桡关节在屈肘 0–30°、前臂<b>旋前</b>时受力大；伸直时桡骨头不压肱骨小头，旋后接触减少、旋前增加。') +
      box('肱尺关节', '伸直时受力集中在<b>冠突</b>，屈曲时转到<b>鹰嘴</b>；尺骨与滑车的接触始终在滑车切迹内侧面。'))}
{side(row(F('13_1', '肱骨外髁上的旋转轴轨迹：1 为 30°，2 为 60°，3 为 90°，4 为 135°'), cls='v w420'),
      box('不是简单的铰链', '屈伸轴相对上髁连线内旋 3–5°、相对肱骨长轴外翻 4–8°，旋转中心在运动中不断移动；旋前时桡骨上移，旋后时下移。') +
      box('等长收缩时', '接近伸直位<b>等长屈肘</b>时，关节压力大。'))}''')

# ================= 二、活动度 =================
page(1, '先看：携带角和休息位', '与健侧对比', f'''
{row(F('14_1', '男性与女性的携带角'))}
<div class="stats"><div class="hot"><b>11°</b><span>男性伸肘时的平均外翻携带角</span></div><div><b>13°</b><span>女性平均携带角</span></div><div><b>70–80°</b><span>积液时肘常停的角度</span></div></div>
{two(box('携带角变化', '儿童<b>肱骨髁上骨折</b>后遗可变成肘内翻；投掷运动员携带角增大，可能是对反复外翻应力的适应。第 13 章给出的范围是男性 10–15°、女性 15–20°。'),
     box('休息位', '有积液时，肘常停在屈曲 70–80°，这是关节囊<b>容量大</b>的位置，受检者觉得舒服。'))}''')

page(1, '屈伸与旋转：怎么量才不被代偿', '测旋转时上臂贴身、屈肘 90°', f'''
{row(F('14_2', 'a、b 伸 c 屈'), F('14_3', 'a、b 屈肘 90° 测 c 旋后 d 旋前'), F('14_4', '伸肘测旋转，肩会代偿，结果偏大'))}
<table class="tbl"><tr><th style="width:24%">方向</th><th style="width:34%">正常</th><th>日常活动所需</th></tr>
<tr><td>屈伸</td><td>0–140°（±10°）</td><td>30–130°</td></tr>
<tr><td>旋前</td><td>约 75°</td><td>约 50°</td></tr>
<tr><td>旋后</td><td>约 85°</td><td>约 50°</td></tr></table>
{two(box('伸直先丢、后回', '多数肘部问题<b>先丢伸直</b>，恢复时伸直也是回来得晚的。屈曲挛缩小于 45° 时，对日常影响不大，但有人在意外观。'),
     box('还要记录', '主动和被动都测；挛缩时感受<b>终末感</b>是硬是软，有无疼痛、摩擦音；从肩到腕整条链都要看。开车时右肘旋前更多，旋前受限可能先影响驾驶。'))}''')

page(1, '活动受限，原因在哪', '关节外和关节内', f'''
<table class="tbl"><tr><th style="width:24%">来源</th><th>常见原因</th></tr>
<tr><td>关节外</td><td>急慢性外伤、<b>烧伤瘢痕挛缩</b>、异位骨化、昏迷、开刀后瘢痕、痉挛</td></tr>
<tr><td>关节内</td><td>粘连、<b>游离体</b>、肱骨小头剥脱性骨软骨炎、桡骨头软骨软化、滑膜炎、鹰嘴或冠突骨赘</td></tr></table>
{two(box('影响活动度的因素', 'Chapleau 等：体重指数、年龄、关节松弛、上臂和前臂围度都与活动度有关，其中<b>体重指数和前臂围度</b>影响大；女性屈曲更多；与利手无明显关系。'),
     box('处理思路', '除异位骨化和关节内因素外，僵硬肘都应先尝试保守；保守无效再考虑开刀，开刀后僵硬一般在伤后 1 年到 19 个月内处理。'))}
<div class="stats"><div class="hot"><b>&lt;45°</b><span>屈曲挛缩影响不大</span></div><div><b>100°</b><span>日常屈伸弧（30–130°）</span></div><div><b>50°</b><span>日常旋前、旋后各需</span></div></div>
<p class="note">记录挛缩时，同时写明是主动还是被动、终末感软硬、有无痛和摩擦音，便于前后对比</p>''')

# ================= 三、肱三头肌腱 =================
page(2, '肱三头肌腱：少见，但常被漏', '约占全身肌腱损伤的 0.8%，男女约 3:1', f'''
{side(row(F('15_1', '肱三头肌解剖：远端腱分浅、深两部分'), cls='v w300'),
      box('三个头', '<b>长头</b>起于盂下结节；<b>外侧头</b>起于桡神经沟上缘；<b>内侧头</b>起于桡神经沟以下，覆盖肱骨下段后面。外侧头与长头形成浅层腱，内侧头以肌、腱纤维直接止于鹰嘴。') +
      box('止点', '鹰嘴止点平均宽约 20 mm、长约 13 mm；内侧头止点距鹰嘴尖约 15–16 mm。') +
      box('四类原因', '<b>外伤</b>：手撑地时屈肘而三头肌正在收缩，或后方直接撞击。<br><b>自发断裂</b>：类风湿、慢性肾衰、代谢性骨病、反复局部注射皮质类固醇或用合成类固醇。<br><b>过度使用</b>：腱周炎 → 腱病 → 部分断裂 → 完全断裂。<br><b>全肘置换后</b>：重新附着失败，约 2%。'))}
''')

page(2, '三联损伤：别只看到桡骨头', '外伤后桡骨头骨折 + 内侧肘痛，要查三头肌', f'''
<div class="three">
{box('三头肌撕脱', '常是<b>内侧头</b>部分撕脱，可带小骨片（“片状征”）。')}
{box('桡骨头骨折', '或肱骨小头骨折，来自外侧的轴向冲击。')}
{box('内侧副韧带断裂', '手撑地时的外翻力量。')}
</div>
<p class="note">Yoon 把三者合称为三联损伤：外翻力量撕裂内侧副韧带，内侧头离心收缩加大，撕下鹰嘴上的小骨片</p>
{row(F('15_3', 'a 内侧头止点宽约 16 mm、厚约 4 mm b 浅层腱止点宽约 19 mm、厚约 8 mm'))}
{box('提醒', '桡骨头骨折同时肘内侧肿胀、压痛、淤青时，<b>内侧副韧带和三头肌腱的完整性都要查</b>，内侧头部分断裂常被漏诊。', 'warn')}''')

page(2, '三头肌腱怎么查', '能不能对抗重力伸肘，是关键', f'''
{row(F('15_4', '完全断裂：举过头也无法抗重力伸肘'), F('15_5', '肘后轮廓改变'))}
{row(F('15_6', '抗阻伸肘时可摸到缺损'), F('15_7', '俯卧、上臂靠床、前臂下垂，测抗重力和抗阻伸肘'))}
<table class="tbl"><tr><th style="width:24%">类型</th><th>表现</th></tr>
<tr><td>部分断裂</td><td>能抗重力伸肘，<b>不能抗阻</b>（外侧扩张部或肘肌代偿）</td></tr>
<tr><td>完全断裂</td><td>连抗重力伸肘都做不到</td></tr></table>
{box('别急着下结论', '急性期肿胀、淤青、疼痛会掩盖缺损，必要时<b>几天后复查</b>。问诊要问：年龄、利手、过度使用、局部注射史、肘部开刀史。', 'warn')}''')

page(2, 'Viegas 试验与三头肌跌落试验', '类比跟腱的 Thompson 试验', f'''
{row(F('15_8', 'Viegas 试验'), F('15_9', '三头肌跌落试验'))}
{two(box('Viegas 试验', '俯卧，前臂放松垂在床边，检查者<b>挤压三头肌肌腹</b>。部分断裂时肘轻微伸直；完全断裂时<b>不动</b>。'),
     box('跌落试验（Celli）', '站立，肩外展 90°、内旋；检查者在身后把前臂被动伸直后松手。完全断裂时肘<b>掉到屈曲 90°</b>；部分断裂时只轻微下落。'))}
<div class="stats"><div class="hot"><b>挤压</b><span>不动 = 完全断裂</span></div><div><b>松手</b><span>掉到 90° = 完全断裂</span></div><div><b>对比</b><span>两侧都要做</span></div></div>''')

page(2, '影像与鉴别', 'X 线上的小骨片，很容易被忽略', f'''
{row(F('15_10', '侧位片：鹰嘴上方小撕脱骨片（片状征）'), F('15_11', '磁共振：断裂位置、回缩和肌肉萎缩'))}
{two(box('影像', '侧位片的<b>片状征</b>是远端三头肌撕脱的特征性表现。正侧位和 CT 看桡骨头、肱骨小头合并骨折；超声早期可用但细节有限；<b>磁共振</b>分辨部分、完全断裂和回缩程度。'),
     box('要鉴别', '桡神经卡压或损伤（三个头的神经支配位置不同）；单纯 <b>C7</b> 神经根病变；肱三头肌腱病，即“后方网球肘”。'))}
{box('全肘置换后', '三头肌功能不全：肘后轮廓改变、能看到或摸到假体突起、鹰嘴滑囊炎、三头肌萎缩、伸肌装置近端回缩或向外半脱位')}''')

# ================= 四、肱二头肌远端腱 =================
page(3, '肱二头肌远端腱：位置深，容易拖', '从部分撕裂到完全断裂，症状模糊常延误', f'''
{side(row(F('16_1zh', '完全断裂：肌腱回缩到上臂中段，“大力水手征”', '16.1'), cls='v w300'),
      box('解剖', '远端腱在<b>肘横纹上约 3 厘米</b>可摸到，越过肘窝走行约 9 厘米（7–12 厘米），止于桡骨粗隆；粗隆在肘横纹下 3–4 厘米，旋后时朝前，旋前时转向后。') +
      box('肱二头肌腱膜', '从腱的内侧发出，斜向尺侧融入前臂屈肌筋膜。腱膜完好时，断裂的腱<b>回缩少</b>。') +
      box('近端还是远端', '远端断裂时肌腹<b>上移</b>；长头近端断裂时肌腹<b>下移</b>。'))}
{two(box('怎么摸', '从近到远摸肌腹和腱，等长收缩看腱是否绷紧。粗隆可从掌侧摸，肌肉发达者改从背侧：前臂<b>充分旋前</b>，在肱桡关节下约 4 厘米处。'),
     box('力量', '部分或完全断裂主要表现为<b>旋后无力</b>，在旋后末段更明显；屈肘无力常较轻，可用测力计量化。'))}''')

page(3, '二头肌皱褶间距与腱膜屈曲试验', '外形改变不明显时，用尺子量', f'''
{row(F('16_2zh', 'BCI：肘横纹到肌腹下缘的距离', '16.2'), F('16_3', '腱膜在远端腱尺侧斜行，可以摸到'))}
{two(box('二头肌皱褶间距 BCI', '量肘横纹到二头肌肌腹下缘的距离，两侧都量，算比值 BCR（患侧/健侧）。<b>BCI &gt;6 厘米或 BCR &gt;1.2</b> 提示完全断裂，敏感度 96%，诊断准确度 93%。'),
     box('腱膜屈曲试验', '屈腕、前臂旋后，绷紧腱膜远端；屈肘 75° 并等长收缩，绷紧腱膜近端；在远端腱的尺侧摸腱膜，记为“有”或“无”。敏感度 1.00，特异度 0.90。'))}
<div class="stats"><div class="hot"><b>59%</b><span>完全断裂中腱膜仍完好，回缩较少</span></div><div><b>6 cm</b><span>BCI 界值</span></div><div><b>1.2</b><span>BCR 界值</span></div></div>''')

page(3, '钩拉试验', 'O’Driscoll 描述，用一根手指把腱“钩”住', f'''
{side(row(F('16_4', '从外侧伸指到远端腱下方去“钩”'), cls='v w420'),
      box('做法', '屈肘 90°、前臂旋后，检查者从远端腱<b>外侧</b>把手指伸到腱下面。腱完整时能钩住一根绷紧的“索”；断裂回缩时钩不到。') +
      box('疼痛的钩拉试验', '能钩住、但<b>钩时痛</b>，提示部分撕裂。'))}
<table class="tbl"><tr><th style="width:22%">分级</th><th>手感（Phadnis 与 Bain）</th></tr>
<tr><td>正常</td><td>绷紧、不让步、两侧对称</td></tr>
<tr><td>A1</td><td>绷紧，但会让步、不对称</td></tr>
<tr><td>A2</td><td>松弛、不对称</td></tr>
<tr><td>A3</td><td>钩不到索状结构</td></tr></table>
<p class="note">原作者报道敏感度、特异度均为 1.00；另一研究：所有撕裂 78%，完全断裂 83%，腱膜完好时 45%，部分撕裂仅 30%</p>''')

page(3, '旋转试验、挤压试验与 TILT 征', '疼得摸不了时，先看肌腹会不会动', f'''
{row(F('16_5zh', '旋后时肌腹上移，旋前时下移', '16.5'), F('16_6', '挤压肌腹，前臂应随之旋后'), F('16_7', 'TILT 征'))}
<table class="tbl"><tr><th style="width:22%">试验</th><th style="width:52%">做法</th><th>提示</th></tr>
<tr><td>旋后—旋前</td><td>肩外展 90°、屈肘 60–70°，主动旋前旋后，看或摸肌腹是否上下移动</td><td>不动：完全断裂</td></tr>
<tr><td>挤压</td><td>前臂放腿上、屈肘 60–80°、稍旋前，双手挤压肌腹和肌腱交界</td><td>前臂不旋后：完全断裂</td></tr>
<tr><td>TILT 征</td><td>屈肘 90°，先旋后、再充分旋前，从背侧按粗隆</td><td>只在旋前时粗隆外侧痛：部分撕裂</td></tr></table>
<p class="note">旋转试验不需要按压，急性期疼得做不了钩拉和挤压试验时尤其有用；TILT 征对部分撕裂敏感度 1.00</p>''')

page(3, '超声：门诊就能看', '便宜、可以动态看、能和健侧比', f'''
{side(row(F('16_8', '掌侧（上）与背侧（下）超声，T 为桡骨粗隆'), cls='v w420'),
      box('能看什么', '急慢性完全断裂中<b>腱的连续性中断</b>和回缩距离；部分撕裂、滑囊炎；开刀后腱的完整性。') +
      box('超声引导', '可做超声引导下注射，既帮助判断，也可作为处理手段。'))}
<table class="tbl"><tr><th style="width:30%">想知道</th><th>首选</th></tr>
<tr><td>完全断裂</td><td>BCI / BCR、钩拉试验、旋转试验、挤压试验</td></tr>
<tr><td>腱膜是否完好</td><td>腱膜屈曲试验</td></tr>
<tr><td>部分撕裂</td><td>疼痛的钩拉试验、TILT 征、超声</td></tr></table>
{box('来源与说明', '整理自 Lane、Gobbi 等主编《肌骨体格检查的艺术》（Springer/ISAKOS，2023）第 12–16 章。图片为原书插图，部分英文标注已改为中文。读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体检查请在专业人员指导下进行。')}''')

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
