#!/usr/bin/env python3
"""肌骨查体番外 髋踝常用评分量表 —— 图文卡片（1080×1440）。
内容整理自 Lane 等主编《肌骨体格检查的艺术》（The Art of the Musculoskeletal Physical Exam, Springer/ISAKOS 2023）第 43、63 章。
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


SECS = ['量表基础','髋关节量表','踝关节量表']
NUM = '一二三四五六七八九'


def page(si, title, dek, inner):
    sec = f'{NUM[si]}　{SECS[si]}' if si is not None else '本期小结'
    CARDS.append(('', f'''
<header class="mast"><span class="brand">肌骨查体<em>番外</em></span><span class="issue">髋踝常用评分量表</span></header>
<div class="rule2"></div>
<div class="sec">{sec}</div>
<h1>{title}</h1>
{f'<p class="dek">{dek}</p>' if dek else ''}
<main>{inner}</main>
<footer><span>整理自 Lane 等《肌骨体格检查的艺术》第 43、63 章 · 仅供交流参考</span><span class="pg">{{N}}</span></footer>'''))


# ================= 01 封面 =================
CARDS.append(('cover', f'''
<div class="cv-band">
  <div class="cv-series">肌骨体格检查 · 精读系列</div>
  <div class="cv-head"><div class="cv-title">肌骨查体</div><div class="cv-no" style="font-size:118px">番外</div></div>
  <div class="cv-topic">评分量表　·　髋与踝怎么选</div>
</div>
<div class="cv-mid2">
  <div class="cv-main2"><img src="{b64('38_1')}"><img src="{b64('58_3')}"></div>
  <div class="cv-row3"><img src="{b64('38_2')}"><img src="{b64('59_3')}"><img src="{b64('58_9')}"></div>
</div>
<div class="cv-toc">
  <div class="cv-toc-h">本期目录</div>
  <div class="cv-toc-g">
    <div><b>01</b>什么是 PROM</div><div><b>02</b>OHS 与 HHS</div><div><b>03</b>HOOS 与 NAHS</div>
    <div><b>04</b>运动人士的髋</div><div><b>05</b>AOFAS 与 VAS</div><div><b>06</b>足踝专病量表</div>
  </div>
</div>
<div class="cv-foot">读书笔记 · 整理自 Lane 等主编《肌骨体格检查的艺术》2023 · 仅供交流参考，如有侵权请联系删除</div>'''))

# ================= 一、量表基础 =================
page(0, '评分量表是什么', '把“好没好”变成可以比较的数字', f'''
{box('PROM：患者报告结局', '由受检者本人填写的标准化问卷，内容包括症状（以疼痛为主）、身体功能、心理状态、社会生活和整体健康感受。症状有没有减轻、功能有没有变好、生活质量有没有提高，只有本人说了算。')}
<div class="stats"><div><b>49 种</b><span>1990–2001 年文献中出现的足踝量表</span></div><div class="hot"><b>139 种</b><span>2002–2011 年</span></div><div><b>74 种</b><span>2012–2017 年</span></div></div>
<table class="tbl"><tr><th style="width:26%">作用</th><th>说明</th></tr>
<tr><td>补上视角</td><td>弥补检查者视角和受检者真实感受之间的差距，发现查体时容易漏掉的身体或心理问题</td></tr>
<tr><td>跟踪变化</td><td>同一量表在不同阶段重复填写，前后对比</td></tr>
<tr><td>减少偏倚</td><td>标准化提问，减少观察者带来的混杂偏倚</td></tr>
<tr><td>方便比较</td><td>结果是数字，不同方法、不同中心之间可以对照</td></tr></table>
{two(box('通用 + 专用', '常见做法是先用一份<b>通用量表</b>（如 SF-36 或简版 SF-12）看整体健康，再用一份<b>部位专用量表</b>看具体问题。'),
     box('去哪里找', '有专门收录各类量表的数据库（如 PROQOLID），可按部位和情况挑选；完整条目和计分方法以原始文献为准。'))}''')

# ================= 二、髋 =================
page(1, '髋：Oxford 与 Harris 评分', '一个全由本人填，一个检查者也要参与', f'''
<table class="tbl"><tr><th style="width:18%"></th><th style="width:41%">Oxford 髋评分（OHS）</th><th>Harris 髋评分（HHS）</th></tr>
<tr><td>年代</td><td>1996 年，2007 年更新计分</td><td>1969 年</td></tr>
<tr><td>条目</td><td>12 条：疼痛 6 条 + 日常功能 6 条（走路、穿衣、睡眠等）</td><td>10 条：疼痛 1 条（44 分）、功能 7 条（47 分）、无畸形 1 条（4 分）、活动度 2 条（5 分）</td></tr>
<tr><td>计分</td><td>每条 0–4 分，满分 <b>48 分为好</b></td><td>满分 <b>100 分为好</b></td></tr>
<tr><td>分档</td><td>&gt; 41 优，34–41 良，27–33 可，&lt; 27 差</td><td>90–100 优，80–90 良，70–80 可，&lt; 70 差</td></tr>
<tr><td>多用于</td><td>全髋关节置换及翻修后的随访</td><td>置换、股骨颈骨折、髋骨关节炎、髋撞击，保守处理也常用</td></tr></table>
{two(box('OHS 小提醒', '旧版每条 1–5 分、60 分为<b>差</b>，新版 48 分为<b>好</b>，方向正好相反，读文献要看清用的哪版。得分可或差者，2 年内翻修风险约 7.6%；良或优者约 0.7%。'),
     box('mHHS', '改良 Harris 髋评分（2000 年）：8 条，只看疼痛和功能，0–100 分。虽然编制时没有纳入髋撞击人士，却是髋关节镜前后用得多的量表。'))}
<p class="note">OHS 几分钟就能填完，适合在恢复的不同阶段反复填写；缺点是个别题目易混淆，也没问髋屈曲和用药需求。HHS 名气大，但经过验证的译本不多</p>''')

page(1, '髋：HOOS、WOMAC 与 NAHS', '骨关节炎看 HOOS，没有关节炎的年轻人看 NAHS', f'''
<table class="tbl"><tr><th style="width:24%">HOOS 分区</th><th style="width:14%">条目</th><th>内容</th></tr>
<tr><td>疼痛</td><td>10</td><td>不同活动时的疼痛</td></tr>
<tr><td>其他症状</td><td>5</td><td>活动 3 条 + 僵硬 2 条</td></tr>
<tr><td>日常功能</td><td>17</td><td>上下楼、起坐、穿袜等</td></tr>
<tr><td>运动娱乐</td><td>4</td><td>蹲、跑、扭转等</td></tr>
<tr><td>生活质量</td><td>4</td><td>对髋问题的困扰程度</td></tr></table>
<div class="stats"><div class="hot"><b>40 条</b><span>HOOS 总条目，各分区换算为 0–100 分</span></div><div><b>5 条</b><span>简版 HOOS-PS，只看身体功能</span></div><div><b>20 条</b><span>NAHS 条目</span></div></div>
{two(box('HOOS 与 WOMAC', 'HOOS 是 WOMAC 的扩展版，完整包含 WOMAC，可以直接算出 WOMAC 分数。多了运动和生活质量两部分，更适合<b>年轻、爱活动</b>的髋骨关节炎人士，长期随访很好用。'),
     box('NAHS 非关节炎髋评分', '2003 年推出，在 WOMAC 基础上改编：疼痛、机械症状、身体功能、活动水平四部分，总分乘 1.25，满分 100。全由本人填写、只问症状，适合 20–40 岁、爱运动、影像上诊断不明确的髋痛人士。'))}''')

page(1, '运动人士的髋：HAGOS 等', '年轻人的髋痛，量表也要换', f'''
<table class="tbl"><tr><th style="width:18%"></th><th style="width:28%">HAGOS</th><th style="width:28%">iHOT-33 / iHOT-12</th><th>VISA-G</th></tr>
<tr><td>适合谁</td><td>爱运动的中青年，髋或腹股沟痛</td><td>18–60 岁、Tegner 活动等级 &gt; 4 的髋痛人士</td><td>大转子疼痛综合征（臀中、小肌腱病）</td></tr>
<tr><td>条目</td><td>37 条，6 部分：疼痛 10、症状 7、日常 5、运动 8、参与体育 2、生活质量 5</td><td>33 条，4 部分：症状 16、运动 6、工作 4、社交情绪与生活方式 7；简版 12 条</td><td>8 题；第 8 题按负重能力三选一作答</td></tr>
<tr><td>计分</td><td>0–100，100 = 没问题</td><td>0–100，100 = 好</td><td>满分 100</td></tr></table>
{two(box('HAGOS', '较早专为年轻、爱运动的髋和腹股沟痛设计的量表，对足球等项目的运动员很实用。已有中文验证版。'),
     box('iHOT', '2012 年推出，重点是生活质量。iHOT-12 与 iHOT-33 结果相当，但填起来快得多。也有中文验证版。'))}
{box('VISA 家族', 'VISA-A 看跟腱、VISA-P 看髌腱、VISA-H 看腘绳肌腱。VISA-G 2015 年推出，在此之前大转子疼痛只能借用髋骨关节炎或腰痛的量表。目前普及度还不高。')}''')

page(1, '髋的量表怎么挑', '先想清楚：评谁、评什么', f'''
<table class="tbl"><tr><th style="width:36%">情况</th><th>可以考虑</th></tr>
<tr><td>全髋置换前后随访</td><td>OHS、HHS，配合 SF-36 / SF-12</td></tr>
<tr><td>较年轻的髋骨关节炎</td><td>HOOS（可同时得到 WOMAC）</td></tr>
<tr><td>髋撞击、关节镜前后</td><td>mHHS、iHOT-12、HAGOS</td></tr>
<tr><td>年轻运动员的髋或腹股沟痛</td><td>HAGOS、iHOT-33 / iHOT-12</td></tr>
<tr><td>影像诊断不明确</td><td>NAHS（20–40 岁、爱运动）</td></tr>
<tr><td>髋外侧痛</td><td>VISA-G（大转子疼痛综合征）</td></tr></table>
{steps(['通用量表看整体健康：SF-36 或 SF-12', '部位专用量表看髋本身', '活动水平量表补充：如 UCLA 活动评分、Tegner 等级', '同一量表、同一版本，前后对比'])}
<p class="note">选的时候还要看有没有经过验证的中文版、填一次要多久、受检者能不能看懂</p>''')

# ================= 三、踝 =================
page(2, '踝：AOFAS 与 VAS', '用得多，不等于测得准', f'''
<div class="stats"><div class="hot"><b>100 分</b><span>AOFAS 踝-后足满分</span></div><div><b>50/40/10</b><span>功能 / 疼痛 / 力线</span></div><div><b>308 篇</b><span>2012–2017 年用 VAS 的文章</span></div></div>
<table class="tbl"><tr><th style="width:24%">AOFAS 踝-后足</th><th>要点</th></tr>
<tr><td>来历</td><td>1994 年由美国足踝外科学会小组制定，另有中足、拇趾、小趾版本</td></tr>
<tr><td>谁来填</td><td>受检者和检查者<b>都要参与</b></td></tr>
<tr><td>拿满分的条件</td><td>矢状面和后足活动完整、不打软腿、能走 6 个街区以上、各种路面都能走、日常和娱乐不受限、不跛、不用助行器、不痛、力线好</td></tr>
<tr><td>问题</td><td>研究认为信度、反应度、效度都不足，也没有公认的小临床重要差值。<b>学会本身已呼吁停用</b></td></tr></table>
{two(box('为什么还在用', '简单、好拿到、沿用已久——2012–2017 年用它的文章和人数都多于 VAS。'),
     box('VAS 视觉模拟评分', '1980 年起用于骨科，测疼痛，信度、效度和接受度都不错，但<b>特异性低</b>，只能说明痛了多少，说明不了别的。'))}''')

page(2, '足踝专病量表：按问题来选', '学会更推荐经过验证的专病量表', f'''
<table class="tbl"><tr><th style="width:30%">量表</th><th>适合</th></tr>
<tr><td>FFI 足功能指数</td><td>类风湿关节炎、踝骨关节炎</td></tr>
<tr><td>AOS 踝骨关节炎量表</td><td>踝骨关节炎</td></tr>
<tr><td>FADI 足踝残疾指数</td><td>慢性踝不稳的运动员</td></tr>
<tr><td>FAAM 足踝能力评估</td><td>慢性踝不稳，分日常和运动两部分</td></tr>
<tr><td>FAOS 足踝结局评分</td><td>慢性踝不稳等，与 KOOS、HOOS 同一体系</td></tr>
<tr><td>SMFA 简版肌骨功能评估</td><td>各类肌骨问题通用</td></tr>
<tr><td>SF-36</td><td>通用健康量表，踝骨关节炎、创伤等都常配合使用</td></tr></table>
{box('新方向：PROMIS 与计算机自适应测验', 'PROMIS、身体功能自适应测验（PF CAT）、下肢自适应测验（LE CAT）根据上一题的回答挑下一题，题目少、填得快、适用面广。系统综述发现 PROMIS 与 FAAM、FFI、SF-36 等老量表<b>高度相关</b>。', 'warn')}
<p class="note">现实是：经过验证的量表不一定用得多，用得多的不一定经过验证。作者支持学会的立场——今后改用经过验证的专病量表</p>''')

page(2, '用量表时的几个细节', '读懂分数，比填完更重要', f'''
<table class="tbl"><tr><th style="width:28%">注意</th><th>说明</th></tr>
<tr><td>看清分数方向</td><td>多数量表高分 = 好；但 OHS 旧版 60 分 = 差。比较前先确认版本</td></tr>
<tr><td>谁来填</td><td>OHS、HOOS、iHOT、NAHS 等由本人填写；HHS、AOFAS 需要检查者参与，会受查体和主观判断影响</td></tr>
<tr><td>同一工具前后比</td><td>不同量表的分数不能直接换算；随访要用同一量表、同一版本</td></tr>
<tr><td>用验证过的译本</td><td>HAGOS、iHOT 已有中文验证版；自行翻译或删改条目，结果就不可比</td></tr>
<tr><td>原文与授权</td><td>完整条目和计分以原始文献为准，部分量表使用需授权</td></tr></table>
{two(box('别只看总分', 'HOOS、HAGOS 等分区计分的量表，各分区单独看更有信息：疼痛没变但运动分升高，同样是进步。'),
     box('量表 ≠ 查体', '量表反映的是本人的感受和功能，替代不了体格检查和影像；两者结合，判断才完整。'))}''')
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
