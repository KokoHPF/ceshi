#!/usr/bin/env python3
"""肌骨查体⑧ 腕手活动度与尺侧腕痛 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 24–27 章。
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


SECS = ['前臂与腕的力学','腕手活动度','腕部试验与 TFCC']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>⑧</em></span><span class="issue">腕手活动度与尺侧腕痛</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 24–27 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>8<small>期</small></div></div>
  <div class="cv-topic">腕　·　活动度测量与尺侧腕痛</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('25_9')}"><img src="{b64('27_3')}"></div>
  <div class="cv-row3"><img src="{b64('25_14')}"><img src="{b64('26_1')}"><img src="{b64('27_5')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>前臂与腕力学</div><div><b>02</b>腕活动度</div><div><b>03</b>拇指与手指</div>
    <div><b>04</b>压痛点地图</div><div><b>05</b>TFCC 试验</div><div><b>06</b>尺侧腕伸肌</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、力学 =================
page(0, '前臂旋转：桡骨绕着尺骨转', '下尺桡关节靠 TFCC 稳住', f'''
{side(row(F('24_1', '旋前到底时，桡骨相对尺骨再向掌侧移 1.8 mm、尺偏 4°'), cls='v w420'),
      box('转多少', '桡骨绕尺骨旋转约 <b>135°</b>，腕和手内再加 20–25°，所以手总共能转约 180°。旋转轴从桡骨头中心穿到尺骨<b>小凹</b>，在 2 mm 范围内轻微移动。') +
      box('两个桡尺关节', '近端靠<b>环状韧带</b>包住桡骨头；远端主要靠三角纤维软骨复合体（TFCC）中的<b>桡尺韧带</b>。桡尺韧带断裂时，桡骨会过度旋转（“雨刷样”）、移位增大，旋前时尺骨头突出。'))}
{side(row(F('24_3', '骨间膜腱性部分：把桡骨的负荷传给尺骨，并维持两骨稳定'), cls='v w300'),
      box('骨间膜', '分隔屈伸肌、提供肌肉起点、防止桡尺骨分开、把桡骨的负荷分给尺骨。腱性部分从尺骨远 1/4 斜向桡骨中段，作用关键。') +
      box('Essex-Lopresti 损伤', '桡骨头（粉碎）骨折 + 下尺桡关节脱位，同时骨间膜断裂、TFCC 撕脱。看到桡骨头骨折，别忘了摸腕尺侧。', 'warn'))}''')

page(0, '腕：两排腕骨，三个关节', '近排腕骨像“夹心层”，容易失稳', f'''
{side(row(F('24_7zh', '腕的三个关节', '24.7'), cls='v w420'),
      box('分工', '桡偏主要在腕中关节（约 60%），尺偏更是（约 86%）；屈腕 60% 在腕中关节，伸腕 66.5% 在桡腕关节。') +
      box('近排的“拉锯”', '远排腕骨很稳。近排中，舟骨受轴向负荷和桡侧腕屈肌牵拉<b>倾向于屈</b>，三角骨倾向于伸；舟月、月三角韧带把它们连成一体。'))}
<table class="tbl"><tr><th style="width:30%">损伤</th><th>结果</th></tr>
<tr><td>舟月韧带断裂</td><td>舟骨屈、月骨和三角骨伸，舟月间隙增宽，侧位见 <b>DISI</b>（背侧嵌插段不稳）</td></tr>
<tr><td>月三角韧带 + 背侧腕骨间韧带撕脱</td><td>舟骨和月骨屈、三角骨伸，月骨掌屈，即 <b>VISI</b></td></tr>
<tr><td>舟骨腰部骨折或不愈合</td><td>同样可出现 DISI</td></tr></table>''')

# ================= 二、活动度 =================
page(1, '腕活动度：怎么量才可靠', '背—掌侧法更可靠，几种方法不要混用', f'''
{row(F('25_1', '通用量角器'), F('25_3', '手指量角器'), F('25_4', '倾角仪'))}
<table class="tbl"><tr><th style="width:22%">方向</th><th style="width:22%">正常（°）</th><th>日常活动所需（°）</th></tr>
<tr><td>屈</td><td>75 ± 6.6</td><td>约 40</td></tr>
<tr><td>伸</td><td>74 ± 6.6</td><td>38–40</td></tr>
<tr><td>桡偏</td><td>21 ± 4.0</td><td>约 28（桡尺偏合计约 40）</td></tr>
<tr><td>尺偏</td><td>35 ± 3.8</td><td>约 38</td></tr>
<tr><td>旋前</td><td>75 ± 5.3</td><td>约 13</td></tr>
<tr><td>旋后</td><td>81 ± 4.0</td><td>约 53</td></tr></table>
{two(box('姿势', '肩外展 90°、屈肘 90°，前臂舒服地放在桌上；量屈伸时腕保持在桡尺偏中立位，量桡尺偏时保持在屈伸中立位。'),
     box('轴心', '腕的运动中心在<b>头状骨近端</b>。旋转则让上臂贴胸壁、屈肘 90°，用量角器或倾角仪测。'))}''')

page(1, '腕屈伸、桡尺偏与旋转的量法', '固定臂、移动臂各放在哪', f'''
{row(F('25_5', '背—掌侧法'), F('25_6', '尺侧法'), F('25_7', '桡侧法'))}
{row(F('25_9', '桡偏与尺偏'), F('25_10', '量角器测旋后、旋前'), F('25_11', '倾角仪测旋转'))}
<table class="tbl"><tr><th style="width:22%">方法</th><th style="width:40%">固定臂</th><th>移动臂</th></tr>
<tr><td>背—掌侧法</td><td>屈腕放前臂背面，伸腕放前臂掌面</td><td>第 3 掌骨</td></tr>
<tr><td>尺侧法 / 桡侧法</td><td>沿尺骨 / 桡骨干中线</td><td>平行第 3 掌骨</td></tr>
<tr><td>桡尺偏</td><td>前臂背侧中轴</td><td>第 3 掌骨</td></tr>
<tr><td>旋后 / 旋前</td><td>尺骨茎突尺侧，垂直地面或平行肱骨</td><td>腕掌侧 / 腕背侧</td></tr></table>''')

page(1, '拇指：外展与对掌', '腕掌关节好量又稳定的是对掌', f'''
{row(F('25_12', '掌侧外展'), F('25_13', '桡侧外展'), F('25_14', 'Kapandji 评分 0–10'), F('25_15', '对掌距离'))}
{two(box('外展', '轴心在桡骨茎突，固定臂沿第 2 掌骨，移动臂沿第 1 掌骨。<b>掌侧外展</b>：垂直于手掌平面离开示指；<b>桡侧外展</b>：在手掌平面内张开。'),
     box('对掌', '屈、内旋、外展的组合。<b>Kapandji 评分</b>不需要工具：拇指尖依次碰到其余手指的位置，碰到小指根部远侧掌横纹为 10 分。也可量拇指指间关节横纹到第 3 掌骨远侧掌横纹的距离。'))}
<table class="tbl"><tr><th>腕掌桡侧外展</th><th>掌侧外展</th><th>Kapandji</th><th>掌指 伸/屈</th><th>指间 伸/屈</th></tr>
<tr><td>61.2°</td><td>62.9°</td><td>9</td><td>8 / 60°</td><td>12 / 88°</td></tr></table>''')

page(1, '手指：建议在握拳位量', '从示指到小指，屈曲越来越多', f'''
{row(F('25_16', '掌指关节'), F('25_17', '近端指间关节'), F('25_18', '远端指间关节'))}
<table class="tbl"><tr><th style="width:16%">手指</th><th>掌指 伸/屈</th><th>近节指间 伸/屈</th><th>远节指间 伸/屈</th></tr>
<tr><td>示指</td><td>22 / 86</td><td>7 / 102</td><td>8 / 72</td></tr>
<tr><td>中指</td><td>18 / 91</td><td>7 / 105</td><td>8 / 71</td></tr>
<tr><td>环指</td><td>23 / 99</td><td>6 / 108</td><td>8 / 63</td></tr>
<tr><td>小指</td><td>19 / 105</td><td>9 / 106</td><td>8 / 65</td></tr></table>
{side(row(F('25_19', '复合屈曲：指尖到远侧掌横纹的距离'), cls='v w300'),
      box('怎么放', '量掌指关节时腕放中立，避免外在肌腱张力干扰。量角器放背侧，肿胀或背侧有肿物时改放侧面。手指总是协同使用，建议在<b>复合位（握拳位）</b>量。') +
      box('总活动度', 'TAM = 三个关节主动屈曲之和 − 主动伸直欠缺之和；TPM 同理用被动值。多指多关节受累时，复合屈曲距离更快、也可靠。'))}''')

page(1, '主动和被动，要分开看', '差值本身就是线索', f'''
{two(box('主动 &lt; 被动', '提示肌肉或肌腱问题。<b>伸直迟滞</b>：主动伸不直，但被动可以伸直。'),
     box('被动也伸不直', '<b>固定屈曲挛缩</b>：被动也无法超过某个屈曲角度。'))}
<table class="tbl"><tr><th style="width:30%">日常所需</th><th>研究结果（°）</th></tr>
<tr><td>掌指关节</td><td>33–73（Hume）；19–71（Bain）；示指到小指 10–60、10–75、10–80、10–85（Hayashi）</td></tr>
<tr><td>近端指间关节</td><td>36–86（Hume）；23–87（Bain）</td></tr>
<tr><td>远端指间关节</td><td>20–61（Hume）；10–64（Bain）</td></tr>
<tr><td>类风湿人士掌指关节</td><td>近端指间关节活动正常时，30–40° 已能满足多数手部功能</td></tr></table>
<table class="tbl"><tr><th style="width:24%">影响因素</th><th>研究发现</th></tr>
<tr><td>性别</td><td>女性掌指关节伸展和总主动活动度多更大，腕活动度也常更大；也有研究认为无差别</td></tr>
<tr><td>族裔</td><td>与白人相比，华人<b>屈腕更多、伸腕更少</b>，桡尺偏相近</td></tr>
<tr><td>年龄 / 利手</td><td>年龄增长活动度可下降；非利手常更灵活（结论不一）</td></tr></table>
<p class="note">量角器仍是推荐工具；手机应用测腕活动度信度良好，可以让受检者在家自测</p>''')

# ================= 三、腕部试验与 TFCC =================
page(2, '腕痛先找压痛点', '压痛的位置，基本决定了往哪想', f'''
<table class="tbl"><tr><th style="width:58%">压痛部位</th><th>先想到</th></tr>
<tr><td>桡骨茎突桡侧（第 1 伸肌间室）</td><td>桡骨茎突狭窄性腱鞘炎（de Quervain）</td></tr>
<tr><td>鼻烟窝</td><td>舟骨骨折或不愈合</td></tr>
<tr><td>拇长伸肌腱与指总伸肌腱之间、桡骨远端缘远侧的凹陷（关节镜 3–4 入口）</td><td>舟月韧带损伤、舟月分离</td></tr>
<tr><td>尺骨茎突背侧或掌侧</td><td>TFCC 损伤</td></tr>
<tr><td>月骨尺侧近角</td><td>局部软骨缺损、尺腕撞击、月骨缺血性病变（Kienbock 病）</td></tr></table>
{side(row(F('26_1', 'Watson 试验'), cls='v w420'),
      box('Watson 试验', '检查者拇指顶住舟骨结节向背侧压，被动把腕从尺偏推到桡偏。舟月韧带撕裂时，可感到舟骨突然<b>“弹出”</b>并伴疼痛；舟骨不愈合也可阳性。') +
      box('X 线', '舟月分离时舟月间隙增宽，侧位见月骨背伸（DISI）。'))}''')

page(2, 'TFCC：尺侧腕痛的头号来源', '先问、再看、再摸', f'''
{side(row(F('27_1', '尺骨小凹（尺侧鼻烟窝）：ECU 尺侧腕伸肌、FCU 尺侧腕屈肌、US 尺骨茎突、P 豌豆骨'), cls='v w300'),
      box('组成', '关节盘、掌侧和背侧桡尺韧带、尺月韧带、尺三角韧带、尺侧腕伸肌腱鞘底、尺腕半月板样结构。桡尺韧带深层止于尺骨<b>小凹</b>、浅层止于茎突，是下尺桡关节的主要稳定结构。') +
      box('小凹征', '在尺骨茎突与豌豆骨之间、尺侧腕伸肌和尺侧腕屈肌之间的软点按压。Tay 报道敏感度 95.2%、特异度 86.5%；本章作者的数据为 64.8% 和 74.2%。'))}
{two(box('问诊和望诊', '受检者多能指出痛在腕中线的桡侧还是尺侧；拧毛巾、拧门把手时痛。桡尺韧带功能不全时，可见尺骨头<b>向背侧半脱位</b>，要看它是可复的还是固定的。'),
     box('别直奔 TFCC', '按固定顺序摸一遍整个腕并与健侧比。月三角间隙：屈腕 30°，在第 4、5 伸肌间室之间、下尺桡关节远侧一横指处。尺侧腕伸肌腱鞘炎：前臂<b>旋后</b>时肌腱在尺骨头上更突出。'))}''')

page(2, '浮动试验与琴键试验', '查下尺桡关节稳不稳', f'''
{row(F('27_3', '浮动试验：固定桡骨，前后推移尺骨'), F('26_3', '把桡骨和腕骨固定成一体推移尺骨头'), F('27_4', '琴键试验'))}
{two(box('浮动试验', '肘放桌上，前臂和腕中立、手指朝天花板。一手固定桡骨（和桡侧腕），一手前后推移尺骨远端，与健侧比较移动度和疼痛。中立位<b>可有 5 mm 以内</b>的移动，旋前和旋后位应<b>没有</b>移动；桡尺韧带断裂时没有终点。麻醉下没有肌肉保护，更敏感。'),
     box('分别查背侧、掌侧', '充分旋后时背侧深层纤维张力大：把尺骨推向受检者、桡骨拉向检查者。充分旋前时掌侧深层纤维张力大：尺骨推离检查者、桡骨拉向检查者。'))}
{box('琴键试验', '前臂旋前、手平放桌上。下尺桡关节不稳者尺骨头向背侧突出，按下去可复位，一松手又弹回，像按钢琴键。与健侧比有疼痛性松弛即阳性，提示桡尺韧带明显撕裂或撕脱。')}''')

page(2, '尺腕应力（研磨）试验与撑椅试验', '轴向加压 + 旋转，复现尺侧痛', f'''
{row(F('27_5', 'TFC 研磨试验：尺偏位轴向加压，被动旋转前臂'), F('26_2', '尺腕应力试验'), F('27_2', '双手被动旋转前臂到末端'))}
<table class="tbl"><tr><th style="width:24%">试验</th><th style="width:46%">做法</th><th>提示</th></tr>
<tr><td>TFC 研磨 / 尺腕应力</td><td>手充分尺偏并轴向加压，前臂从充分旋后转到旋前</td><td>研磨感伴痛或弹响：TFC 撕裂、尺腕撞击综合征。Nakamura 认为<b>尺偏 + 强力旋后</b>对 TFCC 损伤更敏感</td></tr>
<tr><td>只在旋后时阳性</td><td>尺偏 + 轴向加压下被动伸腕</td><td>尺骨茎突—三角骨撞击</td></tr>
<tr><td>Waiter 试验</td><td>尺侧腕骨轴向加压，从伸腕到尺偏再到屈腕</td><td>尺腕半月板样结构</td></tr>
<tr><td>撑椅（press）试验</td><td>坐位用患侧腕撑起体重</td><td>尺侧痛或因恐惧做不了</td></tr></table>
<p class="note">尺侧腕伸肌腱炎或脱位、下尺桡关节脱位也会让这些试验阳性；这类相似试验的准确性尚未被充分证实</p>''')

page(2, '尺侧腕伸肌：别把它当成 TFCC', '腱鞘底也是 TFCC 的一部分，但要分开查', f'''
<table class="tbl"><tr><th style="width:26%">试验</th><th style="width:46%">做法</th><th>阳性</th></tr>
<tr><td>协同试验（Ruland）</td><td>前臂旋后、屈肘 90°，检查者握住拇指和示指，让受检者对抗阻力张开虎口</td><td>腕尺侧痛：尺侧腕伸肌腱炎</td></tr>
<tr><td>协同试验（Nakamura 版）</td><td>检查者握住四指，让受检者把手指全部外展</td><td>尺侧腕伸肌沟处痛</td></tr>
<tr><td>Burkhart 半脱位试验</td><td>前臂充分旋后，一手摸肌腱，让受检者抗阻尺偏</td><td>摸到肌腱从尺骨茎突旁的纵沟滑出：腱鞘底断裂</td></tr></table>
{two(box('为什么用协同试验', '传统做法是抗阻伸腕 + 尺偏，但腕内问题也会因此痛。协同试验利用<b>拇外展时尺侧腕伸肌协同收缩</b>，不直接刺激病变区域，假阳性更少。'),
     box('小凹征的意义', '尺骨茎突掌侧是桡尺韧带掌侧部的起点。小凹征与 TFCC 小凹撕脱、尺三角韧带纵裂密切相关。'))}
<div class="stats"><div class="hot"><b>5 mm</b><span>中立位浮动试验可接受的移动</span></div><div><b>旋后</b><span>尺偏 + 旋后对 TFCC 敏感</span></div><div><b>拇外展</b><span>诱发尺侧腕伸肌协同收缩</span></div></div>''')

page(2, '影像：各有所长', '查体先定位，影像再确认', f'''
{row(F('26_4', 'X 线：舟月间隙增宽'), F('24_9', '侧位片：月骨背伸（DISI）'), F('26_5', 'T2* 磁共振：桡尺韧带从小凹撕脱'), F('26_6', '关节造影：造影剂渗入 TFCC 尺侧'))}
<table class="tbl"><tr><th style="width:20%">检查</th><th>擅长</th></tr>
<tr><td>X 线</td><td>骨折线、腕骨排列；舟月分离的间隙、DISI；下尺桡关节脱位时侧位见尺骨移位</td></tr>
<tr><td>CT</td><td>舟骨骨折、桡骨关节内骨折、舟月分离、下尺桡关节脱位；三维重建利于术前规划</td></tr>
<tr><td>磁共振</td><td>TFCC 小凹撕脱、水平撕裂、退变、周缘纵裂；舟月韧带断裂</td></tr>
<tr><td>关节造影</td><td>桡腕和下尺桡关节双注射；舟月、月三角韧带撕裂时造影剂进入腕中关节，TFCC 破裂时进入下尺桡关节</td></tr></table>
{box('来源与说明', '整理自 Lane、Gobbi 等主编《肌骨体格检查的艺术》（Springer/ISAKOS，2023）第 24–27 章，图片为原书插图，部分标注已改为中文。读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体检查请在专业人员指导下进行。')}''')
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
