#!/usr/bin/env python3
"""常见肌肉问题的手法处理 ② 腘绳肌 · 股四头肌 —— 图文卡片（1080×1440）。
内容整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（Soft Tissue Therapy for the Lower Limb, Human Kinetics 2025）第 4 章。
照片为原书图按图框裁切、未改动；图 4.4、4.23 为原图去除英文标注、原位换成中文。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64
from PIL import Image

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []


def src(n): return os.path.join(WORK, f'fig4_{n}.png')


def b64(n): return 'data:image/png;base64,' + base64.b64encode(open(src(n), 'rb').read()).decode()


def asp(n):
    w, h = Image.open(src(n)).size; return w / h


def F(n, cap, no=None):
    return (n, cap, no or n.replace('zh', ''))


def row(*figs, cls=''):
    sa = sum(asp(f[0]) for f in figs); gaps = 22 * (len(figs) - 1)
    inner = ''.join(f'<figure style="flex:{asp(f[0]):.4f} 1 0"><img src="{b64(f[0])}"><figcaption><b>图 4.{f[2]}</b><i>｜</i>{f[1]}</figcaption></figure>' for f in figs)
    return f'<div class="frow {cls}" style="--sa:{sa:.4f};--gp:{gaps}px">{inner}</div>'


def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><span>{i+1}</span><div>{t}</div></li>' for i, t in enumerate(items)) + '</ol>'


def box(label, html, kind=''):
    return f'<div class="box {kind}"><b class="lab">{label}</b>{html}</div>'


def side(fig_html, text_html, rev=False):
    return f'<div class="side{" rev" if rev else ""}">{fig_html}<div class="txt">{text_html}</div></div>'


def two(a, b): return f'<div class="two"><div class="col">{a}</div><div class="col">{b}</div></div>'


SECS = ['腘绳肌拉伤', '腘绳肌紧张', '腘绳肌抽筋', '股四头肌紧张']
NUM = '一二三四'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">常见肌肉问题的手法处理<em>②</em></span><span class="issue">腘绳肌 · 股四头肌</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 约翰逊《下肢软组织疗法》第 4 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">下肢软组织疗法 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">常见肌肉问题的<br>手法处理</div><div class="cv-no"><small>第</small>2<small>期</small></div></div>
  <div class="cv-topic">腘绳肌　·　股四头肌</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('4zh')}"></div>
  <div class="cv-row3"><img src="{b64('9')}"><img src="{b64('13a')}"><img src="{b64('26b')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g g2">
    <div><b>01</b>腘绳肌拉伤</div><div><b>02</b>腘绳肌紧张</div>
    <div><b>03</b>腘绳肌抽筋</div><div><b>04</b>股四头肌紧张</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 约翰逊《下肢软组织疗法》2025 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、腘绳肌拉伤 =================
page(0, '拉伤分三级，处理分阶段', '多发生在股二头肌近端的肌肉肌腱连接处', f'''
<div class="stages">
 <div class="st t"><b>轻度</b><p>少量肌纤维撕裂</p></div>
 <div class="st r"><b>中度</b><p>更多纤维受损，<b>功能明显下降</b></p></div>
 <div class="st k"><b>重度</b><p>肌肉<span class="red">完全断裂</span>，常有瘀青、无力</p></div>
</div>
{box('四个共同表现', '按压痛；<b>拉伸</b>时痛；<b>抗阻屈膝</b>痛；<b>抗阻伸髋</b>痛。')}
{row(F('1', '前臂轻柔推抚腘绳肌'))}
{two(box('急性期', '目标是<b>保护受损组织</b>：<span class="red">深层推揉与一切拉伸都先停</span>。', 'warn'),
     box('亚急性期', '<mark>疼痛消退远早于愈合完成</mark>，仍要保守；目标是少丢力量、少丢髋膝活动度。'))}''')

page(0, '亚急性期：轻推、主动拉、练力量', '在不痛的范围内进行', f'''
{two('<h3>推揉怎么做</h3>' + steps(['<b>撕裂处上方</b>轻柔推抚，帮助淋巴回流', '先用指尖探查有无粘连', '前臂从膝上方<mark>缓慢滑向坐骨</mark>，大面积、力度轻']),
     box('不做', '<span class="red">深层推揉</span>；<span class="red">被动拉伸</span>（等肌肉愈合后再用）。', 'warn') +
     box('小技巧', '仰卧时腘绳肌处于缩短状态；与其让对方自己抱腿，不如把腿<b>搭在复健师肩上</b>。'))}
{row(F('2a', 'a 仰卧，用前臂', '2'), F('2b', 'b 仰卧，用拳', '2'))}
{row(F('3a', 'a 主动勾脚', '3'), F('3b', 'b 毛巾加大张力', '3'))}
<p class="tight">早期主动拉伸同时牵到小腿与腘绳肌；<b>不必拉到关节末端</b>。之后的<mark>力量训练</mark>是恢复的重要一环。</p>''')

# ================= 二、腘绳肌紧张 =================
page(1, '扳机点：常被当成坐骨神经受压', '跑步、网球、赛艇人士常见；司机、上班族久坐也容易紧', f'''
{row(F('4zh', '腘绳肌扳机点（白圈所示）', '4'))}
{two(box('分布与牵涉痛', '三块肌肉的<b>中下段</b>都有；痛向<b>膝后</b>和<b>大腿后侧上部</b>放射。') +
     box('什么会加重', '<mark>屈膝久坐</mark>（开车、伏案）；伤病后卧床、坐轮椅；大腿后侧长时间受压。'),
     box('别急着下结论', '沿大腿后侧往下放射的痛，<span class="red">不一定是坐骨神经受压</span>，也可能来自腘绳肌扳机点。', 'warn') +
     box('研究速递', '30 名腘绳肌紧张的运动男性：<b>扳机点放松 + 拉伸</b>，效果明显好于单纯拉伸（2010 年研究）。'))}
<p class="tight">单靠推揉很难缓解紧张，需要配合扳机点放松、拉伸和软组织松解。俯卧、侧卧、仰卧都能触诊，<b>膝关节保持屈曲</b>。</p>''')

page(1, '找到扳机点，用拇指、用肘、用网球', '先拇指定位，再选合适的施压方式', f'''
{row(F('5', '拇指触诊扳机点'), F('6a', 'a 俯卧用肘', '6'), F('6b', 'b 仰卧用肘', '6'))}
{row(F('7a', 'a 坐在网球上', '7'), F('7b', 'b 仰卧手扶网球', '7'))}
{two(box('坐着压', '更省力，但<b>腿很重</b>：<mark>约 30 秒换一次位置</mark>。'),
     box('躺着压', '手扶网球贴住大腿后侧，自己控制力度。'))}''')

page(1, '拉伸：被动、主动都可以', '扳机点放松后接着拉，单独做也行', f'''
{side(row(F('8', '传统腘绳肌拉伸'), cls='v'),
      '<h3>肌肉能量技术</h3>' + steps(['被动屈髋，拉长腘绳肌', '患者用腿<b>顶复健师肩部 7–10 秒</b>，放松 2–3 秒', '再屈髋一点，<mark>保持 30 秒</mark>', '共重复 3 轮']) +
      box('研究速递', '另一组改为<b>放松枕下肌</b>（每次 2 分钟，连续 5 天），两种方法都改善了腘绳肌柔韧性（2021 年研究）。'))}
{row(F('9', '毛巾辅助主动拉伸'), F('10', '屈右髋，拉伸右侧腘绳肌'))}
{two(box('毛巾拉伸', '勾脚也会拉到小腿，有人会不适；不想在地上做，可把腿<b>搭在凳子上</b>前倾。'),
     box('谁要小心', '凳上拉伸：<span class="red">平衡差的人不适合</span>；图 4.10：会压到对侧膝，<span class="red">膝关节有问题者避免</span>。', 'warn'))}''')

page(1, '软组织松解①：俯卧被动', '锁定 → 伸膝，由近及远逐段推进', f'''
{row(F('11a', 'a 靠近坐骨锁定', '11'), F('11b', 'b 保持锁定，伸膝', '11'))}
{row(F('12a', 'a 更远端再锁定', '12'), F('12b', 'b 保持锁定，伸膝', '12'))}
{two(steps(['被动屈膝，拇指或<b>软拳</b>在坐骨附近锁定', '压力<mark>朝向坐骨</mark>，不要垂直下压', '保持锁定，被动伸膝', '换更远端锁定点，一路做到肌腱']),
     box('动手前说明', '在臀下锁定可能让人觉得被冒犯：<span class="red">先告诉对方手放哪里</span>。', 'warn') +
     box('提示', '<span class="red">避开腘窝</span>；越靠近肌腱拉伸感越强，没感觉就改用主动辅助法。拇指只轻压。'))}''')

page(1, '软组织松解②：俯卧主动辅助', '腘绳肌力量大，需要更有力的锁定', f'''
{row(F('13a', 'a 用肘靠近坐骨锁定', '13'), F('13b', 'b 患者把腿放回床面', '13'))}
{two(steps(['患者主动屈膝', '前臂侧缘或肘在坐骨附近锁定，<b>压向臀部</b>', '保持锁定，患者<mark>慢慢把腿放下</mark>', '松开，向远端换点，按线条一路往下']),
     box('护好自己的腰', '前倾锁定容易伤腰：<b>两脚分开站宽</b>，上身重量撑在床或对方身上。', 'warn') +
     box('不必做满', '膝不用完全屈曲或伸直；后侧很紧的人一开始可能伸不直。'))}
{row(F('14', '处理靠近自己的那条腿'), F('15', '用肘尖做更集中的锁定'))}
<p class="tight">处理近侧腿更顺手，<b>右臂处理左腿</b>更省力；肘尖适合放松扳机点，但到了肌肉远端，<mark>拇指锁定更合适</mark>。</p>''')

page(1, '软组织松解③：仰卧，与患者自我松解', '仰卧用肘；自己在家用网球', f'''
{side(row(F('16', '仰卧位用肘锁定'), cls='v'),
      '<h3>仰卧 · 主动辅助</h3>' + steps(['髋、膝都屈到 <b>90° 以上</b>', '用肘压住腘绳肌', '保持压力，患者<mark>缓慢伸膝</mark>到伸直']))}
{row(F('17a', 'a 网球垫在腘绳肌下', '17'), F('17b', 'b 保持压住，慢慢伸膝', '17'))}
{two(box('怎么推进', '首个锁定点靠近坐骨，逐步往膝盖方向移；先外侧<b>股二头肌</b>，再内侧<b>半膜肌、半腱肌</b>。'),
     box('针对扳机点', '找到痛点后把球放在上面，<mark>同一处重复多次</mark>，直到痛点消散。'))}''')

page(1, '自我松解的两个细节', '脚踝角度与坐姿做法', f'''
{side(row(F('18a', 'a 踝中立', '18'), F('18b', 'b 勾脚，拉伸更强', '18')), box('踝关节角度', '多数人仰卧做时脚会半绷；<mark>主动勾脚</mark>能进一步加大拉伸。'))}
{side(row(F('19a', 'a 坐姿起始', '19'), F('19b', 'b 伸膝带来拉伸', '19')), box('坐着就能做', '网球放在大腿与椅面之间，屈膝开始、再伸膝。<b>不用手扶球，更省力</b>，适合<mark>伏案上班族</mark>白天随时做。'), rev=True)}
<table class="tbl"><tr><th>做法</th><th>怎么压</th><th>特点</th></tr>
<tr><td>仰卧（图 4.17）</td><td>手扶网球，慢慢伸膝</td><td>可<b>先外侧、后内侧</b>逐段推进</td></tr>
<tr><td>仰卧勾脚（图 4.18b）</td><td>同上，同时勾脚</td><td><mark>拉伸更强</mark></td></tr>
<tr><td>坐姿（图 4.19）</td><td>球压在椅面与大腿之间</td><td>不用手扶，<b>更省力</b>；约 30 秒换位</td></tr>
</table>''')

# ================= 三、腘绳肌抽筋 =================
page(2, '抽筋时，让股四头肌发力', '股四头肌收缩会抑制腘绳肌，腘绳肌就“抽”不起来', f'''
{row(F('20', '教患者用股四头肌等长收缩对抗抽筋'), F('21', '俯卧抽筋时：踝顶住复健师的手'))}
{two('<h3>怎么教</h3>' + steps(['手放在抽筋那条腿的踝部', '让对方<b>用力伸腿</b>顶住手，直到膝伸直', '学会后自己做：<mark>脚勾在重床下</mark>往上顶']),
     '<h3>俯卧时抽筋</h3>' + steps(['让对方屈膝、踝<b>顶住复健师的手</b>', '再把腿压回床面，复健师给轻微阻力']) +
     box('常见时机', '剧烈运动后；赛后俯卧推揉时；<b>长时间屈膝</b>不动。'))}''')

page(2, '孕期夜间抽筋：拉伸有帮助', '主动拉伸为主，推揉为辅', f'''
<div class="stats"><div><b>43</b><small>人</small><span>夜间下肢抽筋的孕妇</span></div><div><b>3</b><small>次/天</small><span>连续 4 周</span></div><div class="hot"><b>↓</b><small>强度</small><span>加做拉伸组抽筋明显减轻</span></div></div>
<p class="tight">两组都做勾脚、绷脚；一组<b>额外拉伸腘绳肌和比目鱼肌</b>，抽筋强度显著下降。作者建议把这些拉伸放进<mark>孕期课程</mark>，提前预防（2019 年研究）。</p>
{box('孕期要慢', '孕期松弛素让全身韧带更松：拉伸要<span class="red">慢、轻，不要在关节末端硬拉</span>。', 'warn')}
{two(box('推揉怎么用', '用<b>缓慢、深沉</b>的手法，目的是降低神经兴奋、放松肌肉。'),
     box('不用叩击', '叩击类手法有<b>兴奋</b>作用，<span class="red">抽筋时避免</span>。', 'warn'))}
{box('哪个更有用', '推揉让人舒服，但效果通常不如<mark>股四头肌等长收缩 + 主动或被动拉伸</mark>。图 4.9、4.10 的主动拉伸都可用来对抗抽筋。')}''')

# ================= 四、股四头肌紧张 =================
page(3, '推揉与扳机点：先处理腘绳肌', '运动后或受伤后，大腿前侧常觉得紧', f'''
{row(F('22a', 'a 前臂从髌骨上方向上滑', '22'), F('22b', 'b 抓握、挤压', '22'))}
{side(row(F('23zh', '股四头肌扳机点（白圈所示）', '23'), cls='v'),
      '<table class="tbl"><tr><th>肌肉</th><th>扳机点</th><th>牵涉痛</th></tr>'
      '<tr><td>股直肌</td><td>近髂前上棘</td><td>膝部</td></tr>'
      '<tr><td>股内侧肌</td><td>2 处</td><td>大腿内侧、膝部</td></tr>'
      '<tr><td>股外侧肌</td><td>上、中、下段</td><td>大腿外侧</td></tr>'
      '<tr><td>股中间肌</td><td>图中未标</td><td>大腿前外侧</td></tr></table>')}
{two(box('找股直肌', '让对方<b>等长伸膝、不带动髋</b>，股直肌收缩，即可触到。'),
     box('先后顺序', '股四头肌扳机点会被腘绳肌扳机点加重：<mark>不先处理腘绳肌，前侧可能难以缓解</mark>。'))}''')

page(3, '用肘施压，或自己压球', '肘部要有引导手，球不要在同一处停太久', f'''
{side(row(F('24', '用肘小心处理股四头肌'), cls='v'),
      steps(['膝下可垫枕', '抹油，<b>肘部施压</b>', '另一手引导肘部，<mark>缓慢滑向髋部</mark>']) +
      box('注意', '股四头肌粗壮，<b>没有引导手容易滑偏</b>；引导手<span class="red">不要碰到大腿内侧</span>。', 'warn'))}
{row(F('25', '俯卧压球，放松股四头肌扳机点'))}
{box('研究速递', '60 名髌股关节疼痛者，3 周<b>手法 + 运动</b>，一半人再加做扳机点针刺：两组都明显好转，<mark>加针刺没有带来额外收益</mark>（2017 年研究）。')}''')

page(3, '拉伸：被动与主动', '扳机点放松之后接着拉', f'''
{row(F('26a', 'a 被动拉伸', '26'), F('26b', 'b 膝下垫毛巾加强', '26'), F('28', '站立主动拉伸'))}
{row(F('27', '俯卧主动拉伸'))}
{two(box('垫毛巾', '没有拉伸感时，膝下垫小毛巾<mark>增加伸髋</mark>，更深地拉到股直肌。') +
     box('抓得到脚踝吗', '两种主动拉伸都要伸手到身后抓踝，需要<b>胸、肩前侧够柔韧</b>。'),
     box('站立要扶', '<span class="red">平衡差、髋膝踝不能负重者不适合</span>；可扶墙、扶桌，或改为侧卧。', 'warn'))}''')

page(3, '软组织松解：坐位与网球', '锁定强而宽，能针对外侧、深层的紧张', f'''
{row(F('29a', 'a 伸膝时肘部软侧锁定', '29'), F('29b', 'b 保持锁定，患者屈膝', '29'))}
{row(F('30a', 'a 网球放在大腿下，伸膝开始', '30'), F('30b', 'b 主动屈膝带来拉伸', '30'))}
{two(steps(['坐位，主动伸膝，锁定股四头肌近端，<b>压向髋部</b>', '患者屈膝，带来拉伸', '松开，往远端换点，<mark>由髋到膝</mark>']) +
     box('靠近膝盖要慢', '越往远端拉伸越强，<span class="red">髌骨受压越大</span>。', 'warn'),
     box('加强', '<b>骨盆往前压</b>（腰椎放平），两种姿势拉伸都更强。') +
     box('泡沫轴', '综述显示：滚股四头肌可增加髋、膝活动度，<mark>需坚持 4 周以上</mark>（2022 年）。'))}''')

# ================= 小结 =================
page(None, '这些事，别做', '本章四个问题的手法红线', f'''
<div class="redlines">
<div><b>拉伤急性期</b><p>深层推揉；任何拉伸</p></div>
<div><b>拉伤亚急性期</b><p>痛一减轻就加量；做被动拉伸</p></div>
<div><b>腘绳肌紧张</b><p>按压腘窝；不说明就在臀下锁定</p></div>
<div><b>坐压网球</b><p>同一处压太久（约 30 秒换位）</p></div>
<div><b>抽筋</b><p>用叩击手法；孕期拉到末端</p></div>
<div><b>股四头肌</b><p>没有引导手用肘；平衡差还站着拉</p></div>
</div>
{box('来源与说明', '整理自 简·约翰逊（Jane Johnson）《下肢软组织疗法》（人体运动出版社，2025）第 4 章。照片按原书图框裁切、未改动；图 4.4、4.23 的英文标注已原位换成中文。原书受版权保护，本卡片为读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体手法请在专业人员指导下进行。')}''')

EXTRA = '''
.cv-mid2{padding:28px 68px 0;display:flex;flex-direction:column;gap:16px}
.cv-main2{height:400px;background:#fff;border:1px solid var(--line);display:flex;align-items:center;justify-content:center;padding:10px}
.cv-main2 img{max-width:100%;max-height:100%}
.cv-row3{display:flex;gap:16px;height:220px}
.cv-row3 img{flex:1;min-width:0;height:100%;object-fit:cover;border:1px solid var(--line)}
.cv-toc-g.g2{grid-template-columns:repeat(2,1fr)}
'''
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cards.css')).read().replace('{FONTS}', FONTS) + EXTRA
total = len(CARDS)
html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, (cls, b) in enumerate(CARDS, 1):
    html += f'<section class="card {cls}">' + b.replace('{N}', f'{i:02d} / {total:02d}') + '</section>'
open(os.path.join(OUT, 'cards.html'), 'w').write(html + '</body></html>')
print('cards', total)
