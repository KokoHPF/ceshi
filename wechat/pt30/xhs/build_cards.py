#!/usr/bin/env python3
"""肌骨查体② 肩胛胸壁、肩锁与胸锁关节 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 4、6、8 章。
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


SECS = ['肩胛胸壁关节','肩胛肌力','肩锁关节','胸锁关节']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>②</em></span><span class="issue">肩胛与肩锁、胸锁</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 4、6、8 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no"><small>第</small>2<small>期</small></div></div>
  <div class="cv-topic">肩　·　肩胛胸壁、肩锁与胸锁关节</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('8_2')}"><img src="{b64('4_4')}"></div>
  <div class="cv-row3"><img src="{b64('4_5')}"><img src="{b64('4_3')}"><img src="{b64('6_3')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>肩胛的三角结构</div><div><b>02</b>肩胛运动障碍分型</div><div><b>03</b>辅助、回缩、滑动试验</div>
    <div><b>04</b>翼状肩胛与肌力</div><div><b>05</b>肩锁关节激发试验</div><div><b>06</b>胸锁关节</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、肩胛胸壁关节 =================
page(0, '肩胛：一个会动的三角形', '胸廓是稳定的底边，锁骨是前撑杆，肩胛周围肌肉拉着它沿“轨道”滑动', f'''
{side(row(F('8_1', '肩胛的三角结构'), cls='v w420'),
      box('三条边', '<b>内侧</b>：胸廓，稳定平台；<b>前侧</b>：锁骨，经肩锁、胸锁关节把肩胛撑在外侧；<b>后侧</b>：肩胛体和斜方肌、菱形肌、前锯肌，带肩胛沿<mark>肩胛轨道</mark>移动。') +
      box('三种转动', '上回旋/下回旋；内旋/外旋（绕内侧缘）；前倾/后倾（绕肩胛冈）。锁骨另外提供<b>耸肩</b>和绕胸廓的<b>前伸/后缩</b>。'))}
<div class="stats"><div class="hot"><b>2:1</b><span>主动外展时肱骨与肩胛的运动比例</span></div><div><b>30–50°</b><span>外展早期肩胛先向外移</span></div><div><b>≈65°</b><span>外展到顶，肩胛累计旋转</span></div></div>
{two(box('动力链里的一环', '力量从<b>地面—下肢—躯干</b>一节节传到手。肩胛是中转站，投掷时传过去的力比单靠上肢肌肉大得多。'),
     box('先看核心', '单腿站立、不给提示：抬起侧骨盆下沉（<b>Trendelenburg 征</b>），提示近端核心控制不足，肩的问题可能从这里开始。'))}''')

page(0, '肩胛运动障碍：从背后看', '肩胛的静止位置或运动模式异常，统称肩胛运动障碍（scapular dyskinesis）', f'''
{side(row(F('4_5', '肌力不足导致肩胛位置异常'), cls='v w420'),
      '<table class="tbl"><tr><th style="width:30%">Kibler 分型</th><th>静止站立时所见</th></tr>'
      '<tr><td>Ⅰ 型</td><td>肩胛<b>下内角</b>突出</td></tr>'
      '<tr><td>Ⅱ 型</td><td><b>整条内侧缘</b>突出</td></tr>'
      '<tr><td>Ⅲ 型</td><td>整个肩胛上移，<b>上内角</b>突出</td></tr></table>' +
      box('怎么看', '站在受检者<b>身后</b>，让对方主动抬臂、再放下；再做后缩、前伸、耸肩，两侧对比。'))}
{two(box('放下比抬起更有用', '肌力不足和轻度运动障碍，在手臂<mark>下落阶段</mark>更容易看出来。'),
     box('常见原因', '直接撞击伤；反复微损伤致肌力下降；反复牵拉致疲劳；肩周疼痛引起<b>肌肉抑制</b>。<b>前锯肌和下斜方肌</b>受影响早、也受影响多。'))}
{box('也会被别的问题带出来', '肩袖撕裂、盂肱关节不稳、肩锁关节损伤都可能打乱肩胛节律，查肩胛时要一起想到。')}''')

page(0, '肩胛辅助试验与回缩试验', '用手替肩胛“扶一把”，看症状和力量有没有变化', f'''
{row(F('8_2', '肩胛辅助试验'), F('8_3', 'Jobe 试验'), F('8_4', '肩胛回缩试验'))}
{two(box('肩胛辅助试验', '受检者主动外展时，检查者把肩胛<b>下内缘向上、向外推</b>，模拟前锯肌与下斜方肌的力偶。外展或前屈时的<b>撞击痛减轻</b>为阳性，提示这两块肌肉是后续训练重点。'),
     box('肩胛回缩试验', '先做 Jobe 试验：肩内旋、前屈 90°、在肩胛平面外展，对抗向下的压力。再由检查者用手掌和前臂<b>把肩胛内侧缘稳在后缩位</b>，重复一次。'))}
{two(box('力量恢复', '回缩试验<b>阳性</b>，提示肩袖完整。'), box('仍然无力、手臂掉下', '回缩试验<b>阴性</b>，提示肩袖全层撕裂。', 'warn'))}
<p class="note">后缩位给肩袖一个稳定的起点，单独测肩袖力量时，很多人在这个位置会显得更有力</p>''')

page(0, '外侧肩胛滑动试验', '把肩胛运动障碍量化，适合复查时对比', f'''
{row(F('8_5', '三个姿势下测量肩胛下角到脊柱的距离'))}
{steps(['双臂垂于体侧', '双手叉腰', '外展 90° 并极限内旋'])}
<div class="stats"><div class="hot"><b>1.5</b><span>厘米：任一姿势两侧差值超过即视为异常</span></div><div><b>3</b><span>个姿势逐一测量</span></div><div><b>1998</b><span>Kibler 等首次提出</span></div></div>
{two(box('量什么', '肩胛<b>下内角</b>到同一水平棘突的距离，患侧和健侧比较。'),
     box('等长夹肩', '让受检者把两侧肩胛<b>夹紧后缩</b>并保持。正常可坚持 15–20 秒无灼痛；<mark>不到 15 秒</mark>就出现灼痛，提示肩胛肌力不足。'))}''')

page(0, '翼状肩胛与假性翼状肩胛', '先在休息位看，再看动态和抗阻', f'''
{row(F('8_6', '墙壁俯卧撑：前锯肌无力时翼状更明显'))}
<table class="tbl"><tr><th style="width:22%"></th><th style="width:39%">前锯肌无力</th><th>斜方肌无力</th></tr>
<tr><td>常见原因</td><td>胸长神经麻痹（常见）</td><td>副神经麻痹（假性翼状）</td></tr>
<tr><td>休息位</td><td>肩胛<b>内移</b>，上内缘突出，肩峰下沉</td><td>肩下垂，肩胛<b>外移</b>，下角外旋</td></tr>
<tr><td>活动时</td><td>外展难过 120°，翼状随之加重</td><td>斜方肌萎缩，耸不了肩，前屈外展困难</td></tr></table>
{two(box('三种情况都要看', '翼状可在<b>静态、主动、抗阻</b>时出现：主动前屈看肩胛与胸壁的相对运动，墙壁俯卧撑看抗阻下的表现。'),
     box('别漏了邻近结构', '盂肱关节、肩锁关节、<b>颈椎</b>都要查，排除其他原因。'))}''')

# ================= 二、肩胛肌力 =================
page(1, '肩胛周围肌肉，逐块测', '每块肌肉都有固定的检查姿势和施力方向', f'''
<table class="tbl"><tr><th style="width:17%">肌肉</th><th style="width:43%">检查姿势与施力</th><th>无力时</th></tr>
<tr><td>前锯肌</td><td>仰卧，上肢向天花板前伸、肩胛外展；检查者压拳，把力沿手臂传到肩胛。易代偿，建议再<b>坐位</b>测</td><td>喙突处前倾，下角后翘并内旋</td></tr>
<tr><td>下斜方肌</td><td>俯卧，手臂沿下斜方肌纤维方向斜举过头；向床面压前臂</td><td>肩胛上移、前倾，喙突下沉</td></tr>
<tr><td>背阔肌</td><td>俯卧，肩内收、后伸、内旋；向外展、微屈方向压前臂</td><td>手臂贴近身体的动作受影响</td></tr>
<tr><td>菱形肌</td><td>俯卧，肩外展 90°、内旋；向床面压前臂。同姿势<b>外旋</b>可测中斜方肌</td><td>肩胛难以内收、上提</td></tr></table>
{two(box('读结果', '看力量，也看<b>肩胛在压力下怎么动</b>：下角是否翘起、喙突是否下沉。'),
     box('谁受影响多', '肩部疼痛、不稳、盂唇损伤时，<mark>前锯肌和下斜方肌</mark>受抑制更常见、出现更早。'))}''')

# ================= 三、肩锁关节 =================
page(2, '肩锁关节：一个很硬的连接', '锁骨像撑杆、像曲柄，把肩胛的转动传到中轴骨', f'''
{side(row(F('4_1', '肩锁关节失稳：肩峰相对锁骨下移'), cls='v w420'),
      box('锁骨的三个角色', '<b>撑杆</b>：保持长度和刚度；<b>曲柄</b>：近端转一点，远端转很大弧度；上肢与中轴骨<b>仅有</b>的骨性连接。') +
      box('韧带', '肩锁韧带（前、上、后）管<b>水平</b>稳定；喙锁韧带管<b>垂直</b>稳定。'))}
<div class="stats"><div class="hot"><b>35°</b><span>肩胛绕“螺旋轴”旋转</span></div><div><b>5° / 8°</b><span>肩锁关节自身上抬 / 旋转</span></div><div><b>3.5</b><span>毫米：外展时锁骨远端前后平移</span></div></div>
{box('为什么要查', '肩锁、喙锁韧带完整，肩胛和肱骨才能顺畅配合（<b>肩肱节律</b>）。韧带一断，肩胛就会出现运动障碍。')}
<p class="note">查体包括视诊、触诊、激发试验、观察运动和矫正手法五步，既找病变部位，也看它如何改变肩的运动</p>''')

page(2, '视诊与触诊', '双臂向下牵拉，畸形更明显', f'''
{row(F('6_1', '双臂向下牵拉'), F('6_2', '加大外旋'), F('6_4', '肿胀、锁骨外端突起'))}
{two(box('看', '与健侧对比：关节炎的<b>骨赘</b>突起；脱位时肩峰下移、内移，锁骨显得“翘起”；肌力失衡导致肩胛前伸。还要留意<b>肿胀、淤青</b>。'),
     box('摸', '从胸锁关节沿锁骨<b>全长</b>摸到肩锁关节；再摸肩峰、肩胛冈、喙突和喙锁韧带区。压力要落在<mark>关节间隙</mark>上，而不是骨面。'))}
{box('谁容易伤', '占肩部损伤的 <b>11–12%</b>，多见于 20–30 岁、从事对抗性运动的男性；常因跌倒时手或肘在<b>上肢内收位</b>着地。')}
{box('合并伤不少见', 'Ⅲ–Ⅴ 型肩锁关节脱位中，关节内损伤可达 <b>20%</b>，SLAP 损伤约 14%，还要查神经和血管。', 'warn')}''')

page(2, '三个激发试验', '手臂水平内收，让肩峰挤向锁骨', f'''
{row(F('4_2', 'a 内旋位抗阻 b 外旋位抗阻'))}
{row(F('4_3', '交叉内收试验'), F('4_4', 'Paxinos 试验'))}
<table class="tbl"><tr><th style="width:24%">试验</th><th style="width:46%">做法</th><th>阳性</th></tr>
<tr><td>主动挤压<br>（O'Brien）</td><td>前屈 90°、水平内收 10°、内旋，向下抗阻；再外旋重复</td><td>肩锁关节痛</td></tr>
<tr><td>交叉内收</td><td>被动把手臂横过胸前</td><td>肩锁关节痛</td></tr>
<tr><td>Paxinos</td><td>握住肩峰后方和锁骨中段，肩峰向前上、锁骨向下按压</td><td>按压时痛</td></tr></table>''')

page(2, '稳定性：水平还是垂直', '前后推看肩锁韧带，上下推看喙锁韧带', f'''
{side(row(F('6_3', '耸肩征阳性'), cls='v w420'),
      box('剪切试验', '抓住锁骨和肩峰，向几个方向推移：<b>前后</b>查肩锁韧带，<b>上下</b>查喙锁韧带；把肩峰挤向锁骨，可诱发关节炎疼痛。') +
      box('耸肩征', '让受检者外展到 90° 而<b>不耸肩</b>。做不到、整块肩胛跟着上抬，为阳性。'))}
<table class="tbl"><tr><th style="width:36%">Rockwood/ISAKOS</th><th>查体特点</th></tr>
<tr><td>Ⅰ、Ⅱ、ⅢA 低级别</td><td>以<b>水平方向</b>松弛为主</td></tr>
<tr><td>ⅢB、Ⅳ、Ⅴ 高级别</td><td><b>水平 + 垂直</b>都松；交叉内收时肩峰被拉到锁骨下内方</td></tr></table>
<div class="stats"><div class="hot"><b>97%</b><span>两个以上试验联合，特异度可达 95–97%</span></div><div><b>79%</b><span>单个试验敏感度仅 14–79%</span></div><div><b>92%</b><span>单个试验特异度 26–92%</span></div></div>''')

page(2, '把结果串起来', '病变部位 + 它对肩胛运动的影响', f'''
<table class="tbl"><tr><th style="width:22%">问题</th><th style="width:20%">视诊/触诊</th><th style="width:30%">激发试验</th><th>观察</th></tr>
<tr><td>关节炎</td><td>骨赘、压痛</td><td>主动挤压 +，交叉内收 +</td><td>活动减少，前屈痛</td></tr>
<tr><td>锁骨远端切除过多</td><td>骨缺损、痛</td><td>交叉内收 +，前后松弛 +</td><td>活动时痛</td></tr>
<tr><td>低级别脱位</td><td>锁骨突起、痛</td><td>前后松弛 +</td><td>肩胛前伸</td></tr>
<tr><td>高级别脱位</td><td>锁骨突起</td><td>前后、上下均松弛</td><td>肩胛前伸，上举受限</td></tr>
<tr><td>锁骨远端骨折</td><td>肿胀、骨面痛</td><td>交叉内收 +</td><td>活动减少</td></tr></table>
{two(box('矫正手法', '手法复位肩锁关节，或做<b>肩胛回缩试验</b>，看症状和肩肱节律能否改善，可提示干预方向。'),
     box('SICK 肩胛', '慢性Ⅲ型中近 70% 有肩胛运动障碍，约 60% 为 SICK 肩胛：<b>位置异常、下内缘翼状、喙突压痛、运动障碍</b>，功能更差。'))}
{box('时机', '急性期疼痛会掩盖肩胛问题，伤后 <b>10 天到 3 周</b>再评估；局部浸润麻醉后再看也是办法。', 'warn')}''')

page(2, '影像怎么配合', '垂直看双侧对比，水平看交叉内收位', f'''
{row(F('6_7', '双侧全景片（术后），可对比两侧喙锁间距'))}
{row(F('6_10', '改良 Y 位（交叉内收位）'), F('6_18', '双侧全景片看胸锁关节'))}
{two(box('垂直不稳', '双侧全景片测<b>喙锁间距</b>并左右对比，可靠性高。'),
     box('水平不稳', '动态问题，静态片不好看出：<b>交叉内收位</b>能显示锁骨骑跨；静态水平不稳（Ⅳ型）腋位更准。'))}''')

# ================= 四、胸锁关节 =================
page(3, '胸锁关节：少见，但别漏', '只占肩部损伤约 3%，后脱位可压迫纵隔', f'''
{row(F('6_16', 'a 极限外展外旋 b 后伸时向前复位 c 回到外展前屈再次脱位'))}
{box('后脱位：急症', '急性纵隔受压的早期表现：<b>吞咽困难、咳嗽或声音嘶哑、静脉淤血、窒息感</b>，可出现气胸甚至休克。', 'warn')}
{two(box('外伤', '锁骨或胸锁关节疼痛、畸形，可见<b>台阶样</b>改变。同时查肋骨、锁骨、肩锁关节，排除“<b>浮动锁骨</b>”等合并伤。严重不稳时肩前伸，或用健手托住患肢横在胸前。'),
     box('诱发试验', '交叉内收、<b>下压试验</b>（外展 90° 不耸肩，检查者向后推锁骨内端）、抗阻外展，或<b>胸锁关节激发试验</b>（外展 90°、屈肘 90°，后伸手臂把锁骨头向前推）。'))}''')

page(3, '不是外伤时，想想这些', '骨关节炎、类风湿、感染、无菌性坏死', f'''
{side(row(F('6_20', '磁共振：慢性后脱位，紧邻纵隔大血管'), cls='v w420'),
      box('骨关节炎', '肿胀、疼痛、活动时<b>摩擦感</b>，可摸到骨赘。') +
      box('类风湿关节炎', '常累及<b>多个关节</b>或双侧胸锁关节。') +
      box('单侧发病', '要排除血清阴性脊柱关节病：银屑病关节炎、反应性关节炎、强直性脊柱炎。'))}
{two(box('感染', '发热、寒战、夜间出汗，局部痛、肿；免疫力低下者更常见。'),
     box('无菌性坏死', '如 Friedrich 病：肿胀、摩擦感，主动活动受限。实验室检查有助于鉴别。'))}
{box('来源与说明', '整理自 Lane、Gobbi 等主编《肌骨体格检查的艺术》（Springer/ISAKOS，2023）第 4、6、8 章。图片为原书插图，仅裁切未改动。读书笔记，<b>仅供交流参考，如有侵权请联系删除</b>；具体检查请在专业人员指导下进行。')}''')

EXTRA = '''
.cv-no{font-size:170px}
.cv-title{white-space:nowrap}
.side>.frow.v.w300{width:300px}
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
