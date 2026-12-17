#!/usr/bin/env python3
"""2026 中国痛风诊治指南 要点速览 —— 图文卡片（1080×1440，简洁留白风格）。
内容整理自《中国痛风诊治指南（2026）》，中华内科杂志，2026，65(12)：1317-1345。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []


def img(n):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(WORK, n + '.jpg'), 'rb').read()).decode()


def photo(n, cap, credit, h=360):
    return f'<figure class="ph" style="height:{h}px"><img src="{img(n)}"><figcaption>{cap}<i>{credit}</i></figcaption></figure>'


def rec(no, grade, html):
    g = ''.join(f'<em class="g{x.strip()[0] if x.strip()[0] in "12" else "e"}">{x.strip()}</em>' for x in grade.split('/'))
    return f'<div class="tile rec"><div class="rh"><span>推荐意见 {no}</span>{g}</div><p>{html}</p></div>'


def tile(label, html, cls=''):
    return f'<div class="tile {cls}">{f"<h3>{label}</h3>" if label else ""}{html}</div>'


def nums(*items):
    return '<div class="nums">' + ''.join(f'<div class="tile n"><b>{v}</b><span>{u}</span><p>{t}</p></div>' for v, u, t in items) + '</div>'


def grid(*cols):
    return f'<div class="grid c{len(cols)}">' + ''.join(cols) + '</div>'


def flow(items):
    return '<div class="flow">' + '<i>›</i>'.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in items) + '</div>'


SECS = ['背景', '诊断与评估', '急性发作期', '降尿酸', '特殊情况', '长期管理', '总结']


def page(si, title, dek, inner):
    CARDS.append(('', f'''
<header class="top"><span class="brand"><s></s>痛风指南 2026 · 解读</span><span class="pg">{{N}}</span></header>
<div class="eye">{SECS[si]}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer>解读依据：中国痛风诊治指南（2026）. 中华内科杂志, 2026, 65(12): 1317-1345 · 非原文转载，仅供交流参考，如有侵权请联系删除</footer>'''))


# ================= 封面（多版本，COVER 环境变量选择）=================
FOOT = '<div class="cv-foot">指南解读 · 内容依据《中国痛风诊治指南（2026）》，中华内科杂志 2026;65(12):1317-1345 · 非原文转载，仅供交流参考，如有侵权请联系删除</div>'
QS = ['如何诊断', '如何评估', '原则与目标', '急性发作', '降尿酸', '预防发作', '难治性痛风', '痛风石', '随访', '生活方式', '合并症']
SVG_JOINT = '''<svg viewBox="0 0 900 520" width="900" height="520" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="bn" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fbfbfd"/><stop offset="1" stop-color="#e4e4e9"/></linearGradient>
<radialGradient id="inf" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff453a" stop-opacity=".45"/><stop offset="1" stop-color="#ff453a" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="450" cy="262" rx="300" ry="200" fill="url(#inf)"/>
<path d="M40 190 H330 Q395 190 405 262 Q395 334 330 334 H40 Z" fill="url(#bn)" stroke="#c7c7cc" stroke-width="3"/>
<path d="M860 200 H560 Q500 205 492 262 Q500 319 560 324 H860 Z" fill="url(#bn)" stroke="#c7c7cc" stroke-width="3"/>
<path d="M405 262 Q395 190 330 186 M405 262 Q395 334 330 338" fill="none" stroke="#ff9f0a" stroke-width="6" stroke-linecap="round"/>
<g stroke="#ff375f" stroke-width="5" stroke-linecap="round">
<line x1="425" y1="215" x2="455" y2="240"/><line x1="440" y1="285" x2="478" y2="270"/><line x1="420" y1="250" x2="430" y2="300"/>
<line x1="462" y1="215" x2="470" y2="250"/><line x1="452" y1="300" x2="480" y2="322"/><line x1="470" y1="282" x2="486" y2="246"/>
<line x1="436" y1="322" x2="460" y2="310"/><line x1="444" y1="200" x2="476" y2="206"/></g>
<g font-family="S" font-size="26" fill="#1d1d1f" font-weight="700">
<line x1="470" y1="210" x2="610" y2="110" stroke="#1d1d1f" stroke-width="2"/><text x="618" y="104">尿酸盐（MSU）晶体</text>
<line x1="350" y1="340" x2="250" y2="440" stroke="#1d1d1f" stroke-width="2"/><text x="60" y="470">软骨表面沉积 · 超声“双轨征”</text>
<text x="70" y="270" font-size="24" fill="#6e6e73" font-weight="500">跖骨头</text><text x="720" y="270" font-size="24" fill="#6e6e73" font-weight="500">近节趾骨</text></g>
</svg>'''

COVERS = {
'A': ('cover cvA', f'''
<div class="cv-top"><span>中华内科杂志 · 2026 年第 65 卷第 12 期</span><span>指南解读</span></div>
<div class="cv-kicker">新版指南解读 · 11 个临床问题</div>
<div class="cv-title">《中国痛风<br>诊治指南》<span>2026 · 解读</span></div>
<p class="cv-sub">诊断、急性发作、降尿酸、长期管理，<b>一套速查卡看懂</b>。</p>
<div class="cv-hero">
 <div><b>&lt;360</b><i>μmol/L</i><span>所有人血尿酸<br>持续达标</span></div>
 <div><b>&lt;300</b><i>μmol/L</i><span>有痛风石<br>直到消退</span></div>
 <div><b>≥2</b><i>次/年</i><span>发作即启动<br>降尿酸</span></div>
</div>
<div class="cv-chips">{''.join(f'<span>{q}</span>' for q in QS)}</div>
{FOOT}'''),
'B': ('cover cvB', f'''
<div class="cv-top"><span>中华内科杂志 · 2026 年第 65 卷第 12 期</span><span>指南解读</span></div>
<div class="cv-kicker">新版指南解读 · 11 个临床问题</div>
<div class="cv-title">《中国痛风<br>诊治指南》<span>2026 · 解读</span></div>
<p class="cv-sub">从诊断到长期管理，<b>一套看懂</b>。</p>
<div class="cv-img"><img src="{img('hand')}"><div class="cv-cap"><b>这是痛风石</b>尿酸盐晶体在皮下沉积形成的结节。<br>血尿酸长期不达标，晶体就会越积越多。<i>ex_magician / Flickr · CC BY 2.0</i></div></div>
<div class="cv-chips">{''.join(f'<span>{q}</span>' for q in QS)}</div>
{FOOT}'''),
'C': ('cover cvC', f'''
<div class="cv-top"><span>中华内科杂志 · 2026 年第 65 卷第 12 期</span><span>指南解读</span></div>
<div class="cv-title">《中国痛风<br>诊治指南》<span>2026 · 解读</span></div>
<p class="cv-sub">11 个临床问题，<b>每一问都有推荐等级</b>。</p>
<div class="cv-grid">{''.join(f'<div><b>Q{i+1:02d}</b><span>{q}</span></div>' for i, q in enumerate(QS))}<div class="all"><b>18</b><span>张速查卡</span></div></div>
{FOOT}'''),
'D': ('cover cvD', f'''
<div class="cv-top"><span>中华内科杂志 · 2026 年第 65 卷第 12 期</span><span>指南解读</span></div>
<div class="cv-kicker">新版指南解读 · 11 个临床问题</div>
<div class="cv-title">《中国痛风<br>诊治指南》<span>2026 · 解读</span></div>
<div class="cv-ill">{SVG_JOINT}<p>痛风的本质：<b>尿酸盐晶体</b> 在关节内沉积，诱发炎症。<br>好发于 <b>第一跖趾关节</b>（大脚趾根部）。</p></div>
{FOOT}'''),
}

FIGS = {
 'gillray': ('gillray', '<b>《痛风的降临》</b>　19 世纪英国讽刺画：大鱼大肉、美酒当前，魔鬼用火钳夹住了他的脚。<i>Wellcome Collection · CC BY 4.0</i>', '50% 70%'),
 'foot': ('w_foot', '<b>《痛风》</b>　1835 年英国版画：肿胀的脚上趴着一只魔鬼，獠牙咬进大脚趾根部——痛风好发的跖趾关节。<i>Wellcome Collection · 公有领域</i>', '50% 45%'),
 'joint': ('w_joint', '<b>痛风关节病变图谱</b>　19 世纪意大利彩色解剖版画，描绘尿酸盐沉积对关节软骨和骨的破坏。<i>Wellcome Collection · 公有领域</i>', '50% 30%'),
 'garrod': ('w_garrod', '<b>加罗德发现尿酸</b>　19 世纪中叶，英国医学家 A. B. Garrod 证实痛风与血中尿酸升高有关。<i>Wellcome Collection · 公有领域</i>', '50% 40%'),
 'duo_hand': ((('r_toe', '急性发作', '50% 35%'), ('r_hand', '痛风石', '50% 50%')), '<b>真实病例</b>　左：大脚趾根部突然又红又胀，局部发亮，是典型的急性痛风发作；右：长期高尿酸，手指关节周围长出多个痛风石。<i>左 Medicine 2024;103:e38137 · 右 Pan Afr Med J 2015;22:132 · CC BY</i>', ''),
 'duo_feet': ((('r_toe', '急性发作', '50% 35%'), ('r_feet', '痛风石', '50% 60%')), '<b>真实病例</b>　左：大脚趾根部突然又红又胀，是典型的急性痛风发作；右：多年未控制，双足大脚趾根部形成巨大痛风石。<i>左 Medicine 2024;103:e38137 · 右 Pan Afr Med J 2015;22:132 · CC BY</i>', ''),
 'hand': ('r_hand', '<b>真实病例 · 痛风石</b>　尿酸长期偏高，尿酸盐在手指关节周围沉积，形成多个大小不一的结节。<i>Pan Afr Med J 2015;22:132 · CC BY</i>', '50% 55%'),
 'feet': ('r_feet', '<b>真实病例 · 痛风石</b>　多年未规范管理，双足大脚趾根部形成巨大痛风石，关节明显变形。<i>Pan Afr Med J 2015;22:132 · CC BY</i>', '50% 62%'),
}
_fi = FIGS[os.environ.get('IMG', 'duo_hand')]
if isinstance(_fi[0], tuple):
    FIG = ('<figure class="ed-fig real"><div class="duo">' + ''.join(
        f'<div><img src="{img(n)}" style="object-position:{pos}"><em>{lab}</em></div>' for n, lab, pos in _fi[0])
        + f'</div><figcaption>{_fi[1]}</figcaption></figure>')
else:
    FIG = f'<figure class="ed-fig{" real" if _fi[0].startswith("r_") else ""}"><img src="{img(_fi[0])}" style="object-position:{_fi[2]}"><figcaption>{_fi[1]}</figcaption></figure>'

QG = ''.join(f'<div><b>{i+1:02d}</b><span>{q}</span></div>' for i, q in enumerate(QS))
TOPLINE = '<div class="ed-top"><span>指南解读</span><span>中华内科杂志 · 2026 年第 65 卷第 12 期</span></div>'
TITLE = '<div class="ed-title">《中国痛风诊治指南》</div><div class="ed-sub"><b>2026</b> 版 · 要点解读</div>'
COVERS['C1'] = ('cover ed', f"""
{TOPLINE}
<div class="ed-rule"></div>
{TITLE}
<p class="ed-dek">11 个临床问题，逐条拆解推荐意见与证据等级。<br>从诊断、急性发作，到降尿酸与长期管理。</p>
<div class="ed-grid">{QG}<div class="all"><b>18</b><span>张速查卡</span></div></div>
<div class="ed-foot">内容依据《中国痛风诊治指南（2026）》，中华内科杂志 2026;65(12):1317-1345 · 非原文转载，仅供交流参考，如有侵权请联系删除</div>""")
COVERS['C2'] = ('cover ed', f"""
{TOPLINE}
<div class="ed-rule"></div>
{TITLE}
{FIG}
<div class="ed-grid g4">{QG}<div class="all"><b>18</b><span>张速查卡</span></div></div>
<div class="ed-foot">内容依据《中国痛风诊治指南（2026）》，中华内科杂志 2026;65(12):1317-1345 · 非原文转载，仅供交流参考，如有侵权请联系删除</div>""")
CARDS.append(COVERS[os.environ.get('COVER', 'C2')])

# ================= 1 背景 =================
page(0, '为什么要更新指南', '<b>年轻化、复发率高、合并症多</b>，是我国痛风的三个突出特点', f'''
{nums(('3.2', '%', '我国痛风患病率<br>（2015–2017 调查）'), ('2556', '万', '据此推算的<br>成人痛风人数'), ('9580', '万', '预计 2050 年<br>全球痛风人数'))}
{tile('一句话定义', '<p>痛风是 <mark>单钠尿酸盐（MSU）晶体沉积</mark> 诱发的关节炎，直接源于嘌呤代谢紊乱和（或）尿酸排泄减少所致的 <b>高尿酸血症</b>。晶体沉积带来的慢性炎症还会 <span class="wave">增加心脑血管病、代谢病、慢性肾病的风险</span>。</p>')}
{grid(tile('全球', '<p>2020 年全球痛风 <b>5580 万</b>人，较 1990 年增加 <span class="r">150.6%</span>。</p>'),
      tile('这一版', '<p>距 2016 版已近 10 年。按 GRADE 方法，针对 <b>11 个临床问题</b> 给出推荐。</p>'))}
{tile('怎么读推荐等级', '<div class="lg"><span><em class="g1">1</em>强推荐</span><span><em class="g2">2</em>弱推荐 / 建议</span><span><em class="ge">专家声明</em>证据不足时的共识</span></div><p class="small">字母代表证据质量：A 高、B 中、C 低、D 极低。如 <b>1B</b> = 强推荐、中等质量证据。</p>')}''')

# ================= 2 诊断 =================
page(1, '怎么诊断痛风', '目前<b>没有诊断标准</b>，临床上参照分类标准来诊断', f'''
{rec('1.1', '1B', '参照 <mark>2015 年 ACR/EULAR 痛风分类标准</mark> 诊断临床疑似痛风。')}
{grid(tile('准入标准', '<p>至少 1 次 <b>外周关节或滑囊</b> 肿胀、疼痛或压痛。</p>'),
      tile('充分标准', '<p>在关节液、滑囊液或痛风石中 <span class="r">找到 MSU 晶体</span>，即可确诊，无需再计分。</p>', 'hl'))}
{tile('', '<p><b>没找到晶体时</b>：按关节受累模式、发作特征、临床痛风石、血尿酸、滑液检查和影像表现 <b>计分</b>。</p>')}
{rec('1.3', '1C', '受累关节 <b>穿刺</b>，排除 <span class="wave">化脓性关节炎</span> 和其他晶体性关节炎（如焦磷酸钙沉积病）。')}
{photo('xtal2', '关节液中的尿酸盐结晶（针状）', 'Ed Uthman / Flickr · CC BY 2.0', 210)}''')

page(1, '影像学：先选超声或双能 CT', '按受累部位和可及性选择', f'''
{rec('1.2', '1B', '推荐 <mark>首选关节超声或双能 CT（DECT）</mark> 用于痛风的诊断和鉴别诊断。')}
{grid(tile('关节超声', '<p>典型表现是 <span class="r">双轨征</span>；还能看痛风石、聚集物、积液、滑膜炎。<b>无辐射、可床旁</b>。</p><p class="small">双轨征、痛风石 <b>特异度高</b>，但单一征象敏感度有限。</p>'),
      tile('双能 CT', '<p>直接显示 <b>MSU 晶体沉积</b> 的部位和负荷。</p><p class="small"><span class="wave">病程短时容易漏</span>，病程越长越敏感。</p>'))}
<div class="tile"><h3>DECT 的诊断效能随病程变化</h3>
<table class="tb"><tr><th>病程</th><th>敏感度</th><th>特异度</th></tr>
<tr><td>≤ 1 年</td><td><span class="r">38.10%</span></td><td>96.43%</td></tr>
<tr><td>&gt; 3 年</td><td><b>77.55%</b></td><td>87.50%</td></tr></table>
<p class="small">早期 DECT 阴性，<b>不能排除</b>痛风。</p></div>''')

page(1, '评估病情，不只看尿酸', '按疾病阶段多维度评估', f'''
{rec('2', '1B', '根据所处阶段做多维度综合评估。<mark>不建议仅凭血尿酸水平判断疾病活动性</mark>。')}
{grid(tile('急性发作期', '<p>受累关节 <b>疼痛、压痛、肿胀</b>、活动受限程度，以及患者总体评价。</p>'),
      tile('间歇期和慢性期', '<p>血尿酸 <b>是否持续达标</b> · 重大合并症筛查与脏器功能 · <b>痛风石负荷</b> · 生活质量。</p>'))}
{rec('3', '1B', '<b>急性期</b>：快速控制关节炎症和疼痛。<br><b>间歇期和慢性期</b>：血尿酸 <span class="r">达标</span>、减少发作、预防并发症、保护脏器，同时尽量避免药物不良反应，进而提高生活质量。')}
{flow([('急性期', '快速抗炎'), ('间歇期', '降尿酸达标'), ('慢性期', '护脏器 · 控合并症')])}''')

# ================= 3 急性期 =================
page(2, '急性发作：三类一线药', '目标是<b>快速抗炎、镇痛</b>，越早越好', f'''
{rec('4.1', '1B', '<mark>非甾体抗炎药（NSAIDs）、秋水仙碱、糖皮质类固醇</mark> 都是一线抗炎药，<span class="r">首选 NSAIDs</span>。')}
<div class="tile"><table class="tb"><tr><th style="width:26%">情况</th><th>选择</th><th style="width:14%">等级</th></tr>
<tr><td>无禁忌</td><td><b>NSAIDs</b>：起效快，耐受性、可及性综合占优</td><td>1B</td></tr>
<tr><td>NSAIDs 禁忌</td><td><b>秋水仙碱</b></td><td>2B</td></tr>
<tr><td>两者都不行</td><td><b>短期</b> 全身用糖皮质类固醇</td><td>1B</td></tr>
<tr><td>单关节 / 少关节</td><td>可考虑 <b>关节腔内注射</b> 糖皮质类固醇</td><td>2C</td></tr></table></div>
{grid(tile('选择性 COX-2 抑制剂', '<p>依托考昔、塞来昔布、艾瑞昔布</p>'),
      tile('非选择性 COX 抑制剂', '<p>双氯芬酸、吲哚美辛、布洛芬等</p>'))}
<p class="note">药物选择需结合年龄、肝肾功能、胃肠道和心血管风险，由专业人员评估</p>''')

page(2, '一线药不行怎么办', '二线选择与联合用药', f'''
{rec('4.2', '2B/2C', '一线药 <b>禁忌、不耐受或效果不佳</b>，建议用 <mark>IL-1 抑制剂</mark>：伏欣奇拜单抗（2B）、安弗利奇塔单抗（2C）、阿那白滞素（2C）。也可考虑 <b>促肾上腺皮质素</b>（ACTH，2C），以及 <b>外用药</b> 辅助（2C）。')}
{rec('4.3', '专家声明', '<b>多关节受累、关节病变重</b> 或单药效果不佳，可考虑 <span class="r">联用 2 种作用机制不同</span> 的药物。')}
{grid(tile('为什么是 IL-1', '<p>MSU 晶体激活炎症小体，释放 <b>IL-1β</b>，是急性发作的关键环节。</p>'),
      tile('记住顺序', '<p><b>NSAIDs</b> › 秋水仙碱 › 糖皮质类固醇 › <b>IL-1 抑制剂</b> / ACTH</p>', 'hl'))}''')

# ================= 4 降尿酸 =================
page(3, '什么时候开始降尿酸', '满足任一条即建议启动', f'''
{rec('5.1', '1B', '<mark>每年发作 ≥ 2 次</mark>、<mark>有痛风石</mark> 或 <mark>慢性痛风性关节炎</mark>，推荐启动降尿酸。')}
<div class="tile"><h3>首次发作，但合并下列任一情况 <em class="g2">2C</em></h3>
<div class="chk"><div><b>①</b>血尿酸 <span class="r">≥ 540 μmol/L</span>（9 mg/dl）</div>
<div><b>②</b>年龄 <span class="r">&lt; 40 岁</span></div>
<div><b>③</b>合并：慢性肾脏病 ≥ G3 期、泌尿系结石、高血压、糖尿病、高血脂、冠心病、脑卒中、心功能不全</div></div></div>
{tile('', '<p>降尿酸、<b>让血尿酸达标并维持达标</b>，是间歇期和慢性期的核心，能减少发作和长期并发症。</p>', 'hl')}
{photo('ear', '耳廓痛风石：出现痛风石，就是启动降尿酸的指征', 'ex_magician / Flickr · CC BY 2.0', 300)}''')

page(3, '降到多少：达标管理', '<b>持续</b>达标，而不是一次达标', f'''
{nums(('420', 'μmol/L', '超过这个值<br>尿酸 <b>过饱和</b> 析出结晶'), ('360', 'μmol/L', '<b>所有人</b> 持续<br>控制在此以下（1C）'), ('300', 'μmol/L', '<b>有痛风石</b><br>降到此以下（2C）'))}
{rec('5.2', '1C/2C', '遵循 <mark>达标管理（T2T）策略</mark>：血尿酸持续 &lt; 360 μmol/L；有痛风石者 &lt; 300 μmol/L，<span class="wave">直到痛风石消退</span>，再调整到 &lt; 360 μmol/L 并维持。')}
{tile('为什么是这几个数', '<p>正常体温下，血尿酸约 420 μmol/L 就达到饱和。降到 360 以下，晶体能 <b>逐渐溶解</b>；降得更低（&lt; 300），痛风石 <b>溶得更快</b>。</p>')}''')

page(3, '降尿酸药：怎么选', '按临床特征和作用机制个体化选择（专家声明）', f'''
<div class="tile"><table class="tb"><tr><th style="width:28%">类别</th><th>代表药</th></tr>
<tr><td>抑制尿酸生成<br><span class="small">XO 抑制剂</span></td><td><b>别嘌醇、非布司他</b> · 仍是优先选择</td></tr>
<tr><td>促进尿酸排泄<br><span class="small">URAT1 抑制剂</span></td><td>苯溴马隆；选择性：<b>多替诺雷、鲁兹诺雷钠</b></td></tr>
<tr><td>尿酸氧化酶</td><td>用于难治性痛风</td></tr></table></div>
{rec('5.3.1', '1B/2B', '无禁忌者 <mark>首选别嘌醇</mark>，<b>从低剂量开始</b>、逐步加量至达标。用前尽量查 <span class="r">HLA-B*5801</span>，<span class="wave">阳性者不建议使用</span>（2B）。')}
{rec('5.3.2', '1B/2B', '别嘌醇效果不佳、不耐受、有禁忌（1B），或 <b>合并慢性肾脏病</b>（2B），建议用 <mark>非布司他</mark>（获批剂量 40–80 mg/d）。')}''')

page(3, '促排泄药与联合用药', '用促排泄药，一定要多喝水', f'''
{rec('5.3.3', '2C/2B', '需降尿酸者可用 <b>苯溴马隆</b>；XO 抑制剂单药不佳或 <b>肾性尿酸排泄不足</b> 者建议使用。<span class="r">严重肝病、eGFR &lt; 20 或有肾结石</span> 者不建议使用。')}
{rec('5.3.4', '1B/2C', '有 <b>心血管风险、轻中度肾功能或肝功能不全</b> 又需促排泄时，可考虑 <mark>选择性 URAT1 抑制剂</mark>：多替诺雷（1B）、鲁兹诺雷钠（2C）。')}
<div class="split"><div class="tile hl"><h3>喝够水</h3><p>每日饮水 <span class="r">2000–3000 ml</span>，尿量 <b>≥ 2000 ml</b>，预防泌尿系结石。心功能不全者需个体化评估。</p></div>{photo('water', '', 'gromgull / Flickr · CC BY 2.0', 300)}</div>
{rec('5.3.5', '2C', '单药 <b>未达标</b>：联用 <mark>不同作用机制</mark> 的药物，或换用同机制的另一种药物。')}''')

page(3, '开始降尿酸，要防发作', '血尿酸快速下降时，<b>反而容易诱发急性发作</b>', f'''
{rec('6.1', '1B/2C', '联合预防性抗炎，<mark>首选小剂量秋水仙碱</mark>（1B）。效果不佳或有禁忌，可用低剂量 NSAIDs 或低剂量糖皮质类固醇（2C）；三者都不行，可考虑 IL-1 抑制剂（2B）。')}
{nums(('0.5', 'mg', '秋水仙碱参考剂量<br>0.5–0.6 mg，每日 1–2 次'), ('↓50', '%', '联用秋水仙碱<br>发作风险约减半'), ('48', '%', '未预防时 3 个月内<br>至少发作 1 次'))}
{rec('6.2', '1C', '启动降尿酸时同时预防，<span class="r">至少 3–6 个月</span>。')}
<div class="tile"><h3>为什么降尿酸反而会诱发发作</h3>{flow([('血尿酸', '快速下降'), ('已沉积晶体', '表面溶解、脱落'), ('触发炎症', '急性发作')])}</div>
<p class="note">发作风险 RR = 0.5（95%CI 0.4–0.7），来自 5 项 RCT、758 例的网状 Meta 分析</p>''')

# ================= 5 特殊情况 =================
page(4, '难治性痛风与痛风石', '约 <b>10%</b> 的人对降尿酸反应不佳', f'''
{rec('7', '2C/2B', '先 <mark>重新评估</mark>：诊断对不对、<b>依从性</b>、用药方案和剂量。仍难治者，在专科评估和严密监测下用 <b>尿酸氧化酶</b> 快速降尿酸、减少尿酸盐负荷（2C）；频繁发作可选 <b>IL-1 抑制剂</b>（2B）。')}
{photo('hand', '手背痛风石', 'ex_magician / Flickr · CC BY 2.0', 250)}
{rec('8.1', '2C/1C', '痛风石外科处理宜在 <b>缓解期择期</b> 进行（2C）；出现 <span class="r">破溃、感染、压迫神经</span> 等急症，<span class="wave">不必等尿酸达标</span>，尽早处理（1C）。')}
{rec('8.2', '2C', '择期外科处理前，血尿酸 <mark>&lt; 300 μmol/L</mark>，以降低术后发作、感染和切口愈合不良风险；急诊无法达标者，术后持续抗炎预防、逐步降至目标。')}''')

# ================= 6 长期管理 =================
page(5, '随访节奏', '依从性低、达标率不足，是长期管理的难点', f'''
{rec('9', '2C', '急性发作缓解后 <b>4–6 周</b> 随访；调药阶段每 <b>4–8 周</b>；达标后每 <b>3 个月</b>；<mark>连续两次达标且稳定</mark>，可延长到每 <b>6 个月</b>。')}
<div class="tl"><div><b>4–6 周</b><span>急性发作缓解后</span></div><div><b>每 4–8 周</b><span>启动 / 调整降尿酸<br>直至达标</span></div><div><b>每 3 个月</b><span>达标后</span></div><div class="on"><b>每 6 个月</b><span>连续两次达标<br>且稳定</span></div></div>
{tile('每次随访查什么', '<p><span class="r">血尿酸</span> · 肝功能 · 肾功能 · 药物不良反应</p>')}
{tile('', '<p>达标管理策略能提高 <b>痛风缓解率</b>。随访的意义，是让达标 <span class="wave">持续下去</span>。</p>', 'hl')}''')

page(5, '吃喝怎么管', '饮食是嘌呤的重要来源，也是诱发发作的常见原因', f'''
{rec('10.1', '2C', '以 <mark>植物来源饮食</mark> 为主，适量动物来源食物，<b>少吃甜食和油炸食品</b>。')}
<div class="split">{photo('veg', '植物性饮食模式与较低的高尿酸血症风险相关', 'nahid-v / Flickr · CC BY 2.0', 290)}{photo('beer', '啤酒与痛风风险显著相关', 'Tim Pearce / Flickr · CC BY 2.0', 290)}</div>
{rec('10.2', '1B', '痛风患者 <span class="r">应避免饮酒</span>。痛风和高尿酸血症患者应 <b>减少果糖</b>、<mark>避免含糖饮料</mark>。')}
{tile('', '<p>豆类食物与 <b>较低的</b> 高尿酸血症风险相关（OR 0.70）。</p>', 'hl')}''')

page(5, '体重与运动', '减重和规律活动，都是综合管理的一部分', f'''
{rec('10.3', '1C/2C', '评估 <b>体重和代谢风险</b>；超重或肥胖者要 <mark>控制体重</mark>（1C）。生活方式干预效果不佳，可在严格评估后考虑药物辅助减重；重度肥胖且符合指征者，经多学科评估可考虑减重外科（2C）。')}
{rec('10.4', '2C/专家声明', '病情稳定期 <mark>规律体育活动</mark>，按年龄、体能、BMI、心肾功能、合并症和关节情况调整强度。<span class="r">急性发作期</span> 受累关节 <span class="wave">不做高强度或负重运动</span>，炎症和疼痛缓解后再逐步恢复。')}
{grid(tile('稳定期', '<p><b>规律、适量</b>，循序渐进</p>', 'hl'), tile('发作期', '<p>受累关节 <span class="r">先休息</span>，缓解后再动</p>'))}''')

page(5, '合并症：别只盯关节', '痛风是一种全身性的慢性病', f'''
{nums(('5.61', '倍', '慢性肾脏病<br>风险'), ('1.99', '倍', '糖尿病<br>风险'), ('1.87', '倍', '心血管病<br>风险'))}
<p class="note">我国 50 万成年人前瞻性队列：与无痛风者相比，痛风者全因病故风险为 1.58 倍；校正心血管代谢危险因素后仍稳定</p>
{rec('11', '2C/1B', '在 <b>风湿免疫科主导</b> 下多学科协作（2C）。对所有高尿酸血症和痛风患者做 <mark>合并症筛查</mark>，重点是 <b>心血管病、慢性肾病、代谢病</b>（1B）。有重大合并症时，优先选对合并症 <span class="wave">也有获益</span> 的药物（专家声明）。')}
{tile('常见合并症（653 例痛风患者）', '<div class="lg"><span><b>25.4%</b> 高血压</span><span><b>10.3%</b> 冠心病</span><span><b>10.1%</b> 慢性肾病</span><span><b>8.7%</b> 高脂血症</span></div>')}''')

# ================= 7 总结 =================
page(6, '一张卡记住全篇', '收藏这一张就够了', f'''
<div class="sum">
<div><em>诊断</em><p>2015 ACR/EULAR 分类标准；<b>找到 MSU 晶体</b> 即确诊；影像首选 <b>超声 / DECT</b>；穿刺排除化脓性关节炎</p></div>
<div><em>急性期</em><p><b>首选 NSAIDs</b> › 秋水仙碱 › 短期糖皮质类固醇 › IL-1 抑制剂</p></div>
<div><em>启动</em><p>每年 ≥ 2 次 / 痛风石 / 慢性关节炎；首发但尿酸 ≥ 540、&lt; 40 岁或有合并症</p></div>
<div><em>目标</em><p>持续 <span class="r">&lt; 360</span>；痛风石 <span class="r">&lt; 300</span> 至消退</p></div>
<div><em>选药</em><p><b>别嘌醇优先</b>（先查 HLA-B*5801）› 非布司他 / 苯溴马隆 / 选择性 URAT1 › 联合</p></div>
<div><em>防发作</em><p>小剂量秋水仙碱，<b>至少 3–6 个月</b></p></div>
<div><em>随访</em><p>4–6 周 › 每 4–8 周至达标 › 每 3 个月 › 稳定后每 6 个月</p></div>
<div><em>生活</em><p><b>戒酒</b>、少含糖饮料、植物性饮食、控体重、稳定期规律运动</p></div>
<div><em>全身</em><p>筛查心、肾、代谢合并症，多学科协作</p></div>
</div>''')

CSS = '''
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Regular.otf);font-weight:400}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Medium.otf);font-weight:500}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Bold.otf);font-weight:700}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Black.otf);font-weight:900}
:root{--ink:#1d1d1f;--sub:#6e6e73;--bg:#f5f5f7;--red:#e8352b;--org:#ff9500;--blue:#0071e3;--tile:#fff}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#ddd;font-family:S,sans-serif;color:var(--ink)}
.card{width:1080px;height:1440px;background:var(--bg);display:flex;flex-direction:column;padding:56px 64px 40px;overflow:hidden;position:relative;font-size:calc(29px*var(--fs,1));line-height:1.55;--fs:1}
.top{display:flex;justify-content:space-between;align-items:center;font-size:24px;color:var(--sub);font-weight:500}
.brand{display:flex;align-items:center;gap:12px}.brand s{width:16px;height:16px;border-radius:50%;background:linear-gradient(135deg,var(--red),var(--org));display:inline-block}
.pg{font-variant-numeric:tabular-nums}
.eye{margin-top:44px;font-size:26px;font-weight:700;color:var(--red);letter-spacing:2px}
h1{font-size:68px;font-weight:900;line-height:1.18;letter-spacing:-1px;margin-top:8px;white-space:nowrap}
.dek{font-size:30px;color:var(--sub);margin-top:14px;line-height:1.45}.dek b{color:var(--ink)}
main{flex:1;display:flex;flex-direction:column;gap:20px;margin-top:34px;min-height:0}
footer{font-size:18px;color:#a1a1a6;margin-top:18px;border-top:1px solid #e3e3e6;padding-top:14px}
.tile{background:var(--tile);border-radius:30px;padding:28px 34px;box-shadow:0 2px 14px rgba(0,0,0,.04)}
.tile h3{font-size:1em;font-weight:700;margin-bottom:8px;display:flex;align-items:center;gap:12px}
.tile p+p{margin-top:8px}
.tile.hl{background:linear-gradient(135deg,#fff4f2,#fff9ee)}
.rec{border-left:0;position:relative;padding-left:38px}
.rec:before{content:"";position:absolute;left:0;top:26px;bottom:26px;width:7px;border-radius:0 6px 6px 0;background:linear-gradient(var(--red),var(--org))}
.rh{display:flex;align-items:center;gap:10px;margin-bottom:8px}.rh span{font-size:.78em;font-weight:700;color:var(--sub);letter-spacing:1px;margin-right:4px}
em{font-style:normal;font-weight:700;font-size:.72em;padding:3px 14px;border-radius:999px;line-height:1.4;display:inline-block}
.g1{background:var(--ink);color:#fff}.g2{background:#e8e8ed;color:var(--ink)}.ge{background:#e8f1fd;color:var(--blue)}
mark{background:linear-gradient(transparent 58%,#ffd3cf 58%);color:inherit;font-weight:700;padding:0 2px}
.r{color:var(--red);font-weight:800}
.wave{text-decoration:underline wavy var(--red);text-decoration-thickness:2px;text-underline-offset:9px;font-weight:600}
b{font-weight:700}
.small{font-size:.82em;color:var(--sub)}
.note{font-size:.8em;color:var(--sub);padding:0 8px}
.nums{display:flex;gap:18px}.nums .n{flex:1;min-width:0;padding:26px 24px}
.n>b{font-size:88px;font-weight:900;line-height:1;letter-spacing:-2px;background:linear-gradient(135deg,var(--red),var(--org));-webkit-background-clip:text;color:transparent}
.n>span{font-size:24px;font-weight:700;color:var(--red);margin-left:6px}
.n p{font-size:.82em;color:var(--sub);margin-top:10px;line-height:1.4}.n p b{color:var(--ink)}
.grid{display:grid;gap:18px}.grid.c2{grid-template-columns:1fr 1fr}.grid.c3{grid-template-columns:1fr 1fr 1fr}
.lg{display:flex;flex-wrap:wrap;gap:14px 30px;margin:6px 0 10px}.lg span{display:flex;align-items:center;gap:10px}
.tb{width:100%;border-collapse:collapse}.tb th{text-align:left;font-size:.78em;color:var(--sub);font-weight:500;padding:6px 8px;border-bottom:1px solid #e3e3e6}
.tb td{padding:12px 8px;border-bottom:1px solid #f0f0f2;vertical-align:top}.tb tr:last-child td{border-bottom:0}.tb td:first-child{font-weight:700}
.ph{position:relative;border-radius:30px;overflow:hidden;flex:none;background:#000}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph figcaption{position:absolute;left:0;right:0;bottom:0;padding:40px 26px 16px;background:linear-gradient(transparent,rgba(0,0,0,.6));color:#fff;font-size:22px;font-weight:500}
.ph figcaption i{display:block;font-style:normal;font-size:16px;opacity:.75;font-weight:400}
.split{display:flex;gap:18px}.split>*{flex:1}
.flow{display:flex;align-items:center;gap:10px}.flow>div{flex:1;background:var(--tile);border-radius:26px;padding:22px;text-align:center}
.flow b{display:block;font-size:1.05em}.flow span{font-size:.82em;color:var(--sub)}.flow i{font-style:normal;font-size:44px;color:var(--red);font-weight:300}
.tile .flow>div{background:var(--bg)}
.chk{display:flex;flex-direction:column;gap:10px;margin-top:6px}.chk b{color:var(--red);margin-right:10px}
.tl{display:flex;gap:14px}.tl div{flex:1;background:var(--tile);border-radius:26px;padding:24px 20px;border-top:6px solid #e3e3e6}
.tl b{display:block;font-size:1.1em;font-weight:900}.tl span{font-size:.8em;color:var(--sub);line-height:1.4;display:block;margin-top:6px}
.tl .on{border-top-color:var(--red)}.tl .on b{color:var(--red)}
.sum{display:grid;grid-template-columns:1fr;gap:12px}
.sum>div{background:var(--tile);border-radius:24px;padding:16px 26px;display:flex;gap:20px;align-items:center}
.sum em{flex:none;width:112px;text-align:center;background:linear-gradient(135deg,var(--red),var(--org));color:#fff;font-size:.8em;padding:6px 0}
.sum p{font-size:.92em;line-height:1.45}
/* 封面 */
.cover{padding:60px 70px 46px}
.cv-top{display:flex;justify-content:space-between;font-size:24px;color:#86868b}
.cv-kicker{margin-top:50px;font-size:32px;font-weight:700;letter-spacing:3px;color:var(--red)}
.cv-title{font-size:124px;font-weight:900;line-height:1.08;letter-spacing:-3px;margin-top:14px}
.cv-title span{display:block;font-size:92px;letter-spacing:-1px;margin-left:8px;background:linear-gradient(100deg,#ff453a,#ff9f0a 70%);-webkit-background-clip:text;color:transparent;margin-top:4px}
.cv-sub{font-size:34px;line-height:1.5;color:var(--sub);margin-top:24px}.cv-sub b{color:var(--ink)}
.cv-chips{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}
.cv-chips span{border-radius:999px;padding:6px 20px;font-size:24px;background:#fff;color:#424245}
.cv-foot{position:absolute;left:70px;right:70px;bottom:36px;font-size:17px;color:#86868b;line-height:1.5}
.cv-hero{display:flex;gap:16px;margin-top:44px}
.cv-hero div{flex:1;background:#fff;border-radius:32px;padding:30px 26px;box-shadow:0 2px 14px rgba(0,0,0,.05)}
.cv-hero b{font-size:86px;font-weight:900;letter-spacing:-2px;line-height:1;background:linear-gradient(135deg,#ff453a,#ff9f0a);-webkit-background-clip:text;color:transparent}
.cv-hero i{font-style:normal;font-size:22px;font-weight:700;color:var(--red);display:block;margin-top:6px}
.cv-hero span{display:block;font-size:26px;color:var(--sub);margin-top:12px;line-height:1.4}
.cvB{background:#000;color:#f5f5f7}.cvB .cv-sub{color:#a1a1a6}.cvB .cv-sub b{color:#fff}
.cvB .cv-title span{background:linear-gradient(100deg,#ff453a,#ff9f0a 60%,#ffd60a);-webkit-background-clip:text}
.cvB .cv-chips span{background:#1c1c1e;color:#d2d2d7}.cvB .cv-foot{color:#6e6e73}
.cv-img{margin-top:36px;height:470px;border-radius:36px;overflow:hidden;position:relative}
.cv-img img{width:100%;height:100%;object-fit:cover}
.cv-cap{position:absolute;left:0;right:0;bottom:0;padding:70px 34px 26px;background:linear-gradient(transparent,rgba(0,0,0,.78));font-size:26px;line-height:1.5;color:#e5e5ea}
.cv-cap b{display:block;font-size:40px;color:#fff;margin-bottom:4px}.cv-cap i{display:block;font-style:normal;font-size:16px;color:rgba(255,255,255,.6);margin-top:8px}
.cvC .cv-title{margin-top:56px}
.cv-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:40px}
.cv-grid div{background:#fff;border-radius:26px;padding:22px 24px;box-shadow:0 2px 12px rgba(0,0,0,.04)}
.cv-grid b{display:block;font-size:44px;font-weight:900;letter-spacing:-1px;background:linear-gradient(135deg,#ff453a,#ff9f0a);-webkit-background-clip:text;color:transparent;line-height:1.1}
.cv-grid span{font-size:28px;font-weight:700}
.cv-grid .all{background:linear-gradient(135deg,#ff453a,#ff9f0a)}.cv-grid .all b,.cv-grid .all span{color:#fff;-webkit-text-fill-color:#fff;background:none}
.cvD{background:linear-gradient(180deg,#fff 0%,#f5f5f7 100%)}
.cv-ill{margin-top:30px;background:#fff;border-radius:36px;padding:20px 20px 28px;box-shadow:0 2px 16px rgba(0,0,0,.05);text-align:center}
.cv-ill svg{width:100%;height:auto}.cv-ill p{font-size:28px;color:var(--sub);line-height:1.5;margin-top:6px}.cv-ill p b{color:var(--ink)}

@font-face{font-family:SR;src:url(file://{FONTS}/NotoSerifSC-Black.otf);font-weight:900}
@font-face{font-family:SR;src:url(file://{FONTS}/NotoSerifSC-Bold.otf);font-weight:700}
@font-face{font-family:SR;src:url(file://{FONTS}/NotoSerifSC-SemiBold.otf);font-weight:600}
.ed{--paper:#f5f3ee;--ink2:#1f1e1c;--rd:#b3322a;--hair:#dcd7cc;background:var(--paper);color:var(--ink2);padding:64px 72px 44px;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .07 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
.ed-top{display:flex;justify-content:space-between;font-size:22px;color:#77736b;letter-spacing:2px}
.ed-top span:first-child{color:var(--rd);font-weight:700;letter-spacing:6px}
.ed-rule{height:3px;background:var(--ink2);margin-top:18px;box-shadow:0 6px 0 -2px var(--paper),0 7px 0 -2px var(--ink2)}
.ed-title{font-family:SR;font-weight:900;font-size:90px;line-height:1.15;letter-spacing:-2px;margin:58px 0 0;white-space:nowrap;text-align:center}
.ed-sub{font-family:SR;font-weight:600;font-size:46px;margin-top:16px;letter-spacing:2px;color:#3a3833;text-align:center}
.ed-sub b{font-family:SR;font-weight:900;color:var(--rd);font-size:58px;margin-right:4px;letter-spacing:0}
.ed-dek{font-size:30px;line-height:1.6;color:#5e5a52;margin-top:30px;padding-top:26px;border-top:1px solid var(--hair)}
.ed-grid{display:grid;grid-template-columns:repeat(3,1fr);margin-top:40px;border-top:1px solid var(--ink2)}
.ed-grid div{padding:34px 18px 34px 0;border-bottom:1px solid var(--hair)}
.ed-grid div:not(:nth-child(3n+1)){padding-left:22px;border-left:1px solid var(--hair)}
.ed-grid b{display:block;font-family:SR;font-weight:900;font-size:46px;color:var(--rd);line-height:1.1}
.ed-grid span{font-size:28px;font-weight:700;color:var(--ink2)}
.ed-grid .all{background:var(--ink2)}.ed-grid .all b{color:#f5f3ee}.ed-grid .all span{color:#d8d3c8;font-weight:500}
.ed-grid.g4{grid-template-columns:repeat(4,1fr);margin-top:30px}
.ed-grid.g4 div{padding:14px 12px 14px 0!important}
.ed-grid.g4 div:not(:nth-child(3n+1)){padding-left:0;border-left:0}
.ed-grid.g4 div:not(:nth-child(4n+1)){padding-left:16px!important;border-left:1px solid var(--hair)}
.ed-grid.g4 b{font-size:32px!important}.ed-grid.g4 span{font-size:24px}
.ed-grid .all{padding-left:16px!important}
.ed-fig{margin-top:34px;position:relative}
.ed-fig img{width:100%;height:430px;object-fit:cover;object-position:50% 70%;display:block;filter:saturate(.85) contrast(1.02)}
.ed-fig.real img{filter:none}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:10px}.duo>div{position:relative}
.duo img{width:100%;height:430px;object-fit:cover;display:block}
.duo em{position:absolute;left:14px;top:14px;font-style:normal;font-family:SR;font-size:22px;color:#fff;background:rgba(20,18,15,.62);padding:5px 14px;letter-spacing:2px}
.ed-fig figcaption{font-size:21px;color:#5e5a52;margin-top:12px;line-height:1.5}
.ed-fig figcaption b{font-family:SR;color:var(--ink2)}.ed-fig figcaption i{font-style:normal;color:#9a958b;margin-left:10px;font-size:17px}
.ed-foot{position:absolute;left:72px;right:72px;bottom:36px;font-size:17px;color:#8f8a80;line-height:1.5;border-top:1px solid var(--hair);padding-top:12px}
'''.replace('{FONTS}', FONTS)
total = len(CARDS)
html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, (cls, b) in enumerate(CARDS, 1):
    html += f'<section class="card {cls}">' + b.replace('{N}', f'{i:02d} / {total:02d}') + '</section>'
open(os.path.join(OUT, 'cards.html'), 'w').write(html + '</body></html>')
print('cards', total)
