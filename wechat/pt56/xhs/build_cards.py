#!/usr/bin/env python3
"""成人肥胖反弹预防与长期体重维持管理专家共识（2026 版）要点解读 —— 图文卡片（1080×1440，手账涂鸦风）。
内容依据：中华糖尿病杂志, 2026, 18(11): 1020-1036。非原文转载。
标题字体：站酷快乐体（ZCOOL KuaiLe，SIL OFL 1.1）。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []
CITE = ('中华医学会糖尿病学分会肥胖与糖尿病学组. 成人肥胖反弹预防与长期体重维持管理专家共识（2026 版）. '
        '中华糖尿病杂志, 2026, 18(11): 1020-1036')
GR = {'1': '强推荐', '2': '弱推荐', 'A': '高质量', 'B': '中等质量', 'C': '低质量'}
INK, TOM, SUN, MINT, SKY, PINK = '#23201c', '#ff5a3c', '#ffc93c', '#2fbf95', '#4a7cff', '#ff9eb5'
ROUGH = '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="3.2"/></filter>'


def rec(no, html, g, col=TOM):
    return (f'<div class="rec"><div class="stamp" style="--c:{col}"><small>推荐</small>{no}</div><div class="rt"><p>{html}</p>'
            f'<span class="gd">{g} · {GR[g[0]]}<i>{GR[g[1]]}证据</i></span></div></div>')


def recs(*rs):
    return '<div class="recs">' + ''.join(rec(*r) for r in rs) + '</div>'


def note(label, html, col=SUN, rot=0, tape=True, cls=''):
    t = f'<i class="tape" style="--r:{-rot * 3 - 4}deg"></i>' if tape else ''
    return (f'<div class="note {cls}" style="--bg:{col};--rot:{rot}deg">{t}'
            f'{f"<h4>{label}</h4>" if label else ""}{html}</div>')


def cols(*cs, cls=''):
    return f'<div class="cols c{len(cs)} {cls}">' + ''.join(f'<div>{c}</div>' for c in cs) + '</div>'


def bubble(*items):
    return '<div class="bubs">' + ''.join(f'<div class="bub" style="--c:{c}"><b>{v}</b><span>{t}</span></div>' for v, t, c in items) + '</div>'


def page(no, sec, title, dek, inner, col=TOM):
    CARDS.append(('', f'''
<div class="top"><span class="chip" style="--c:{col}">{no}</span><span class="sec">{sec}</span><span class="pg">P.{{N}}</span></div>
<h1 class="h1">{title}</h1>{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer>{CITE} · 非原文转载，仅供交流参考，如有侵权请联系删除</footer>'''))


def svg(w, h, body, cls='dood'):
    return f'<svg viewBox="0 0 {w} {h}" class="{cls}"><defs>{ROUGH}</defs><g filter="url(#rough)">{body}</g></svg>'


# ============================ 01 封面 ============================
yoyo = svg(460, 620, f'''
<path d="M230 0 C226 80 236 160 230 250" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>
<circle cx="230" cy="350" r="112" fill="{TOM}" stroke="{INK}" stroke-width="7"/>
<circle cx="230" cy="350" r="70" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="14 12"/>
<circle cx="230" cy="350" r="20" fill="{SUN}" stroke="{INK}" stroke-width="5"/>
<path d="M60 250 q-22 60 0 120" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M40 230 q-34 80 0 160" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".5"/>
<path d="M400 250 q22 60 0 120" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M420 230 q34 80 0 160" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".5"/>
<text x="230" y="520" text-anchor="middle" font-family="K" font-size="44" fill="{INK}">↓ 减 ↑ 胖 ↓ 减 ↑ 胖</text>
<text x="230" y="590" text-anchor="middle" font-family="K" font-size="34" fill="{TOM}">“溜溜球效应”</text>''', 'yoyo')
diary = svg(460, 250, f'''
<line x1="20" y1="220" x2="450" y2="220" stroke="{INK}" stroke-width="3"/>
<polyline points="30,40 80,70 120,95 160,130 200,165 240,185 280,170 320,140 360,110 400,80 440,55" fill="none" stroke="{TOM}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="240" cy="185" r="10" fill="{SUN}" stroke="{INK}" stroke-width="4"/>
<text x="210" y="240" font-family="K" font-size="24" fill="{INK}">谷底</text>
<text x="290" y="40" font-family="K" font-size="30" fill="{TOM}">又弹回来了？！</text>''')
CARDS.append(('cover', f'''
<div class="cv-top"><span>共识解读</span><span>中华糖尿病杂志 · 2026 年 11 月</span></div>
<div class="cv-st"><b>20</b>条推荐</div>
<h1 class="cv-t">成人肥胖反弹预防<br>与长期体重维持<br>管理专家共识<br><small>（2026 版）</small><span class="cv-jd">解读</span></h1>
<p class="cv-sub">减下去不算赢，<mark>守得住</mark>才算数。<br>反弹怎么判、为什么会弹、<br>停药后怎么办，一次讲清楚。</p>
<div class="cv-yoyo">{yoyo}</div>
<div class="cv-diary"><i class="tape" style="--r:-6deg"></i><b>我的体重日记</b>{diary}</div>
<div class="cv-tags"><span style="--c:{SUN}">反弹判定</span><span style="--c:{MINT}">吃 · 动 · 称</span><span style="--c:{PINK}">药物维持</span><span style="--c:{SKY}">心理支持</span><span style="--c:{SUN}">分级随访</span></div>
<div class="cv-foot">{CITE} · 非原文转载，仅供交流参考，如有侵权请联系删除</div>'''))

# ============================ 02 背景 ============================
cyc = svg(900, 300, f'''
<path d="M40 70 C160 70 180 230 300 230 C420 230 420 70 540 70 C660 70 660 230 780 230" stroke="{TOM}" stroke-width="9" fill="none" stroke-linecap="round"/>
<path d="M780 230 l40 -20 M780 230 l30 34" stroke="{TOM}" stroke-width="9" stroke-linecap="round"/>
<text x="170" y="40" font-family="K" font-size="38" fill="{INK}">减重</text>
<text x="320" y="282" font-family="K" font-size="38" fill="{INK}">反弹</text>
<text x="490" y="40" font-family="K" font-size="38" fill="{INK}">再减重</text>
<text x="640" y="282" font-family="K" font-size="38" fill="{INK}">再反弹…</text>''')
page('00', '为什么需要这份共识', '减重容易，<br><mark>不反弹</mark>才是难题',
     '无论用哪种方式减重，停下来以后都面临较高的反弹风险',
     bubble(('56.9%', '我国成人超重 + 肥胖患病率（2023）', SUN),
            ('70.5%', '若无有效干预，2030 年的估计值', PINK),
            ('20', '个关键临床问题 → 20 条推荐', MINT))
     + cyc
     + cols(note('身体上', '血压、血脂、胰岛素抵抗回到原点，前期的心血管保护部分或全部丢失。', SUN, -1.2),
            note('心理上', '挫败感、自我否定、羞耻感，可能诱发焦虑抑郁，甚至放弃后续管理。', PINK, 1),
            note('脂肪里', '表观遗传留下“脂肪细胞记忆”，下一次更容易胖回去。', MINT, -0.8))
     + '<p class="hand">所以这份共识把目标从“短期掉秤”，改成了“<b>长期稳住 + 代谢持续获益</b>”。</p>')

# ============================ 03 反弹判定 ============================
def gauge(lab, segs):
    w = ''.join(f'<i style="flex:{f};background:{c}"><b>{t}</b></i>' for f, c, t in segs)
    return f'<div class="gz"><span>{lab}</span><div class="gbar">{w}</div></div>'


page('01', '推荐 1 · 什么才算“反弹”', '胖回来多少，<br>才算<mark>反弹</mark>？',
     '看的是“回升的体重占已减体重的比例”，不是某一天秤上的数字',
     note('先排除“假反弹”', '每天 <b>1~2 kg</b> 的波动多半是水分、糖原、肠道内容物，不算数。谷底体重取<b>连续 7 天内 3 次晨起空腹</b>的平均值。', SKY, -1, cls='lt')
     + '<div class="gauges"><p class="gtt">回升体重 ÷ 已减体重</p>'
     + gauge('药物', [(25, MINT, '&lt;25% 维持成功'), (25, SUN, '25%~50% 预警'), (50, TOM, '&gt;50% 显著反弹')])
     + gauge('生活方式', [(50, MINT, '&lt;50%'), (50, TOM, '&gt;50% 反弹')])
     + gauge('代谢术式', [(20, MINT, '&lt;20%'), (5, SUN, ''), (75, TOM, '&gt;25% 反弹（20%~25% 预警）')])
     + '</div>'
     + cols(note('药物', '停药后 2 年内看；“维持成功”还要求绝对回升 <b>&lt;3.0 kg</b>', SUN, 1),
            note('生活方式', '减重结束后 1~2 年内看', MINT, -1),
            note('代谢术式', '辅助指标：绝对增加 &gt;10 kg、BMI 较谷底 +5 kg/m²', PINK, 1.2))
     + recs((1, '把临床显著的体重回升和短期生理波动<b>分开</b>，建立分级、分场景的反弹定义。', '1B')))

# ============================ 04 时间规律 ============================
curve = svg(900, 330, f'''
<line x1="60" y1="280" x2="880" y2="280" stroke="{INK}" stroke-width="4"/>
<line x1="60" y1="20" x2="60" y2="280" stroke="{INK}" stroke-width="4"/>
<line x1="60" y1="60" x2="880" y2="60" stroke="{INK}" stroke-width="2" stroke-dasharray="10 10" opacity=".5"/>
<text x="870" y="50" text-anchor="end" font-family="K" font-size="28" fill="{INK}">基线体重</text>
<path d="M60 60 C140 60 170 230 260 240" stroke="{SKY}" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M260 240 C420 236 520 120 700 70 C760 60 820 60 880 60" stroke="{TOM}" stroke-width="8" fill="none" stroke-linecap="round"/>
<circle cx="260" cy="240" r="13" fill="{SUN}" stroke="{INK}" stroke-width="4"/>
<text x="250" y="318" text-anchor="middle" font-family="K" font-size="30" fill="{INK}">停药</text>
<text x="700" y="318" text-anchor="middle" font-family="K" font-size="30" fill="{TOM}">≈1.7 年回到原点</text>
<text x="75" y="262" font-family="K" font-size="28" fill="{SKY}">用药减重</text>
<text x="330" y="125" font-family="K" font-size="30" fill="{TOM}">每月约 +0.4 kg ↗</text>''')
page('02', '推荐 2 · 反弹爱在什么时候发生', '不同减法，<br>反弹的<mark>时间表</mark>不一样',
     '摸清高发窗口，随访才能卡在点上',
     curve
     + '<p class="src">示意曲线，依据共识引用的数学模型推算；为短期试验数据外推，存在不确定性。</p>'
     + '<div class="lanes">'
       f'<div style="--c:{MINT}"><b>生活方式</b><span>减重后 <em>1~2 年</em> 多发</span></div>'
       f'<div style="--c:{SKY}"><b>药物</b><span>停药后 <em>1 年内</em> 多发；约 75.3% 的减重效果逐渐丢失</span></div>'
       f'<div style="--c:{PINK}"><b>代谢术式</b><span>术后 <em>2~3 年</em> 是高峰</span></div></div>'
     + bubble(('5.15', 'kg · 司美格鲁肽停药后平均回升', TOM), ('3.06', 'kg · 艾塞那肽', SUN),
              ('1.66', 'kg · 奥利司他', MINT), ('1.50', 'kg · 利拉鲁肽', SKY))
     + recs((2, '按减重方式的反弹特点，制订<b>差异化</b>的长期随访监测计划。', '1A')))

# ============================ 05 多维影响 ============================
def bars(rows):
    return '<div class="hbs">' + ''.join(
        f'<div class="hb"><span>{a}</span><div><i style="width:{w}%;background:{c}"></i></div><b>{t}</b></div>' for a, w, t, c in rows) + '</div>'


page('03', '推荐 3 · 反弹不只是“胖回来”', '弹回来的，<br>还有<mark>血压和血糖</mark>',
     'SURMOUNT-4 事后分析：停用替尔泊肽 1 年内，82% 的人反弹 ≥25%',
     '<p class="gtt">反弹 ≥75% 的人 vs 维持良好的人</p>'
     + bars([('腰围', 74, '+14.7 cm', TOM), ('收缩压', 52, '+10.4 mmHg', TOM), ('非 HDL 胆固醇', 54, '+10.8%', SUN),
             ('糖化血红蛋白', 35, '+0.35%', SUN), ('空腹胰岛素', 100, '+26.3%', PINK)])
     + cols(note('体重“过山车”', '8.3 万人的回顾性研究：体重反复循环者，睡眠呼吸暂停、脂肪肝、2 型糖尿病风险增加近 <b>30%</b>，心衰风险增加超过 <b>50%</b>。', SUN, -1),
            note('别漏了暴食', '暴食障碍是术后反弹的独立危险因素，随访要常规看心理状态。', PINK, 1))
     + recs((3, '帮患者建立<b>长期疾病管理</b>理念：目标从短期掉秤转向长期稳住体重、持续改善代谢；常规监测心理状态，及早识别暴食障碍。', '1A')))

# ============================ 06 机制 ============================
mech = [('代谢“省电模式”', '减重后静息能量消耗的下降，比体重掉得还多；越省电，越饿', SUN, '⚡'),
        ('食欲信号变了', '饥饿素升高，PYY、GLP-1 下降：身体一直在喊“快吃”', PINK, '🍩'),
        ('脂肪细胞有记忆', '体积变小但数量基本不减；表观遗传留下“肥胖记忆”，再遇热量过剩，储脂更快', TOM, '🧠'),
        ('肠道微生物', '菌落组成随减重改变，基线特征可能影响减重轨迹（目前多为动物研究）', MINT, '🦠')]
page('04', '推荐 4 · 身体为什么要“弹回去”', '身体的<mark>四个小心机</mark>',
     '反弹不是意志力差，是身体在拼命保住原来的体重',
     '<div class="mech">' + ''.join(
         f'<div class="mc" style="--c:{c};--rot:{r}deg"><em>{e}</em><b>{a}</b><span>{b}</span></div>'
         for (a, b, c, e), r in zip(mech, [-1.5, 1.2, 1, -1])) + '</div>'
     + note('对照研究里的线索', '饮食减重 1 年后，基础和餐后饥饿素水平都偏高、餐后 GLP-1 没变化；而袖状胃切除、胃旁路后呈现的是“抑制食欲”的信号谱。', SKY, -0.6, cls='lt')
     + recs((4, '认识反弹的病理生理基础，维持期用个性化策略；在稳住效果的前提下，可以<b>循序渐进</b>地减。', '2C')))

# ============================ 07 风险评估 ============================
ck = lambda *xs: '<ul class="ck">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
page('05', '推荐 5 · 6 · 谁更容易反弹', '先给反弹风险<br>做个<mark>体检</mark>',
     '不同阶段查不同的东西，查完再定随访密度',
     cols(note('① 开始前', ck('家族史', '初始 BMI', '肥胖病程', '既往减重 / 反弹史'), SUN, -1),
          note('② 减重中', ck('减重速度（过快和远期反弹相关）', '骨骼肌量变化'), PINK, 1))
     + cols(note('③ 全程', ck('情绪调节，尤其情绪化进食', '进食行为与饮食结构', '自我调节能力', '社会支持'), MINT, 0.8),
            note('④ 环境', ck('居住环境、工作性质', '食物可获得性', '社会经济状况'), SKY, -0.8))
     + note('', 'FTO 基因 rs9939609 风险等位基因与反弹相关，但会被饮食、睡眠、进食节律改写。用肠促胰素类药物减重时，不配合抗阻和足量蛋白，容易连肌肉一起掉。', SUN, cls='lt', tape=False)
     + recs((5, '所有接受减重的患者，建立<b>动态</b>的反弹风险评估机制，按阶段完成上述评估。', '1B'),
            (6, '有条件的机构可探索多组学风险评估模型；高风险者加密随访、强化干预，突出<b>体力活动</b>这类可调控因素。', '2C')))

# ============================ 08 吃 ============================
plate = svg(380, 380, f'''
<circle cx="190" cy="190" r="170" fill="#fff" stroke="{INK}" stroke-width="7"/>
<circle cx="190" cy="190" r="130" fill="none" stroke="{INK}" stroke-width="3" opacity=".35"/>
<path d="M190 190 L190 20 A170 170 0 0 1 350 245 Z" fill="{MINT}" stroke="{INK}" stroke-width="5"/>
<path d="M190 190 L350 245 A170 170 0 0 1 100 335 Z" fill="{TOM}" stroke="{INK}" stroke-width="5"/>
<path d="M190 190 L100 335 A170 170 0 0 1 190 20 Z" fill="{SUN}" stroke="{INK}" stroke-width="5"/>
<text x="268" y="128" text-anchor="middle" font-family="K" font-size="34" fill="{INK}">蔬果</text>
<text x="236" y="278" text-anchor="middle" font-family="K" font-size="34" fill="#fff">优质蛋白</text>
<text x="112" y="186" text-anchor="middle" font-family="K" font-size="34" fill="{INK}">全谷物</text>''', 'plate')
page('06', '推荐 7 · 维持期怎么吃', '从“饿着减”<br>换成<mark>“吃着稳”</mark>',
     '极低能量饮食坚持不住，还容易诱发补偿性暴食；维持期的任务是重建能量平衡',
     cols(plate,
          bubble(('1.2~1.5', 'g/(kg·d) 蛋白质', TOM), ('25~30', 'g/d 膳食纤维', MINT), ('20%~25%', '蛋白质占全天能量', SUN)), cls='pl')
     + note('什么时候算进入“维持期”', '达到个体化目标后，体重<b>连续 1~3 个月不再下降</b>，且波动在 3% 以内。', SKY, -1)
     + cols(note('蛋白质加量前', 'eGFR ≥60、无大量白蛋白尿、无禁忌才考虑；慢性肾脏病早期也要营养科、肾内科联合评估。', PINK, 1),
            note('高风险场景', '聚餐、节假日提前定策略：先吃蔬菜和蛋白、定好份量、别空腹赴宴。', SUN, -1))
     + recs((7, '把减重期的医用能量限制膳食，平稳过渡为<b>长期吃得下去</b>的均衡膳食；条件允许时蛋白质 1.2~1.5 g/(kg·d)、膳食纤维 25~30 g/d。', '1B')),
     MINT)

# ============================ 09 动 ============================
page('07', '推荐 8 · 维持期怎么动', '每周 150 分钟？<br>维持期<mark>不够用</mark>',
     '常规推荐量挡不住减重后的反弹压力',
     '<div class="week">' + ''.join(f'<div><b>{d}</b><i style="height:{h}%"></i><span>{m}</span></div>' for d, h, m in
                                     [('一', 60, '40′'), ('二', 45, '30′'), ('三', 60, '40′+抗阻'), ('四', 45, '30′'),
                                      ('五', 60, '40′+抗阻'), ('六', 90, '60′'), ('日', 45, '30′')]) + '</div>'
     + '<p class="src">示例：一周约 270 min 中等强度有氧 + 2 次全身抗阻，可分散累积</p>'
     + bubble(('200~300', 'min/周 中等强度有氧', TOM), ('2~3', '次/周 全身抗阻', SKY), ('NEAT', '非运动性活动产热', MINT))
     + cols(note('悄悄掉线的 NEAT', '减重后交感活性下调，站立、走动这些“小动作”会不知不觉变少。<br>→ 站立办公、步行通勤、少坐多走。', MINT, -1),
            note('坚持的小技巧', '固定运动时间、找个搭子、选喜欢的项目、戴手环记录。', SUN, 1))
     + recs((8, '个性化、循序渐进；动之前先评估 BMI、关节、运动基础和合并症。每周 ≥200~300 min 中等强度有氧 + 2~3 次抗阻，并增加日常活动量。', '1A')),
     SKY)

# ============================ 10 称 ============================
cal = '<div class="cal">' + ''.join(
    f'<div class="{c}"><b>{d}</b>{"⚖️" if w else ""}{"📝" if f else ""}</div>'
    for d, w, f, c in [('一', 1, 1, ''), ('二', 1, 0, ''), ('三', 1, 1, ''), ('四', 1, 0, ''), ('五', 1, 1, ''), ('六', 1, 0, ''), ('日', 0, 0, 'off')]) + '</div>'
page('08', '推荐 9 · 自我监测', '称体重，贵在<br><mark>雷打不动</mark>',
     '和少反弹相关的，主要是称重这件事坚持得稳不稳，而不是天数凑够',
     cal
     + '<p class="src">⚖️ 称重 ≥6 天/周　📝 饮食记录 ≥3 天/周（个体化灵活掌握）</p>'
     + cols(note('标准化称重三件套', '<b>晨起空腹</b>、<b>同样着装</b>、<b>同一台秤</b>，数据才有可比性。', SUN, -1.2),
            note('别躲着秤', '体重回升时人容易焦虑、干脆不称。可这时候恰恰更需要数据。', PINK, 1))
     + note('', '饮食记录每周 5~6 天获益更明显。手机 App、手环帮着记，复诊时医护可以据此给个性化反馈。', MINT, cls='lt', tape=False)
     + cols(note('秤上的数怎么看', '单日起落 1~2 kg 多是水分，看<b>一周的平均走势</b>；连续几周往上走，才是该出手的信号。', SKY, 1),
            note('数据用起来', '高频数据可以搭一个“预警 → 干预”机制：一发现回升趋势，就提早启动强化干预。', SUN, -1))
     + recs((9, '维持期坚持规律自我监测：饮食记录每周 ≥3 天，体重每周 ≥6 天，测量条件标准化；鼓励用数字工具辅助。', '1B')),
     PINK)

# ============================ 11 药物 ============================
ladder = ''.join(f'<div style="--c:{c}"><em>{i}</em><b>{a}</b><span>{b}</span></div>' for i, (a, b, c) in enumerate([
    ('强化生活方式 + 认知行为疗法', '首选', MINT), ('联用肠促胰素类药物', '效果欠佳时', SUN), ('评估内镜或修正术式', '保守无效且符合指征', TOM)], 1))
page('09', '推荐 10 · 11 · 12 · 药物与术式', '药停了会弹，<br>那就<mark>别急着停</mark>',
     '肥胖是慢性、复发性疾病，减重药不该当短疗程用',
     recs((10, '达到目标体重后，可考虑<b>长期药物维持</b>，按体重、耐受性个体化调剂量；不得不中断的，恢复时重新评估起始剂量、重新滴定。', '1A', SKY))
     + note('维持剂量的例子', '替尔泊肽研究中，5 mg 每周 1 次作为维持剂量，仍能保住主要减重效果和代谢获益（STEP 4、SURMOUNT-4 均显示停药会回升）。', SKY, -1, cls='lt')
     + recs((11, '代谢术后：较术后谷底体重回升 <b>≥已减重量的 20%</b>，就是启动强化干预的警戒线，按阶梯升级。', '1B', PINK))
     + f'<div class="ladder">{ladder}</div>'
     + recs((12, '单靶点药物 3 个月减重 &lt;5% 或出现反弹，可考虑 <b>GLP-1/GIP 双受体激动剂</b>等。', '2B', SUN)),
     SKY)

# ============================ 12 不良反应 ============================
GI = [('🤢', '恶心 / 呕吐', '少量多餐、慢慢吃；姜、薄荷、苹果；餐后直立 ≥30 min', '多在 4~5 周出现、约 8 天缓解；无效就推迟加量，维持 2~4 周；出现脱水征象暂停用药', SUN),
      ('💧', '腹泻', '避开含山梨糖醇的无糖食品；补水和电解质；少点高纤维、乳制品、咖啡、酒', '每日 &gt;6 次或 &gt;5 天，伴发热、腹痛、血便 → 暂停并转消化科', SKY),
      ('🧱', '便秘', '主动喝水（饱腹感会让人忘了喝）；加纤维、多活动', '中位持续可达 47 天；剧烈腹痛、停止排气排便要警惕肠梗阻', MINT),
      ('🎈', '腹胀 / 反流', '少量多餐；避开咖啡、茶、巧克力、碳酸饮料、高脂食物；饭后别马上躺', '已有胃轻瘫者相对禁忌；呕血、黑便、吞咽疼痛 → 停药尽快就医', PINK)]
page('10', '推荐 13 · 不良反应', '胃肠闹脾气？<br>先调吃法，<mark>别硬扛</mark>',
     '胃肠反应是很常见、剂量相关、多发于加量期的不良反应，也是停药的主因之一',
     '<div class="gi">' + ''.join(
         f'<div style="--c:{c}"><em>{e}</em><b>{a}</b><p>{b}</p><small>⚠ {w}</small></div>' for e, a, b, w, c in GI) + '</div>'
     + note('用药前先排除', '活动性胰腺炎、MTC（髓样癌）、MEN2 患者不用；既往胆胰疾病、胃肠动力障碍、联用胰岛素或磺脲类、增殖期视网膜病变、CKD 3 期及以上要谨慎评估。', TOM, -0.8)
     + recs((13, '用药前讲清楚：<b>生活方式才是地基</b>，药物建在它上面；提前告知常见和少见不良反应；“<b>低剂量起始、缓慢递增</b>”。', '2B')),
     SUN)

# ============================ 13 心理 ============================
page('11', '推荐 14 · 15 · 16 · 心理支持', '“胖了一斤，<br>前功尽弃了”？<mark>不至于</mark>',
     '维持期常见两种心态：坚持累了的“依从性疲劳”，和盯着秤的“体重波动焦虑”',
     '<div class="chat"><div class="q">这周又胖了 1 斤，前面全白费了……</div>'
     '<div class="a">这是“全或无”思维。1 斤在正常波动里，看的是一个月的趋势 🙂</div></div>'
     + '<div class="psy">'
       f'<div style="--c:{SUN};--rot:-1deg"><b>CBT</b><small>认知行为疗法</small><p>识别“必须完美，否则失败”这类想法；提前演练高危场景的应对；识别暴食前兆，换成替代行为。</p></div>'
       f'<div style="--c:{PINK};--rot:1deg"><b>MI</b><small>动机式访谈</small><p>合作、接纳、唤起、同情。把健康目标和“自己在乎的事”连起来；每次 15~30 min，维持期每 3~6 个月 1~2 次。</p></div>'
       f'<div style="--c:{MINT};--rot:-0.6deg"><b>ACT</b><small>接受与承诺疗法</small><p>接纳不舒服的情绪，不被念头牵着走，按价值方向行动；适合情绪化进食、有反弹史的人。</p></div></div>'
     + recs((14, '针对依从性疲劳和体重波动焦虑，由受训医务人员或心理师实施 <b>CBT</b>；有情绪性进食或暴食障碍者，给专项 CBT。', '1B', SUN),
            (15, '长期随访中定期用<b>动机式访谈</b>，通过价值澄清强化内在动机。', '1B', PINK),
            (16, '把 <b>ACT</b> 纳入维持期心理支持，提高心理灵活性、减少情绪化进食。', '2B', MINT)),
     PINK)

# ============================ 14 团队 + 数字 ============================
team = ['内分泌科', '营养科', '运动医学', '减重代谢外科', '消化内科', '精神卫生', '中医科']
page('12', '推荐 17 · 19 · 谁来管、怎么管', '一个人坚持太难，<br>得有<mark>一支队伍</mark>',
     '专科轮岗容易让随访断档，个案管理师负责把线串起来',
     '<div class="team"><div class="hub">个案管理师<small>协调 · 预警 · 联动</small></div>'
     + ''.join(f'<span style="--i:{i}">{t}</span>' for i, t in enumerate(team)) + '</div>'
     + recs((17, '内分泌科牵头、<b>个案管理师</b>为协调核心，多学科提供全周期连续管理；减重后制订 ≥1 年的维持方案。', '1B', SKY))
     + '<div class="dig">' + ''.join(f'<div style="--c:{c}"><em>{e}</em><b>{a}</b></div>' for e, a, c in [
         ('📱', '经验证的 App 自我监测', SUN), ('🎥', '远程视频随访', PINK), ('⌚', '可穿戴数据接入记录', MINT), ('👥', '线上同伴小组', SKY)]) + '</div>'
     + recs((19, '数字健康作为传统随访的<b>补充</b>，构建“线上 + 线下”整合随访；线下面诊在建立信任、处理复杂问题上不可替代。', '1B', MINT)),
     MINT)

# ============================ 15 分级随访 ============================
RISK = [('高风险', '每月 1 次', TOM, ['药物：停药后 0~6 个月', '术式：术后 0~12 个月、24~36 个月', '生活方式：结束后 0~3 个月', '合并 ≥2 项代谢并发症，或多次反弹']),
        ('中风险', '每 2~3 个月 1 次', SUN, ['药物：停药后 6~12 个月，或单纯维持期', '术式：术后 12~24 个月、36~48 个月', '生活方式：结束后 3~12 个月', '1 项代谢并发症，或依从性一般']),
        ('低风险', '每 3~6 个月 1 次', MINT, ['药物：停药 &gt;12 个月且体重稳定', '术式：术后 &gt;48 个月', '生活方式：结束 &gt;12 个月', '无并发症、依从性好、无反弹史'])]
page('13', '推荐 18 · 分级随访（原文图 1 重绘）', '高风险每月见，<br><mark>低风险</mark>也别失联',
     '“就高不就低”：任一条符合高一级标准，就按高一级管理',
     '<div class="risk">' + ''.join(
         f'<div style="--c:{c}"><div class="rh"><b>{a}</b><span>{f}</span></div><ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul></div>'
         for a, f, c, xs in RISK) + '</div>'
     + cols(note('↑ 上调一级', '随访中体重反弹或合并症加重 → 上调并加密随访', TOM, -1),
            note('↓ 下调一级', '体重持续稳定满 12 个月 → 下调一级', MINT, 1))
     + recs((18, '按减重方式和健康损害程度分级随访；强化维持随访期 <b>≥12 个月</b>，之后转入终身年度或风险驱动随访（≥1 次/年），<b>不终止管理</b>。', '1B')),
     TOM)

# ============================ 16 七大模块 ============================
MOD = [('🫀', '代谢与心血管', '血糖、HbA1c、血脂、血压', TOM), ('🦠', '肠道健康', '排便频率、性状，发酵食物', MINT),
       ('🔥', '炎症水平', '超敏 C 反应蛋白等（有条件时）', SUN), ('😴', '睡眠状况', '时长、质量', SKY),
       ('💭', '心理情绪', 'PHQ-9、GAD-7', PINK), ('🏃', '运动体能', '有氧、抗阻次数与强度', SKY),
       ('🌿', '生活质量', '健康相关生活质量量表', MINT), ('📏', '人体测量', '体重、BMI、腰臀比、体脂率', SUN)]
page('14', '推荐 20 · 随访看什么', '复诊别只<br>上秤看<mark>一个数</mark>',
     '只盯体重，早期反弹和多系统问题都容易漏掉',
     '<div class="mods">' + ''.join(f'<div style="--c:{c}"><em>{e}</em><b>{a}</b><span>{b}</span></div>' for e, a, b, c in MOD) + '</div>'
     + note('饮食与食欲也要问', '每天膳食纤维够不够、每周吃几次深海鱼 / 坚果 / 浆果 / 橄榄油；饥饿感多强、暴饮暴食几次、对高糖高脂的渴望程度。', SUN, -0.8)
     + note('有条件再加', '内脏脂肪面积、骨密度（DXA 或生物电阻抗），评估去脂体重丢失和骨质疏松风险。', SKY, 0.8, cls='lt')
     + recs((20, '建立结构化多维评估：至少覆盖代谢与心血管、肠道、炎症、睡眠、心理、运动体能、生活质量<b>七大模块</b>，加上人体测量，不只看体重。', '1A')),
     SUN)

# ============================ 17 小抄 ============================
TIPS = [('判', '回升 &gt;已减体重的一半才算显著反弹；每天 1~2 kg 波动不算', SUN),
        ('防', '停药后 1 年、术后 2~3 年、生活方式结束后 1~2 年，是高发窗口', PINK),
        ('吃', '蛋白质 1.2~1.5 g/(kg·d)，膳食纤维 25~30 g/d，不靠饿', MINT),
        ('动', '每周 200~300 min 有氧 + 2~3 次抗阻，多站多走', SKY),
        ('称', '每周称 ≥6 天，晨起空腹、同衣同秤', SUN),
        ('药', '达标后可长期维持，别擅自停；不良反应先调吃法', PINK),
        ('心', 'CBT / 动机式访谈 / ACT，对付“全或无”和情绪化进食', MINT),
        ('随', '强化随访 ≥12 个月，之后每年至少 1 次，管理不终止', SKY)]
page('∞', '防反弹小抄', '八个字，<br>贴在冰箱上', '截图保存，复诊前对一对',
     '<div class="tips">' + ''.join(f'<div style="--c:{c};--rot:{r}deg"><b>{a}</b><span>{b}</span></div>'
                                  for (a, b, c), r in zip(TIPS, [-1.5, 1, 1.2, -0.8, -1, 1.4, 0.8, -1.2])) + '</div>'
     + bubble(('≥12', '个月 · 强化维持随访', TOM), ('≥6', '天/周 · 称重', SUN), ('200~300', 'min/周 · 有氧', MINT))
     + '<p class="hand big">减重是一场冲刺，<b>维持是一场马拉松</b>。</p>',
     TOM)

CSS = '''
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Regular.otf);font-weight:400}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Medium.otf);font-weight:500}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Bold.otf);font-weight:700}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Black.otf);font-weight:900}
@font-face{font-family:K;src:url(file://{FONTS}/ZCOOLKuaiLe-Regular.ttf)}
:root{--ink:#23201c;--tom:#ff5a3c;--sun:#ffc93c;--mint:#2fbf95;--sky:#4a7cff;--pink:#ff9eb5;--paper:#fbf6ea}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#999;font-family:S,sans-serif;color:var(--ink)}
.card{width:1080px;height:1440px;background-color:var(--paper);
 background-image:linear-gradient(rgba(74,124,255,.09) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(74,124,255,.09) 1.5px,transparent 1.5px);
 background-size:44px 44px;background-position:-2px -2px;
 display:flex;flex-direction:column;overflow:hidden;position:relative;font-size:calc(27px*var(--fs,1));line-height:1.55;--fs:1}
.top{display:flex;align-items:center;gap:16px;margin:46px 64px 0;flex:none}
.chip{font-family:K;font-size:34px;line-height:1;background:var(--c);color:var(--ink);border:3.5px solid var(--ink);border-radius:50%;width:76px;height:76px;display:flex;align-items:center;justify-content:center;transform:rotate(-8deg);box-shadow:4px 4px 0 var(--ink)}
.sec{font-weight:700;font-size:23px;letter-spacing:1px;border-bottom:4px solid var(--ink);padding-bottom:2px}
.pg{margin-left:auto;font-family:K;font-size:30px;color:#9a8f7e}
.h1{margin:22px 64px 0;font-family:K;font-weight:400;font-size:74px;line-height:1.18;flex:none}
mark{background:none;position:relative;color:inherit;z-index:0;white-space:nowrap}
mark::before{content:"";position:absolute;left:-6px;right:-6px;bottom:4%;height:44%;background:var(--sun);z-index:-1;transform:rotate(-1.5deg);border-radius:4px 10px 6px 12px}
.dek{margin:14px 64px 0;font-size:27px;color:#5b5348;line-height:1.5;flex:none}
main{flex:1;display:flex;flex-direction:column;gap:18px;padding:26px 64px 0;min-height:0}
footer{font-size:14.5px;color:#8b8172;margin:12px 64px 26px;border-top:2.5px dashed #b9ae9b;padding-top:9px;line-height:1.45;flex:none}
.src{font-size:.66em;color:#8b8172;margin-top:-10px}
.hand{font-family:K;font-size:1.25em;line-height:1.5}.hand b{font-weight:400;color:var(--tom)}
.hand.big{font-size:1.6em;text-align:center}
/* rec */
.recs{display:flex;flex-direction:column;gap:12px}
.rec{display:grid;grid-template-columns:96px 1fr;gap:18px;align-items:start;background:#fff;border:3px solid var(--ink);border-radius:18px;padding:14px 20px 14px 14px;box-shadow:5px 5px 0 var(--ink)}
.stamp{width:84px;height:84px;border-radius:50%;background:var(--c);border:3px solid var(--ink);display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:K;font-size:40px;line-height:.95;transform:rotate(-6deg)}
.stamp small{font-family:S;font-size:14px;font-weight:700;letter-spacing:1px;margin-bottom:2px}
.rt p{line-height:1.5}
.rt b{background:linear-gradient(transparent 60%,rgba(255,201,60,.7) 60%)}
.gd{display:inline-block;margin-top:6px;font-size:.66em;font-weight:900;border:2.5px solid var(--ink);border-radius:20px;padding:0 12px;background:var(--paper)}
.gd i{font-style:normal;font-weight:400;margin-left:8px;color:#6b6152}
/* notes */
.note{position:relative;background:var(--bg);border:3px solid var(--ink);border-radius:6px 16px 8px 14px;padding:16px 18px 14px;transform:rotate(var(--rot));font-size:.9em;line-height:1.5}
.note h4{font-family:K;font-weight:400;font-size:1.3em;line-height:1.2;margin-bottom:6px}
.note b{background:rgba(255,255,255,.6);padding:0 3px}
.note.lt{background:#fff;font-size:.82em}
.tape{position:absolute;top:-16px;left:50%;width:110px;height:30px;margin-left:-55px;background:repeating-linear-gradient(45deg,rgba(255,255,255,.55) 0 8px,rgba(255,255,255,.25) 8px 16px),rgba(74,124,255,.35);transform:rotate(var(--r));border-left:2px dashed rgba(0,0,0,.08);border-right:2px dashed rgba(0,0,0,.08)}
.cols{display:grid;gap:22px}.cols.c2{grid-template-columns:1fr 1fr}.cols.c3{grid-template-columns:1fr 1fr 1fr}
.cols>div{display:flex;flex-direction:column}.cols>div>.note{flex:1}
.cols.pl{grid-template-columns:380px 1fr;align-items:center}
/* bubbles */
.bubs{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:14px}
.bub{background:var(--c);border:3px solid var(--ink);border-radius:50% 46% 52% 44%/44% 52% 46% 54%;padding:20px 12px 18px;text-align:center}
.bub b{display:block;font-family:K;font-weight:400;font-size:2.1em;line-height:1}
.bub span{display:block;font-size:.66em;line-height:1.35;margin-top:6px}
.cols.pl .bubs{grid-auto-flow:row}
.cols.pl .bub{border-radius:40px;padding:12px 18px;display:flex;align-items:center;gap:16px;text-align:left}
.cols.pl .bub b{font-size:1.8em;flex:none}.cols.pl .bub span{margin:0;font-size:.8em}
/* svgs */
.dood{width:100%;height:auto;overflow:visible}
.plate{width:380px;height:380px}
/* gauges */
.gauges{background:#fff;border:3px solid var(--ink);border-radius:18px;padding:16px 22px;display:flex;flex-direction:column;gap:12px}
.gtt{font-family:K;font-size:1.2em}
.gz{display:grid;grid-template-columns:130px 1fr;gap:14px;align-items:center}
.gz>span{font-weight:900}
.gbar{display:flex;height:50px;border:3px solid var(--ink);border-radius:26px;overflow:hidden}
.gbar i{display:flex;align-items:center;justify-content:center;font-style:normal;border-right:2.5px solid var(--ink)}
.gbar i:last-child{border-right:0}
.gbar b{font-size:.68em;white-space:nowrap}
/* lanes */
.lanes{display:flex;flex-direction:column;gap:10px}
.lanes div{display:grid;grid-template-columns:170px 1fr;gap:16px;align-items:center;background:#fff;border:3px solid var(--ink);border-left:18px solid var(--c);border-radius:10px;padding:10px 16px;font-size:.88em;line-height:1.45}
.lanes b{font-family:K;font-weight:400;font-size:1.3em}
.lanes em{font-style:normal;font-weight:900;background:var(--c);padding:0 6px;border-radius:4px}
/* hbars */
.hbs{display:flex;flex-direction:column;gap:12px;background:#fff;border:3px solid var(--ink);border-radius:18px;padding:16px 22px}
.hb{display:grid;grid-template-columns:200px 1fr 170px;gap:14px;align-items:center}
.hb span{font-weight:700}
.hb div{height:34px;border:2.5px solid var(--ink);border-radius:18px;overflow:hidden;background:var(--paper)}
.hb i{display:block;height:100%;border-right:2.5px solid var(--ink)}
.hb b{font-family:K;font-weight:400;font-size:1.25em;white-space:nowrap}
/* mech */
.mech{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.mc{background:var(--c);border:3px solid var(--ink);border-radius:20px;padding:18px 20px;transform:rotate(var(--rot));box-shadow:5px 5px 0 var(--ink)}
.mc em{font-style:normal;font-size:1.6em;display:block;line-height:1.1}
.mc b{display:block;font-family:K;font-weight:400;font-size:1.35em;margin:6px 0 4px;line-height:1.2}
.mc span{font-size:.84em;line-height:1.45;display:block}
/* checklist */
.ck{list-style:none;display:flex;flex-direction:column;gap:4px}
.ck li{padding-left:36px;position:relative;line-height:1.4}
.ck li::before{content:"✓";position:absolute;left:0;top:-2px;width:26px;height:26px;border:2.5px solid var(--ink);border-radius:6px;background:#fff;font-weight:900;font-size:20px;line-height:22px;text-align:center;color:var(--tom)}
/* week / cal */
.week{display:grid;grid-template-columns:repeat(7,1fr);gap:12px;align-items:end;height:min(var(--fh,260px),300px);background:#fff;border:3px solid var(--ink);border-radius:18px;padding:14px 16px 10px}
.week div{display:flex;flex-direction:column;align-items:center;height:100%;justify-content:flex-end;gap:6px}
.week i{width:70%;background:var(--sky);border:2.5px solid var(--ink);border-radius:10px 10px 4px 4px}
.week b{font-family:K;font-weight:400;order:3}.week span{font-size:.62em;white-space:nowrap;order:1}
.week div:nth-child(3) i,.week div:nth-child(5) i{background:var(--tom)}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:10px}
.cal div{background:#fff;border:3px solid var(--ink);border-radius:14px;height:min(var(--fh,150px),180px);display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:1.6em;gap:4px}
.cal b{font-family:K;font-weight:400;font-size:.8em}
.cal .off{background:repeating-linear-gradient(-45deg,#fff 0 10px,#f0e9da 10px 20px)}
/* ladder */
.ladder{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;align-items:end}
.ladder div{background:var(--c);border:3px solid var(--ink);border-radius:14px;padding:12px 14px;position:relative}
.ladder div:nth-child(1){min-height:150px}.ladder div:nth-child(2){min-height:190px}.ladder div:nth-child(3){min-height:230px}
.ladder em{font-style:normal;font-family:K;font-size:2em;line-height:1;display:block}
.ladder b{display:block;font-size:.9em;line-height:1.35;margin-top:4px}
.ladder span{font-size:.7em;display:block;margin-top:4px}
/* GI */
.gi{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.gi div{background:#fff;border:3px solid var(--ink);border-top:14px solid var(--c);border-radius:14px;padding:12px 16px}
.gi em{font-style:normal;font-size:1.4em;margin-right:8px}
.gi b{font-family:K;font-weight:400;font-size:1.3em}
.gi p{font-size:.82em;line-height:1.45;margin-top:4px}
.gi small{display:block;font-size:.7em;color:#6b6152;margin-top:6px;line-height:1.4;border-top:2px dashed #d9cfbd;padding-top:6px}
/* chat */
.chat{display:flex;flex-direction:column;gap:12px}
.chat div{max-width:80%;border:3px solid var(--ink);border-radius:26px;padding:12px 22px;font-family:K;font-size:1.15em;line-height:1.4}
.chat .q{background:#fff;border-bottom-left-radius:4px}
.chat .a{background:var(--mint);align-self:flex-end;border-bottom-right-radius:4px}
.psy{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px}
.psy div{background:var(--c);border:3px solid var(--ink);border-radius:16px;padding:14px 16px;transform:rotate(var(--rot))}
.psy b{font-family:K;font-weight:400;font-size:1.8em;line-height:1}
.psy small{display:block;font-size:.66em;font-weight:700;margin:2px 0 6px}
.psy p{font-size:.76em;line-height:1.45}
/* team */
.team{position:relative;height:min(var(--fh,300px),330px);background:#fff;border:3px solid var(--ink);border-radius:20px}
.team .hub{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(-3deg);background:var(--sun);border:3.5px solid var(--ink);border-radius:50%;width:290px;height:160px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:K;font-size:1.25em;box-shadow:5px 5px 0 var(--ink)}
.team .hub small{font-family:S;font-size:.55em;font-weight:700}
.team span{position:absolute;left:calc(50% + 40% * cos(var(--i) * 51.4deg - 90deg));top:calc(50% + 38% * sin(var(--i) * 51.4deg - 90deg));transform:translate(-50%,-50%);background:var(--paper);border:2.5px solid var(--ink);border-radius:20px;padding:2px 14px;font-weight:700;font-size:.8em;white-space:nowrap}
.dig{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.dig div{background:var(--c);border:3px solid var(--ink);border-radius:14px;padding:10px 12px;text-align:center}
.dig em{font-style:normal;font-size:1.5em;display:block}.dig b{font-size:.74em;line-height:1.3;display:block}
/* risk */
.risk{display:flex;flex-direction:column;gap:12px}
.risk>div{background:#fff;border:3px solid var(--ink);border-radius:16px;overflow:hidden;display:grid;grid-template-columns:230px 1fr}
.rh{background:var(--c);border-right:3px solid var(--ink);padding:12px 16px;display:flex;flex-direction:column;justify-content:center}
.rh b{font-family:K;font-weight:400;font-size:1.5em;line-height:1.1}.rh span{font-weight:900;font-size:.86em}
.risk ul{list-style:none;padding:10px 16px;font-size:.8em;line-height:1.45}
.risk li::before{content:"· ";font-weight:900}
/* mods */
.mods{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.mods div{background:#fff;border:3px solid var(--ink);border-radius:16px;padding:12px 12px 10px;border-bottom:10px solid var(--c)}
.mods em{font-style:normal;font-size:1.5em;display:block;line-height:1.1}
.mods b{display:block;font-family:K;font-weight:400;font-size:1.05em;line-height:1.25;margin-top:4px}
.mods span{font-size:.66em;color:#6b6152;line-height:1.35;display:block;margin-top:2px}
/* tips */
.tips{display:grid;grid-template-columns:1fr 1fr;gap:18px 22px}
.tips div{background:var(--c);border:3px solid var(--ink);border-radius:8px 18px 10px 16px;padding:14px 16px;display:grid;grid-template-columns:70px 1fr;gap:12px;align-items:center;transform:rotate(var(--rot));box-shadow:4px 4px 0 var(--ink)}
.tips b{font-family:K;font-weight:400;font-size:2.4em;line-height:1;background:#fff;border:3px solid var(--ink);border-radius:50%;width:70px;height:70px;display:flex;align-items:center;justify-content:center}
.tips span{font-size:.84em;line-height:1.4}
/* cover */
.cover{padding:0}
.cv-top{display:flex;justify-content:space-between;margin:46px 64px 0;font-weight:700;font-size:22px;border-bottom:4px solid var(--ink);padding-bottom:10px}
.cv-st{position:absolute;right:70px;top:130px;width:190px;height:190px;border-radius:50%;background:var(--tom);border:4px solid var(--ink);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:900;font-size:28px;transform:rotate(12deg);box-shadow:6px 6px 0 var(--ink)}
.cv-st b{font-family:K;font-weight:400;font-size:96px;line-height:.9}
.cv-t{margin:44px 64px 0;font-family:K;font-weight:400;font-size:88px;line-height:1.16;position:relative}
.cv-t small{font-size:.6em}
.cv-jd{display:inline-block;margin-left:18px;background:var(--sun);border:4px solid var(--ink);border-radius:14px;padding:0 22px;font-size:.66em;transform:rotate(-5deg);box-shadow:5px 5px 0 var(--ink);vertical-align:10px}
.cv-sub{margin:34px 64px 0;font-size:33px;line-height:1.55;font-weight:500;max-width:560px}
.cv-yoyo{position:absolute;right:40px;top:600px;width:400px}
.cv-diary{position:absolute;left:64px;top:820px;width:500px;background:#fff;border:3.5px solid var(--ink);border-radius:8px 18px 10px 16px;padding:22px 22px 14px;transform:rotate(-2.5deg);box-shadow:6px 6px 0 var(--ink)}
.cv-diary b{font-family:K;font-weight:400;font-size:34px;display:block;margin-bottom:6px}
.yoyo{width:100%;height:auto;overflow:visible}
.cv-tags{position:absolute;left:64px;right:64px;bottom:104px;display:flex;flex-wrap:wrap;gap:14px}
.cv-tags span{background:var(--c);border:3px solid var(--ink);border-radius:30px;padding:6px 22px;font-weight:900;font-size:24px}
.cv-foot{position:absolute;left:64px;right:64px;bottom:26px;font-size:14.5px;color:#8b8172;line-height:1.45;border-top:2.5px dashed #b9ae9b;padding-top:9px}
'''.replace('{FONTS}', FONTS)
total = len(CARDS)
html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, (cls, b) in enumerate(CARDS, 1):
    html += f'<section class="card {cls}">' + b.replace('{N}', f'{i:02d}') + '</section>'
open(os.path.join(OUT, 'cards.html'), 'w').write(html + '</body></html>')
print('cards', total)
