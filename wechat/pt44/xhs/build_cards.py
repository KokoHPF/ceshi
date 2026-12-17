#!/usr/bin/env python3
"""肌骨查体⑯ 膝的力线、滑囊与前膝痛 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 51–55 章。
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


SECS = ['肌肉损伤','膝周神经','下肢力线','膝周滑囊','髌股疼痛']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑯</em></span><span class="issue">膝的力线、滑囊与前膝痛</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 51–55 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>16<small>期</small></div></div>
  <div class="cv-topic">膝　·　力线、滑囊与前膝痛</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('53_3')}"><img src="{b64('55_1')}"></div>
  <div class="cv-row3"><img src="{b64('53_8')}"><img src="{b64('55_2')}"><img src="{b64('54_3')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>大腿肌肉拉伤</div><div><b>02</b>膝周神经</div><div><b>03</b>下肢力线</div>
    <div><b>04</b>膝周滑囊</div><div><b>05</b>腘窝囊肿</div><div><b>06</b>髌股疼痛</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、肌肉损伤 =================
page(0, '大腿肌肉拉伤：多发在肌腱连接处', '直接撞伤和间接拉伤要分开', f'''
<div class="stats"><div class="hot"><b>92%</b><span>肌肉损伤发生在下肢</span></div><div><b>31%</b><span>职业足球伤病中占比</span></div><div><b>12–37%</b><span>腘绳肌单项占比</span></div></div>
{row(F('51_1', '股二头肌长头损伤后大腿内侧和后方大片淤青：a 后面观 b 侧面观'))}
{two(box('直接损伤', '外力直接作用在肌肉上，如撞击、挫伤，多见于橄榄球、篮球、足球等身体接触项目。常表现为出血、血肿，部位就在受力处。'),
     box('间接损伤', '肌肉在收缩状态下被突然、过度拉长，多发生在<b>离心收缩</b>阶段，常见于非接触运动。好发于<b>肌腱连接处</b>：这里吸收能量的能力低于肌肉和肌腱本身。'))}
<p class="note">常累及腘绳肌、内收肌、股四头肌和小腿三头肌；比赛中的发生风险约为训练时的 6 倍，30 岁以上更易伤小腿</p>''')

page(0, '肌肉拉伤怎么查、怎么分级', '一定和健侧对比', f'''
{row(F('51_2', '在受检者指出的痛点摸到凹陷：提示股四头肌损伤较重'), F('51_3', '股直肌近全层撕裂后肌腹向远端回缩：a 放松 b 抬腿主动收缩'))}
<table class="tbl"><tr><th style="width:22%">步骤</th><th>看什么</th></tr>
<tr><td>视诊</td><td>淤青、肿胀、血肿、肌肉回缩、轮廓改变；后三者只见于结构性撕裂，提示较重</td></tr>
<tr><td>触诊</td><td>压痛局限多为结构性损伤，范围大多为功能性；能摸到凹陷多为严重撕裂</td></tr>
<tr><td>抗阻</td><td>远端加阻力，多个姿势测等长肌力和诱发痛；无力和疼痛同样重要</td></tr>
<tr><td>牵拉</td><td>牵拉痛提示撕裂；腘绳肌可用直腿抬高、主动/被动伸膝估计长度</td></tr></table>
<table class="tbl"><tr><th style="width:16%">分级</th><th style="width:30%">活动度</th><th>表现</th></tr>
<tr><td>Ⅰ 轻度</td><td>无痛全范围或差 &lt;10°</td><td>痛点局限、轻度不适，可继续运动</td></tr>
<tr><td>Ⅱ 中度</td><td>差 10–25°，活动痛</td><td>中度疼痛，无法继续运动</td></tr>
<tr><td>Ⅲ 重度</td><td>丢失 &gt;50%</td><td>伤后立即倒地，弥漫痛、出血，周径较健侧减少 &gt;12 mm</td></tr></table>''')

page(0, '慕尼黑分类：功能性还是结构性', 'MRI 阴性不代表没问题', f'''
<table class="tbl"><tr><th style="width:16%">大类</th><th style="width:36%">类型</th><th>MRI</th></tr>
<tr><td rowspan="2">直接</td><td>挫伤：钝性外力，肌肉完整</td><td>血肿</td></tr>
<tr><td>撕裂伤：钝性外力，肌肉断裂</td><td>血肿</td></tr>
<tr><td rowspan="4">间接 · 功能性</td><td>1A 疲劳性：肌肉发紧</td><td>阴性</td></tr>
<tr><td>1B 迟发性肌肉酸痛</td><td>阴性或水肿</td></tr>
<tr><td>2A 脊柱相关：脊柱问题致肌张力增高</td><td>阴性或水肿</td></tr>
<tr><td>2B 肌肉相关：神经肌肉控制改变</td><td>阴性或水肿</td></tr>
<tr><td rowspan="3">间接 · 结构性</td><td>3A 小的部分撕裂</td><td>纤维中断</td></tr>
<tr><td>3B 中度部分撕裂</td><td>回缩、血肿</td></tr>
<tr><td>4 次全或完全撕裂、撕脱</td><td>完全中断</td></tr></table>
{two(box('超声', '快、便宜，可动态观察，适合随访愈合过程；诊断不明、恢复慢于预期时尤其有用。'),
     box('MRI', '评估肌肉结构和损伤范围的“金标准”。分级体系仍在发展，早期的轻、中、重三级主要依据专家意见。'))}''')

# ================= 二、神经 =================
page(1, '隐神经髌下支：膝前内侧“牙痛”', '取腱和关节镜入口附近容易伤到', f'''
{side(row(F('52_3', '髌下疼痛综合征触发点示意：X 为触发点，阴影为疼痛区（patella 髌骨，medial side 内侧）'), cls='v w420'),
      box('解剖', '隐神经是股神经长的皮支，在膝水平分出髌下支，绕缝匠肌后缘穿出阔筋膜，在膝前内侧皮下分 3 支，支配膝内侧、前方和髌腱表面皮肤。走行变异多，左右可以不同。') +
      box('怎么伤', '直接摔跪在膝上，或关节镜、膝关节置换、前交叉韧带重建取髌腱或腘绳肌腱时损伤，<b>取腱时多见</b>。'))}
{two(box('表现', '感觉减退、感觉异常、痛性神经瘤，甚至复杂区域疼痛。疼痛像<b>牙痛</b>，静息时也有，按压该区皮肤加重。'),
     box('鉴别', '同一区域还有股外侧皮神经、股中间皮神经、股内侧皮神经前支，考虑神经瘤时要一并排查。从发病到明确常拖很久。'))}''')

page(1, '腓总神经：足下垂要和 L5 区分', '查内翻和反射是关键', f'''
{two(box('解剖', '坐骨神经在腘窝上方分出腓总神经，绕<b>腓骨颈</b>穿过纤维骨性隧道后分为深、浅两支。深支管胫前肌、趾长伸肌、拇长伸肌（背伸、伸趾）和第 1 趾蹼感觉；浅支管腓骨长短肌（外翻）和小腿前外、足背感觉。'),
     box('常见原因', '跪、跷二郎腿、长时间蹲、硬床久躺；体重骤减、营养不良、糖尿病易感（脂肪保护层变薄）；卧床时髋外旋位压迫。占位中<b>神经内腱鞘囊肿</b>多见，其次神经鞘瘤、神经纤维瘤、骨软骨瘤等。'))}
<table class="tbl"><tr><th style="width:30%">表现</th><th>提示</th></tr>
<tr><td>背伸、伸趾、外翻无力（足下垂）</td><td>腓总神经病变</td></tr>
<tr><td>内翻也无力</td><td>胫后肌由胫神经支配，病变超出腓总神经（如 L5 神经根）</td></tr>
<tr><td>腰痛、大腿后外侧痛</td><td>脊柱来源可能</td></tr>
<tr><td>Babinski 征阳性</td><td>中枢性足下垂</td></tr>
<tr><td>膝跳、跟腱反射减弱或消失</td><td>倾向周围性原因</td></tr></table>
<p class="note">疼痛常早于感觉改变；叩击腓骨头处可诱发小腿外侧或足部异样感。也要看小腿有无淤青、水肿、溃疡</p>''')

# ================= 三、力线 =================
page(2, '站着看力线：前、后、侧三面', '两腿一起看，比对称', f'''
{row(F('53_3', '赤足双足并拢站立。上：前面观（左正常，右膝内翻） 中：后面观 下：侧面观（右为膝内翻伴伸膝不足）'))}
{two(box('前面', '膝内翻或外翻；髌骨朝向：<b>“斜视”髌骨</b>（朝内）髌股痛更多见，<b>朝外</b>与反复半脱位相关；外翻者更易外侧半脱位。'),
     box('侧面和后面', '侧面看屈膝挛缩、足弓、趾畸形、骨盆前倾和腰椎前凸；后面看髂嵴高低、臀肌、腘窝肿胀、后足和脊柱侧弯。'))}''')

page(2, '解剖轴和机械轴', '量角器只能估，确认靠站立全长片', f'''
{row(F('53_4', '解剖轴：股骨与胫骨长轴的夹角（左外翻，右内翻）'), F('53_5', '机械轴：股骨头中心到踝中心的“铅垂线”（左起外翻、正常、内翻）'), F('53_7', 'Q 角：髂前上棘与胫骨结节分别连到髌骨中点的夹角'))}
<div class="stats"><div><b>15°</b><span>Q 角平均</span></div><div><b>14°</b><span>男性</span></div><div class="hot"><b>17°</b><span>女性</span></div></div>
{two(box('临床测量', '量角器贴在大腿前方、小腿和髌骨上，得到临床内外翻角，要和站立位下肢全长片一起看。机械轴从股骨头经膝到踝中心，反映整体功能力线。'),
     box('Q 角增大的原因', '髌骨朝内、胫骨结节外移、股骨前倾和胫骨外扭转都会使 Q 角增大，增加髌股痛倾向。'))}''')

page(2, '步态、活动度和坐位检查', '找内翻甩动、看胫骨结节', f'''
{row(F('53_2', '步态：a 足跟着地 b 全足着地 c 站立中期'), F('53_8', '坐位小腿下垂，看髌骨高度和轨迹'))}
{two(box('步态', '站立期看有无<b>内翻或外翻甩动</b>（thrust），提示骨与软组织共同参与；内翻甩动可提示外侧副韧带或后外侧角不足。步长不对称要量下肢长度。屈髋受限、尤其旋转受限，也会改变步态和负荷。'),
     box('坐位', '胫骨结节或髌骨下极肿胀提示骨软骨病、止点腱病或髌腱部分撕裂。高位髌骨朝天花板，低位髌骨像被吸进髁间沟。伸膝末段半脱位即 J 字征。'))}
<div class="stats"><div><b>&lt;8°</b><span>女性结节-沟角</span></div><div><b>&lt;5°</b><span>男性结节-沟角</span></div><div class="hot"><b>↑</b><span>增大提示结节外移、髌股痛和不稳</span></div></div>
{box('查畸形时记下', '畸形多严重？外翻力能把膝推回多接近中立（可矫正性）？内外侧副韧带终点是否坚实？有无固定屈曲畸形？')}''')

# ================= 四、滑囊 =================
page(3, '膝周滑囊地图', '前、内、外、后四组', f'''
<table class="tbl"><tr><th style="width:12%">部位</th><th style="width:28%">滑囊</th><th>位置与要点</th></tr>
<tr><td rowspan="4">前</td><td>髌上囊</td><td>股四头肌腱与股骨前面之间；<b>85%</b> 成人与关节腔相通，肿多为关节积液</td></tr>
<tr><td>髌前囊</td><td>髌骨前皮下，可分皮下、筋膜下、腱膜下三层；易受反复跪压</td></tr>
<tr><td>髌下浅囊</td><td>胫骨结节与皮肤之间，约 55% 存在；常跪者多见</td></tr>
<tr><td>髌下深囊</td><td>髌腱远端、胫骨前方与脂肪垫之间；跑跳者多见，易被当成髌腱病</td></tr>
<tr><td rowspan="3">内</td><td>鹅足囊</td><td>缝匠肌、股薄肌、半腱肌联合止点深面</td></tr>
<tr><td>内侧副韧带囊</td><td>内侧副韧带深、浅层之间</td></tr>
<tr><td>半膜肌-内侧副韧带囊</td><td>U 形，关节线到其下 1–2 cm，易与内侧半月板伤混淆</td></tr>
<tr><td rowspan="2">外</td><td>外侧副韧带-股二头肌囊</td><td>按压外侧副韧带远端痛</td></tr>
<tr><td>髂胫束囊</td><td>Gerdy 结节处；坡道跑步者多见，前外侧痛</td></tr>
<tr><td>后</td><td>腓肠肌-半膜肌囊</td><td>腘窝囊肿（Baker 囊肿）来源</td></tr></table>
<p class="note">滑囊炎按诱因分外伤性、炎症性（类风湿、痛风、狼疮等）、感染性和增生性；与关节相通的滑囊肿大，可能反映关节内问题</p>''')

page(3, '髌前滑囊炎：先分感染和非感染', '决定后续怎么处理', f'''
{side(row(F('54_1', '髌前滑囊炎超声：沿髌腱长轴见无回声积液（箭头）伴滑膜增厚。P 髌骨，PT 髌腱'), cls='v w420'),
      box('谁容易得', '多见于 40–60 岁男性。非感染性多因反复跪压，如保洁、铺瓷砖等职业。') +
      box('感染从哪来', '多经皮肤：外伤、穿刺、皮肤感染；血源性少见。约 <b>80%</b> 为金黄色葡萄球菌。免疫力低下、酗酒、糖尿病、慢性肾病者易感。'))}
<div class="stats"><div class="hot"><b>≥2.2 °C</b><span>两侧皮温差提示感染</span></div><div><b>94%</b><span>该标准特异度</span></div><div><b>活动度</b><span>多不受限，深屈加重</span></div></div>
{two(box('表现', '髌前疼痛、肿胀、发热感，有时局部发红，但这些并不特异；伴<b>发热</b>要考虑感染。也有研究认为单靠查体无法确定病因。'),
     box('进一步', '穿刺液：淡黄多为非感染，带血见于外伤或劳损，<b>浑浊脓性</b>提示感染，并送培养。血 CRP、白细胞升高支持感染。X 线可看有无异物、气体。'))}''')

page(3, '内侧和外侧滑囊炎', '膝内侧痛不只是半月板', f'''
<div class="stats"><div class="hot"><b>83.3%</b><span>鹅足滑囊炎者 X 线有骨关节炎</span></div><div><b>46.8%</b><span>膝骨关节炎者查出鹅足问题</span></div><div><b>16 mm</b><span>鹅足囊下缘距胫骨结节</span></div></div>
{two(box('鹅足滑囊炎', '上下楼、从椅子上站起、侧卧时两膝相压出现<b>内侧痛</b>。骨关节炎患者内侧痛快速加重或转为夜间痛时要想到它。鉴别深静脉血栓、外伤或抗凝后肌肉出血；滑囊破裂少见，也可致单侧小腿急性肿胀。'),
     box('内侧副韧带囊', '正常无液体，发炎时影像才可见；无症状者也可见积液。要与内侧半月板囊肿（与半月板相连）区分，骨赘刺激也可引起。'))}
{two(box('半膜肌-内侧副韧带囊', '后内侧痛，位于鹅足上后方、关节线或稍下；伸膝、外旋加外翻时肌腱被夹在韧带与胫骨髁之间。易与内侧半月板伤混淆，过早恢复运动易复发。'),
     box('外侧', '<b>外侧副韧带-股二头肌囊</b>：按压外侧副韧带远端痛。<b>髂胫束囊</b>：前外侧痛，与髂胫束腱病、外侧半月板或外侧副韧带伤相似；运动后超声有助区分。'))}''')

page(3, '腘窝囊肿：多和关节内问题有关', '单向“阀门”让液体只进不出', f'''
{row(F('54_2', '关节镜下的阀门结构：拉开滑膜皱襞，后方为腓肠肌内侧头肌腱（mGC）'), F('54_3', 'MRI 轴位：扩张的滑囊在腓肠肌内侧头（红箭头）与半膜肌腱（绿箭头）之间与关节相通'))}
<div class="stats"><div><b>5–38%</b><span>膝 MRI 中可见</span></div><div class="hot"><b>&gt;60%</b><span>合并内侧半月板后角撕裂</span></div><div><b>&gt;50 岁</b><span>关节与滑囊相通更常见</span></div></div>
{two(box('Foucher 征', '仰卧，检查者触摸腘窝，把膝从伸直抬到屈 90°：伸直时摸到<b>张力高、有压痛</b>的包块，屈膝时腓肠肌、半腱肌放松，包块<b>变软</b>。结果较主观。'),
     box('压迫和破裂', '压迫腘静脉致小腿肿胀甚至血栓，压迫腘动脉致间歇性跛行，压迫胫神经致腓肠肌萎缩和麻痛。破裂后液体流入小腿，疼痛、肿胀、发红，易被误认为血栓性静脉炎（假性血栓性静脉炎）。'))}
<p class="note">超声是首选确认手段，看到囊肿颈部位于腓肠肌内侧头与半膜肌腱之间支持腘窝囊肿；MRI 可同时评估关节内病变。儿童少见，多与关节内病变无关</p>''')

# ================= 五、髌股疼痛 =================
page(4, '髌股疼痛：常见、多因素', '跑者和青少年尤其多', f'''
<div class="stats"><div class="hot"><b>22.7%</b><span>普通人年患病率</span></div><div><b>28.9%</b><span>青少年年患病率</span></div><div><b>16–25</b><span>% 跑步损伤中占比</span></div></div>
{two(box('病史怎么问', '是痛还是不稳？急性还是慢性？有无外伤？单侧还是双侧？近期训练量、强度、深蹲和弓步有无增加？加重因素：跑步、<b>久坐</b>（“电影院征”）、蹲、上下台阶。'),
     box('“画圈征”', '受检者常说痛在髌骨“后面、下面、周围”，说不准具体点，用手在髌骨周围画一个圈。也可有打软腿，多是疼痛或失用导致股四头肌一过性抑制，而非真性不稳。'))}
<table class="tbl"><tr><th style="width:30%">思路</th><th>要点</th></tr>
<tr><td>六个疼痛来源</td><td>软骨下骨、滑膜、支持带、皮肤、肌肉、神经</td></tr>
<tr><td>力学模型</td><td>髌骨外移、高低位、滑车发育不良、TT-TG 距离等</td></tr>
<tr><td>“功能包络”</td><td>负荷超出组织可承受的无痛范围就会痛；髋、足和膝本身因素共同参与</td></tr></table>
<p class="note">女性多于男性，研究中约为 1.35–2.23 倍</p>''')

page(4, '动态测试和柔韧性', '看髋和躯干能否控制住膝', f'''
{side(row(F('55_4', '俯卧评估股骨前倾：a 屈膝，比较髋内外旋 b 髋外旋'), cls='v w420'),
      box('单腿蹲起', '早期屈膝时髌骨进入滑车前突然内移，即“曲棍球杆”状 J 字征。该测试阳性者 <b>80%</b> 有髌股痛。') +
      box('台阶下降', '20 cm 台阶，双臂交叉胸前，单腿缓慢下蹲到对侧足跟触地，约 2 秒 1 次，做 5–10 次。看髌骨进出滑车、躯干旋转和髋控制。'))}
{box('髌股痛常见代偿', '对侧骨盆下沉、髋内收内旋、膝外展、胫骨外旋、足过度旋前；同侧躯干侧倾。常与髋外展、外旋肌力不足有关。', 'warn')}
{two(box('Ober 试验', '健侧卧，下方腿屈膝。检查者屈髋屈膝 90° 后把髋外展、后伸，再让大腿自然下落：能落到水平线下且不痛为阴性；停在外展位并有外侧膝痛为阳性（髂胫束紧）。改良法伸膝进行，正常下落约 10°。'),
     box('Ely 试验', '俯卧，髋中立伸直，屈膝牵拉股直肌；屈膝时髋跟着屈起，提示股直肌紧张。俯卧位还可查伸髋、腘绳肌力量。'))}''')

page(4, '髌骨活动度和压磨', '两侧对比才有意义', f'''
{row(F('55_1', '髌骨滑动：屈膝 30° 垫毛巾卷，拇指、示指捏住髌骨 a 静息位 b 向内推'), F('55_2', '倾斜试验：伸膝，拇指掀起髌骨外缘'))}
<div class="stats"><div class="hot"><b>2 份</b><span>正常被动滑动（共 4 份）</span></div><div><b>&lt;1 份</b><span>对侧支持带紧</span></div><div><b>&gt;3 份</b><span>活动过度，多见于青春期女孩</span></div></div>
{side(row(F('55_3', '压磨试验：手指把髌骨向下压入滑车'), cls='v w300'),
      box('倾斜试验', '伸膝，压髌骨内缘、掀外缘。外缘抬不到<b>水平（0°）</b>为阳性，提示外侧支持带紧，也见于髌股骨关节炎；正常可抬过水平，内外倾约 15°。') +
      box('压磨（Clarke）', '伸膝，手放髌骨上缘把它推向远端，让受检者收缩股四头肌并给阻力；出现疼痛、摩擦或恐惧为阳性。外推恐惧试验放在内推之后做。'))}''')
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
