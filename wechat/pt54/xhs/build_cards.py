#!/usr/bin/env python3
"""体内植入物患者 MRI 检查全流程管理专家共识（2026）要点解读 —— 图文卡片（1080×1440，瑞士网格 + 警示黄风格）。
内容依据：磁共振成像, 2026, 17(11): 1-11，含附件 1~3。非原文转载。
用法：python3 build_cards.py <work> <fonts> <out>，再 node render.js <out>/cards.html <out>"""
import sys, os, base64

WORK, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
CARDS = []
SCMR = 'J Cardiovasc Magn Reson 2024;26:100995 · CC BY'
EAO = 'Eur Arch Otorhinolaryngol 2023;281:1231 · CC BY'
PLO = 'PLoS One 2021;16:e0257077 · CC BY'
CITE = ('Expert consensus on whole-process management for MRI examinations in patients with in-vivo implants (2026). '
        'Chin J Magn Reson Imaging, 2026, 17(11): 1-11')


def img(n):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(WORK, n + '.jpg'), 'rb').read()).decode()


# ---------- MR 标签符号（按通用图形自绘）----------
def sym(kind, s=120):
    if kind == 'safe':
        return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><rect x="4" y="4" width="92" height="92" fill="#00a651"/>'
                '<text x="50" y="66" font-size="44" font-weight="900" text-anchor="middle" fill="#fff" font-family="S">MR</text></svg>')
    if kind == 'cond':
        return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><polygon points="50,6 96,90 4,90" fill="#ffd60a" stroke="#111" stroke-width="7" stroke-linejoin="round"/>'
                '<text x="50" y="78" font-size="32" font-weight="900" text-anchor="middle" fill="#111" font-family="S">MR</text></svg>')
    if kind == 'unsafe':
        return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="#fff" stroke="#e4002b" stroke-width="9"/>'
                '<text x="50" y="63" font-size="36" font-weight="900" text-anchor="middle" fill="#111" font-family="S">MR</text>'
                '<line x1="19" y1="19" x2="81" y2="81" stroke="#e4002b" stroke-width="9"/></svg>')
    if kind == 'unk':
        return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><rect x="6" y="6" width="88" height="88" fill="none" stroke="#111" stroke-width="6" stroke-dasharray="10 7"/>'
                '<text x="50" y="68" font-size="50" font-weight="900" text-anchor="middle" fill="#111" font-family="S">?</text></svg>')
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><rect x="6" y="6" width="88" height="88" fill="#111"/>'
            '<text x="50" y="62" font-size="30" font-weight="900" text-anchor="middle" fill="#ffd60a" font-family="S">SYS</text></svg>')


def rec(no, html, lv):
    return (f'<div class="rec"><div class="rn">R{no:02d}</div><div class="rb"><p>{html}</p>'
            f'<span class="lv">证据 {lv[0]} · 推荐 {lv[1]}</span></div></div>')


def key(label, html, cls=''):
    return f'<div class="key {cls}">{f"<h4>{label}</h4>" if label else ""}{html}</div>'


def tb(head, rows, cls=''):
    h = ''.join(f'<th>{x}</th>' for x in head) if head else ''
    r = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    return f'<table class="tb {cls}">{f"<thead><tr>{h}</tr></thead>" if h else ""}<tbody>{r}</tbody></table>'


def fig(n, cap, credit, cls='', pos='50% 50%'):
    return (f'<figure class="fig {cls}"><div class="fi"><img src="{img(n)}" style="object-position:{pos}"></div>'
            f'<figcaption>{cap}<i>{credit}</i></figcaption></figure>')


def big(*items):
    return '<div class="big">' + ''.join(f'<div><b>{v}<small>{u}</small></b><span>{t}</span></div>' for v, u, t in items) + '</div>'


def cols(*cs, cls=''):
    return f'<div class="cols c{len(cs)} {cls}">' + ''.join(f'<div>{c}</div>' for c in cs) + '</div>'


def page(no, sec, title, dek, inner):
    CARDS.append(('', f'''
<header class="hd"><div class="hrow"><span>{sec}</span><span class="pg">{{N}}</span></div>
<div class="hmain"><div class="hno">{no}</div><div class="ht"><h1>{title}</h1>{f'<p>{dek}</p>' if dek else ''}</div></div></header>
<div class="haz"></div>
<main>{inner}</main>
<footer><b>体内植入物 MRI 检查全流程管理专家共识（2026）解读</b>　{CITE} · 非原文转载，仅供交流参考，如有侵权请联系删除</footer>'''))


# ============================ 01 封面 ============================
CARDS.append(('cover', f'''
<div class="cv-img"><img src="{img('cied_a')}"></div>
<div class="cv-top"><span>专家共识解读</span><span>磁共振成像 · 2026 年第 17 卷第 11 期</span></div>
<div class="cv-mri">MRI</div>
<h1 class="cv-t">体内植入物患者行<br>MRI 检查全流程管理<br>专家共识（2026）<span style="color:var(--y)">解读</span></h1>
<p class="cv-sub">19 条推荐 + 3 份附件 · 逐条看懂</p>
<div class="cv-sym"><div>{sym('safe', 110)}<span>MR Safe</span></div><div>{sym('cond', 110)}<span>MR Conditional</span></div><div>{sym('unsafe', 110)}<span>MR Unsafe</span></div></div>
<div class="haz cvh"></div>
<div class="cv-stat"><div><b>19</b><span>条推荐意见</span></div><div><b>5</b><span>类标签分层</span></div><div><b>4</b><span>个场地分区</span></div><div><b>3</b><span>份附件表单</span></div></div>
<div class="cv-cap">封面图：婴儿期植入的心外膜双腔起搏系统胸片（非 MR 条件系统示例）。{SCMR}</div>
<div class="cv-foot">内容依据：{CITE}. DOI: 10.12015/issn.1674-8034.2026.11.001 · 非原文转载，仅供交流参考，如有侵权请联系删除</div>'''))

# ============================ 02 风险从哪来 ============================
page('00', 'WHY · 为什么要管', '风险来自三种"场"', '静磁场、梯度磁场、射频场，对植入物各有作用', f'''
<div class="tri">
<div><em>01</em><h5>静磁场</h5><p>铁磁性物体受<b>平移力与扭矩</b>：移位、扭转</p></div>
<div><em>02</em><h5>射频场</h5><p><b>射频诱导加热</b>：导线尖端、植入物周围组织热沉积</p></div>
<div><em>03</em><h5>梯度磁场</h5><p><b>感应电流、意外刺激</b>：有源器械功能紊乱</p></div>
</div>
{big(('50~75', '%', '心脏植入设备患者在设备生命周期内需要做 MRI'), ('30+', '位', '影像、循证与临床专家参与制订'))}
{key('难点在哪', '既往指南多针对<b>单一类别</b>植入物，缺少覆盖全流程的框架；对于<span class="hl">废弃导线、延长线、适配器、断裂导线、器械与标签不匹配</span>等复杂情形，缺少明确指引。', 'y')}
{tb(['全流程', '本共识覆盖的内容'], [
    ['检查前', '标签分层、多学科筛查、伪影预案、常见植入物要点、特殊情况、场地分区、急救与程控准备'],
    ['检查中', '摆位、扫描序列与 SAR 设置、分级监测与异常处置'],
    ['检查后', '器械再程控、留观 30 分钟、1~3 个月随访'],
    ['持续管理', '岗位培训与准入、质控指标与定期复盘'],
], 'fc')}
''')

# ============================ 03 五类标签 ============================
def lab(k, name, zh, rule):
    return f'<div class="lab"><div class="ls">{sym(k, 88)}</div><div><h5>{name}<small>{zh}</small></h5><p>{rule}</p></div></div>'
page('01', 'BEFORE · 检查前', '先看标签，分成 5 类', '以可验证的 MRI 标签为核心依据，不看材质猜', f'''
{rec(1, '核实植入物<b>完整系统</b>信息，按标准 MRI 标签分为 MR Safe、MR Conditional 和 MR Unsafe。MR Conditional 器械须在制造商规定的<mark>全部条件</mark>下检查；标签不明、资料不足或完整系统不符合标签条件者，启动<b>高风险个案评估</b>。', ('2b', 'B'))}
<div class="labs">
{lab('safe', 'MR Safe', '有资料明确标注', '按常规流程管理，同时继续筛查其他异物。<span class="r">金属植入物通常不能仅凭材质归入本类</span>')}
{lab('cond', 'MR Conditional', '具体型号明确标注', '逐项满足场强、磁体类型、线圈、SAR 或 B1+rms、扫描部位、摆位、时长、冷却时间等条件。常见于心脏植入式电子器械、人工耳蜗、脑深部电刺激器、程控输液泵')}
{lab('unsafe', 'MR Unsafe', '明确禁止进入', '不得进入标签禁止的环境；<b>降低场强、限制 SAR 或签知情同意，都不能改变这个结论</b>。如部分旧式铁磁性动脉瘤夹')}
{lab('unk', '状态未确定', '标签无法核实', '年代或型号不清、无识别卡、性质不明的金属异物：<b>不得推定</b>为 Safe 或 Conditional，补充资料，确需检查时走高风险评估')}
{lab('sys', '非 MRI 条件系统', '完整系统不满足标签', '不同厂商或代际组件混搭、标签不匹配，及废弃、断裂或心外膜导线：<b>优先替代检查</b>，确需时由 MRI 医疗负责人会同专科按专项流程决策')}
</div>
''')

# ============================ 04 多学科 ============================
page('02', 'BEFORE · 检查前', '一个人看不全，要组队筛', '统一筛查流程 + 标准化知情告知', f'''
{rec(2, '建立<b>多学科协作</b>评估与筛查机制，由影像科及相关临床科室共同参与，对植入物患者实施统一的筛查流程与标准化知情告知。', ('4', 'C'))}
<div class="team"><div><b>MRI 医师</b></div><div><b>技师</b></div><div><b>护理人员</b></div><div><b>临床经治医师</b></div><div class="o"><b>按需邀请</b><span>心血管科 · 神经外科 · 耳鼻喉科</span></div></div>
<div class="steps4">
<div><em>1</em><h5>临床科室初评</h5><p>有源电子器械、MR Unsafe、非 MRI 条件者，填<b>《高风险患者临床科室确认单》</b>（附件 1）</p></div>
<div><em>2</em><h5>预约登记核查</h5><p>查近期诊疗记录和<b>植入物识别卡</b>：名称、型号、制造商、植入日期、部位</p></div>
<div><em>3</em><h5>逐项评估</h5><p>按标准化流程（附件 2）+ <b>风险评估表</b>（附件 3）</p></div>
<div><em>4</em><h5>知情告知</h5><p>高风险但获益大于风险：签<b>慎用知情同意书</b>，制定个性化应急预案</p></div>
</div>
{key('不能偷懒的一步', 'MR Unsafe、材质不明、非 MRI 条件但确需检查的患者，须<span class="hl">单独签署 MRI 检查慎用知情同意书</span>，<b>不得用常规 MRI 知情同意书替代</b>。', 'k')}
''')

# ============================ 05 伪影 ============================
page('03', 'BEFORE · 检查前', '伪影要提前预判', '金属会让局部磁场不均匀，掩盖关键结构', f'''
{rec(3, '检查前确认植入物<b>材质和部位</b>，结合制造商说明书及数据库信息，制定个性化扫描方案，减少伪影对图像质量和诊断的干扰。', ('5', 'D'))}
{fig('wide', '皮下 ICD 患者心脏 MRI：上排常规序列（Standard）出现明显伪影，下排宽带序列（Wideband）伪影被抑制。右为同一患者胸片。', SCMR, 'wid dark')}
<div class="tri">
<div><em>01</em><h5>信息确认</h5><p>按识别卡核对材质、部位、型号及 MRI 兼容参数</p></div>
<div><em>02</em><h5>方案制订</h5><p>参考说明书及 FDA 数据库；条件允许<b>优先 1.5 T</b>，调整 FOV、矩阵，用并行成像、压缩感知、AI 重建</p></div>
<div><em>03</em><h5>提前告知</h5><p>无法消除、可能影响关键区域的伪影，<b>检查前</b>告知患者和临床医师</p></div>
</div>
''')

# ============================ 06 DBS / 脑机接口 ============================
page('04', 'DEVICES · 常见植入物', '脑深部电刺激器与脑机接口', '一个有条件可做，一个暂不建议', f'''
{rec(4, '具备 3.0 T 兼容性的<b>脑深部电刺激器</b>可在 3.0 T 及以下场强检查，检查前测定<b>电极阻抗</b>并开启 <b>MRI 扫描模式</b>（2b · B）；<b>植入式脑机接口</b>目前缺乏系统性评估标准，<mark>不建议 MRI 检查</mark>（5 · D）。', ('2b/5', 'B/D'))}
{fig('dbs_a', '脑深部电刺激器患者术后 CT 三维重建：颅外导线和延长线走行差异很大，这正是射频加热风险因人而异的原因之一。', PLO, 'flex dark')}
{cols(key('脑深部电刺激器', '检查前由神经外科或专科医师<b>测阻抗、开 MRI 模式</b>；3.0 T 检查不建议使用 T2 加权序列；检查后确认阻抗稳定，无短路或断路。', 'y'),
      key('脑机接口', 'MRI 兼容性研究尚在预实验阶段。确需检查：多学科制定流程、获取新版兼容测试报告；首例或罕见型号请神经外科、生物医学工程专家参与，签慎用同意书。', 'k'))}
''')

# ============================ 07 人工耳蜗 ============================
page('05', 'DEVICES · 常见植入物', '人工耳蜗：小心磁铁移位', '1.5 T + 压缩绷带或固定器', f'''
{rec(5, '除常规筛查外，需告知患者检查中可能出现<b>疼痛、恶心、头晕或低血压</b>。外部组件含磁铁可能移位，如确需检查且获益大于风险，建议<mark>1.5 T 场强</mark>并使用<b>压缩绷带或固定器</b>。', ('2b', 'B'))}
<div class="side">
{fig('ci_b', '侧位颅骨 X 线：磁铁偏离接收线圈中心，提示磁铁脱位（后经证实）。', EAO, 'tall dark', '45% 50%')}
<div>
{big(('4/71', '', '1.5 T 检查后磁铁脱位需更换'), ('11~19.7', '%', '因疼痛终止检查'))}
{tb(['阶段', '要点'], [
    ['检查前', '耳鼻喉科与检查室共同评估；拆除语音处理器、发射线圈和外部磁铁；<span class="r">不可拆卸磁铁者不建议检查</span>'],
    ['检查中', '压缩绷带或固定器，降低移位风险'],
    ['检查后', '取下绷带，查看磁铁周围皮肤和线圈位置；有不适或声音感知改变，立即联系专科'],
], 'fc')}
</div></div>
''')

# ============================ 08 心脏电子器械 ============================
page('06', 'DEVICES · 常见植入物', '心脏电子器械：先看导线', '延长线、适配器、断裂导线，原则上不做', f'''
{rec(6, '存在<b>导线延长线、转接器、适配器或断裂导线</b>的心脏植入式电子器械患者，<mark>不建议 MRI 检查</mark>。如确需检查且获益远大于风险，严格限制场强和 SAR 值，并签慎用知情同意书。', ('5', 'D'))}
<div class="pair2">{fig('cied_c', '多导线系统胸片', SCMR, 'dark')}{fig('cied_b', '右位心经静脉系统', SCMR, 'dark')}</div>
{tb(['高风险情形', '原因'], [
    ['断裂导线、心外膜导线', '受射频诱导加热影响，增加<span class="r">心肌灼伤</span>风险'],
    ['植入 <b>&lt;6 周</b>的导线、被遗弃导线', '不宜检查，确需时严格风险收益评估'],
    ['发生器与扫描区域重叠', '不宜检查'],
], 'fc')}
{key('预约时就能查', '查阅术后胸部 X 线或 CT，确认有无延长线、适配器、断裂导线。<b>植入式心电监测仪</b>：检查前读取数据，扫描后清除非必要事件。', 'y')}
''')

# ============================ 09 泵 / 动脉瘤夹 / 眼内 ============================
page('07', 'DEVICES · 常见植入物', '泵、动脉瘤夹、眼内植入物', '三类都要先确认具体型号和材质', f'''
<div class="dev">
<div class="dh"><em>R07</em><h3>程控输液泵 / 鞘内泵</h3><span class="lv">5 · D</span></div>
<p>与临床医师共同评估；检查前按规范<b>关闭泵</b>，检查后<b>重新开启并验证</b>输注参数。半植入式鞘内泵取下外接镇痛泵和无损伤针后可检查；检查中持续监护，观察<span class="r">疼痛加剧、呼吸抑制</span>，防止戒断反应。</p>
</div>
<div class="dev">
<div class="dh"><em>R08</em><h3>颅内动脉瘤夹</h3><span class="lv">5 · D</span></div>
<p>明确制造商、型号和材质：<mark>铁磁性动脉瘤夹禁忌</mark>（可扭转移位，致血管壁破裂出血）；MR Safe 或 Conditional 可在 <b>3.0 T 及以下</b>检查，钛合金夹仍会有局部伪影。无法确定时查颅脑 X 线或 CT，没有就补拍。</p>
</div>
<div class="dev">
<div class="dh"><em>R09</em><h3>眼内异物与植入物</h3><span class="lv">5 · D</span></div>
<p><mark>眼内铁磁性异物与植入物禁止检查</mark>（视网膜撕裂、玻璃体积血、致热）；有兼容性且标注 Safe 或 Conditional 者可在 3.0 T 及以下检查。一定要<b>问外伤史</b>：有眼部异物或眼眶外伤史，查伤后眼眶 X 线或 CT，没做过就补做。</p>
</div>
{key('三类的共同点', '先查<b>电子病历、植入物识别卡或术式记录</b>，再看制造商说明书上的标签；信息不全时，用 X 线或 CT 补齐证据，<span class="hl">不凭经验推定</span>。', 'y')}
''')

# ============================ 10 特殊情况 ============================
page('08', 'BEFORE · 特殊场景', '四种特殊情况', '多发植入物、孕妇、无法自述、急诊', f'''
{rec(10, '体内<b>多发植入物</b>、<b>孕妇</b>以及<b>无法自主完成筛查</b>等患者，应采取替代信息确认与紧急检查的风险获益评估体系。', ('5', 'D'))}
<div class="g4">
<div><em>多发植入物</em><p>射频耦合会显著影响热效应。逐一核查每个植入物；植入物间保持间距 <b class="r">&gt;3 cm</b>；必要时向制造商要组合使用的验证数据</p></div>
<div><em>孕妇</em><p><b class="r">孕 12 周前不建议</b>；孕 14~40 周与妇产科共同评估获益远大于风险，签慎用同意书，<b>3.0 T 及以下、SAR ≤2 W/kg</b>，监测心率、血压、呼吸及胎心</p></div>
<div><em>无法自主筛查</em><p>认知障碍、儿童、老年人、用药镇定状态：由法定代理人、熟悉病史的家属、照护者或专科医师协助，专人核查既往病史与术式记录</p></div>
<div><em>急危重症</em><p>植入史不明又需紧急检查：申请医师、法定代理人、技师、护理人员共同评估；签慎用同意书，<b>严格限制场强与 SAR</b>，全程监测生命体征</p></div>
</div>
''')

# ============================ 11 四区 ============================
ZONE = '''<div class="zone">
<div class="z1"><b>Ⅰ 区</b><span>候诊区、公共走廊：无磁场风险。在这里完成核查表、金属与植入物核查、物品存放</span>
<div class="z2"><b>Ⅱ 区</b><span>过渡区（如更衣室）：严禁可移动铁磁性物品；Ⅰ、Ⅱ 区之间要有带锁的物理隔断，人员物品由 MRI 工作人员监督</span>
<div class="z3"><b>Ⅲ 区</b><span>控制室区域：门禁 + "Ⅲ区"标识，仅限经筛查的患者和工作人员；双重筛查后才能进</span>
<div class="z4"><b>Ⅳ 区</b><span>磁体间：受控投射物区域，门除转运外始终关闭</span></div></div></div></div></div>'''
page('09', 'BEFORE · 检查前准备', '四个区，一层比一层严', '体外金属物品：看一遍，再测一遍', f'''
{rec(11, '对所有进入 Ⅲ 区的患者及陪同人员实施<b>双重筛查</b>（视觉筛查 + 设备筛查），<mark>MR Unsafe 物品严禁进入 Ⅲ 区</mark>，严格落实场地分区管理。', ('5', 'D'))}
{ZONE}
<div class="tri">
<div><em>01</em><h5>视觉筛查</h5><p>观察患者和陪同人员的个人物品，找出金属等风险源</p></div>
<div><em>02</em><h5>设备筛查</h5><p>手持金属探测器或专用筛查设备二次确认</p></div>
<div><em>03</em><h5>至少两轮</h5><p>所有非紧急患者及陪同人员都要做；MR Safe 物品可进 Ⅲ 区</p></div>
</div>
''')

# ============================ 12 急救 + 程控 ============================
page('10', 'BEFORE · 检查前准备', '急救备好，器械先程控', '人和设备，都要在进磁体间之前就位', f'''
{rec(12, '在 <b>Ⅲ 区</b>配备 MRI 兼容抢救设备、急救药品及具有专业急救资质的人员，并<b>定期急救演练</b>。', ('5', 'D'))}
<div class="chk">
<div><b>设备</b><span>Ⅲ 区设抢救室：MRI 兼容心电监护仪、呼吸机、吸痰器 + 急救药品，定点放置、定期检查</span></div>
<div><b>人员</b><span>接受过高级心脏生命支持和经皮起搏培训；<span class="r">非兼容设备严禁进入磁体间</span></span></div>
<div><b>流程</b><span>掌握把患者从磁体间转移到 Ⅲ 区的标准流程</span></div>
<div><b>沟通</b><span>配备患者呼叫与对讲系统，异常时能及时传达</span></div>
</div>
{rec(13, '植入式电子器械患者，检查前<mark>必须</mark>由有资质的临床医师或程控工程师完成<b>程控准备</b>，检查后及时恢复原设置。', ('3b', 'B'))}
<div class="chk">
<div><b>程控评估</b><span>设置为 MRI 兼容模式，关闭部分监测功能，确认工作状态和参数</span></div>
<div><b>资料携带</b><span>带上 MRI 兼容性标签和程序控制单</span></div>
<div><b>自动功能</b><span>远程激活装置、定时器、MRI 自动模式转换：须在临床医师指导下、按制造商说明使用</span></div>
</div>
''')

# ============================ 13 摆位 + SAR ============================
page('11', 'DURING · 检查中', '摆位隔开，SAR 卡住', '射频灼伤，多半来自皮肤贴到了线圈或磁孔', f'''
{rec(14, '避免皮肤直接接触<b>线圈、导线及磁孔内壁</b>；心脏电子器械做心脏 MRI 可<b>足先进、双手上举</b>；俯卧位乳腺 MRI 若制造商未明确，经临床评估后优先 1.5 T。', ('5', 'D'))}
<div class="tri">
<div><em>隔</em><h5>软垫隔离</h5><p>肢体不交叉、不相互接触；偏瘫、意识障碍及用药镇定者约束固定</p></div>
<div><em>远</em><h5>足先进 + 双手上举</h5><p>拉开脉冲发生器与感兴趣区的距离，降发热、改善伪影</p></div>
<div><em>慎</em><h5>俯卧位</h5><p>1.5 T 下电极接触处功率可增 ≥1 dB，人工耳蜗可达 5 dB</p></div>
</div>
{rec(15, 'MRI 兼容性植入物 SAR 常规限值 <mark>≤2 W/kg</mark>；特殊电子器械及非兼容植入物，按说明书和共识限制 SAR、B1+RMS、场强、时长及序列类型。', ('2b', 'B'))}
{tb(['植入物', '场强 / 部位', 'SAR 限值'], [
    ['人工耳蜗', '1.5 T（体发射线圈）', '<b>≤1 W/kg</b>'],
    ['', '3.0 T（体发射线圈）', '<b class="r">≤0.5 W/kg</b>'],
    ['神经刺激器', '1.5 T 颅脑 · 1.5 T T2~7 椎体 · 1.5 T T8 及以下', '≤0.6 · ≤2.0 · ≤1.0 W/kg'],
    ['', '发射/接收头线圈 1.5 T · 3.0 T', '≤2 · ≤1 W/kg'],
], 'fc')}
<p class="note">序列：优先梯度回波或平面回波；心脏电子器械<b>避免 b‑SSFP</b>；脑深部电刺激器 3.0 T 不建议 T2 加权。检查中实时看 SAR 累积值，换序列或场强时重新确认限值。</p>
''')

# ============================ 14 监测与处置 ============================
page('12', 'DURING · 检查中', '分级盯人，异常立停', '"预防—监测—处置"闭环', f'''
{rec(16, '对高风险及未知风险患者实施生命体征与反应的<b>实时监测</b>，异常即<mark>立即终止</mark>；MR Safe 患者做视觉观察和语音沟通。', ('5', 'D'))}
<div class="lvl">
<div class="u"><div>{sym('unsafe', 70)}</div><p><b>MR Unsafe</b>由具备高级心脏生命支持资质的专业人员<b>全程陪同</b></p></div>
<div class="c"><div>{sym('cond', 70)}</div><p><b>MR Conditional</b>MRI 兼容监护仪持续监测心电、血氧、血压、呼吸</p></div>
<div class="s"><div>{sym('safe', 70)}</div><p><b>MR Safe</b>观察窗、摄像头、双向对讲；植入部位痛或热要马上说</p></div>
</div>
{tb(['情况', '表现', '处置（均先暂停检查、移至 Ⅲ 区、测生命体征）'], [
    ['人工耳蜗', '局部疼痛、肿胀、眩晕', '咨询是否移除磁体或局部镇痛；磁铁脱位立即复位'],
    ['电子器械故障', '无法维持正常功能', '紧急程控恢复基础功能，联系专科和程控师'],
    ['急性心脏事件', '心动过缓或过速、心搏骤停', '立即抢救，必要时心肺复苏和除颤，启动急救团队'],
    ['动脉瘤夹、眼内植入物、支架等', '局部灼伤或疼痛', '灼伤按烧伤流程处置；疼痛协助镇痛'],
], 'fc')}
''')

# ============================ 15 检查后 + 培训质控 ============================
page('13', 'AFTER · 检查后与持续改进', '做完不等于结束', '再程控、留观、随访，再加上培训和质控', f'''
{rec(17, '检查后在专科医师或程控师监护下完成<b>器械再程控</b>，恢复日常设置；参数有变化者 <mark>1~3 个月</mark>远程监测或门诊随访。', ('5', 'D'))}
<div class="tl3"><div><b>立即</b><span>程控复查：起搏阈值、阻抗、电池电压、感知功能；神经刺激器查阻抗</span></div><div><b>30 分钟</b><span>留观：迟发心律失常、局部疼痛、灼伤、神经功能变化；问头晕、心悸、肢体麻木</span></div><div><b>1~3 个月</b><span>参数有变化者随访，排除迟发阈值升高或电极损伤</span></div></div>
{rec(18, '建立专项培训体系，所有在岗人员通过<b>理论与实践考核</b>后方可独立上岗。', ('4', 'C'))}
{rec(19, '风险评估、知情同意与检查流程的质控贯穿全流程，定期召开质量分析会，持续改进。', ('5', 'D'))}
{big(('全覆盖', '', '植入物筛查完成率'), ('≥95', '%', 'MR Conditional 器械预程控执行率'), ('全覆盖', '', '检查中生命体征持续监测符合率'))}
''')

# ============================ 16 附件 2 流程 ============================
def bx(t, cls=''):
    return f'<div class="bx {cls}">{t}</div>'
FLOW = f'''<div class="flw">
<div class="fr">{bx('评估说明书<small>兼容性、型号、部位、时间</small>', 's')}{bx('风险分层筛查', 'm')}{bx('看近期病史 +<small>临床科室确认单</small>', 's')}</div>
<div class="fd"><span>高风险？</span></div>
<div class="fr2"><div class="fc">
<b class="yes">是</b>
{bx('与临床医师共评获益')}{bx('签慎用知情同意书<small>定应急预案</small>')}{bx('与临床陪检医师<small>共同核查</small>')}{bx('备急救设备<small>心电监护、除颤器</small>')}
</div><div class="fc mid">
{bx('验证特定条件<small>场强、SAR、扫描部位</small>', 'm')}{bx('符合 MRI 检查要求', 'm')}{bx('检查前准备<small>去金属、器械程控</small>', 'm')}{bx('检查中：严密观察生命体征', 'm k')}{bx('检查结束 → 专科程控复查 → 记录', 'm')}
</div><div class="fc">
<b class="no">否</b>
{bx('进一步风险评估与告知')}{bx('签 MRI 检查知情同意书')}{bx('技师和护理人员<small>再次核查</small>')}{bx('给予指导与摆位设计')}
</div></div>
<div class="fx">有变化 → 立即暂停检查、对应处理，并上报临床医师</div>
</div>'''+key('怎么读这张图', '中间一列是<b>每位患者都要走的主线</b>；高风险者走左列：与临床医师共评获益、签慎用同意书、陪检核查、备急救设备；非高风险者走右列：告知、签同意书、技师和护理人员再次核查、摆位设计。检查结束后由专科对器械做<b>程控复查</b>并记录。', 'y')
page('A2', 'APPENDIX · 附件 2', '标准化检查流程', '共识附件 2 流程图重绘，箭头自上而下', FLOW)

# ============================ 17 附件 1 & 3 ============================
def ck(*xs):
    return '<div class="ck">' + ''.join(f'<span>□ {x}</span>' for x in xs) + '</div>'
page('<span style="font-size:96px;letter-spacing:-3px">A1·3</span>', 'APPENDIX · 附件 1 / 3', '检查前要填好两张表', '临床科室确认单 + 植入物风险评估表（要点重排）', f'''
<div class="form"><div class="fh"><b>附件 1</b>高风险患者 MRI 检查临床科室确认单<small>由临床科室填写、临床医师签字</small></div>
<div class="frw"><em>植入情况</em><span>植入部位 · 植入时间</span></div>
<div class="frw"><em>材质标签</em>{ck('MR Safe', 'MR Conditional', 'MR Unsafe', '非 MRI 条件系统')}</div>
<div class="frw"><em>高风险组件</em>{ck('延长线、废弃导线', '适配器', '器械与标签不匹配', '不兼容组件')}</div>
<div class="frw"><em>自动管理功能</em>{ck('激活器', '定时器', '自动模式转换（有/无时间窗）')}</div>
<div class="frw"><em>程控时间</em><span>定时器或自动转换起止时间 · MRI 时起搏模式 · 基础频率（次/min）</span></div>
<div class="frw"><em>结论</em>{ck('同意接受 MRI 检查', '不同意')}</div>
</div>
<div class="form"><div class="fh"><b>附件 3</b>体内植入物患者 MRI 检查风险评估表<small>患者本人勾选、签名</small></div>
<div class="frw"><em>基本信息</em><span>来源（门诊/急诊/体检/住院）· 检查项目 · 体重 · 身高</span></div>
<div class="frw"><em>{sym('safe', 34)} Safe</em><span>骨科内固定、人工关节、心脏支架、人工瓣膜、颅内动脉瘤夹、无源机械泵</span></div>
<div class="frw"><em>{sym('cond', 34)} Conditional</em><span>心脏植入式电子器械、人工耳蜗、脑深部电刺激器、迷走神经刺激器</span></div>
<div class="frw"><em>{sym('unsafe', 34)} Unsafe</em><span>动脉瘤夹、人工耳蜗、骨科内固定、眼内植入物、电子器械（按型号）</span></div>
<div class="frw"><em>{sym('sys', 34)} 无标签</em><span>延长线、适配器、断裂或废弃导线、器械与标签不匹配</span></div>
<div class="frw"><em>每类都填</em><span>术式时间 · 部位（颅脑/颈/胸/腹/四肢）· 植入物说明书</span></div>
</div>
<p class="note">表单内容依据共识附件 1、3 重新排版，仅提取要点；实际使用请以原文附件为准。</p>
''')

# ============================ 18 总结 ============================
SUM = [('标签', '5 类：Safe / Conditional / Unsafe / 未确定 / 非 MRI 条件系统；不凭材质猜'),
       ('协作', '多学科筛查；高风险单独签慎用知情同意书'),
       ('伪影', '查材质与部位，优先 1.5 T，提前告知'),
       ('器械', '脑机接口暂不建议；耳蜗 1.5 T + 绷带；导线异常原则上不做'),
       ('禁忌', '铁磁性动脉瘤夹、眼内铁磁性异物'),
       ('特殊', '多发植入物间距 >3 cm；孕 12 周前不建议'),
       ('场地', '四区管理，Ⅲ 区前双重筛查'),
       ('准备', 'Ⅲ 区急救配置；电子器械检查前程控'),
       ('检查中', '隔开线圈和磁孔；SAR 常规 ≤2 W/kg；分级监测，异常立停'),
       ('检查后', '立即程控复查，留观 30 分钟，1~3 个月随访'),
       ('持续', '考核上岗；筛查全覆盖、预程控 ≥95%')]
page('∑', 'SUMMARY · 总结', '一张卡记住全篇', '收藏这一张就够了', '<div class="sum">' + ''.join(
    f'<div><em>{a}</em><p>{b}</p></div>' for a, b in SUM) + '</div>')

CSS = '''
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Regular.otf);font-weight:400}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Medium.otf);font-weight:500}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Bold.otf);font-weight:700}
@font-face{font-family:S;src:url(file://{FONTS}/NotoSansSC-Black.otf);font-weight:900}
:root{--k:#111;--y:#ffd60a;--r:#e4002b;--g:#00a651;--sub:#555;--hair:#d9d9d9;--pale:#f4f4f2}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#999;font-family:S,sans-serif;color:var(--k)}
.card{width:1080px;height:1440px;background:#fff;display:flex;flex-direction:column;overflow:hidden;position:relative;font-size:calc(28px*var(--fs,1));line-height:1.55;--fs:1}
.hd{background:var(--k);color:#fff;padding:40px 60px 34px}
.hrow{display:flex;justify-content:space-between;font-size:20px;font-weight:700;letter-spacing:3px;color:var(--y)}
.pg{font-variant-numeric:tabular-nums;color:#fff;letter-spacing:1px}
.hmain{display:flex;align-items:flex-end;gap:30px;margin-top:18px}
.hno{font-size:150px;font-weight:900;line-height:.82;color:var(--y);letter-spacing:-6px;flex:none}
.ht h1{font-size:58px;font-weight:900;line-height:1.15;letter-spacing:-1px}
.ht p{font-size:25px;color:#bdbdbd;margin-top:8px;line-height:1.4}
.haz{height:18px;background:repeating-linear-gradient(-45deg,var(--y) 0 22px,var(--k) 22px 44px);flex:none}
main{flex:1;display:flex;flex-direction:column;gap:18px;padding:30px 60px 0;min-height:0}
footer{font-size:15px;color:#888;margin:14px 60px 30px;border-top:3px solid var(--k);padding-top:10px;line-height:1.45}
footer b{color:var(--k)}
b{font-weight:700}
mark{background:var(--y);color:inherit;font-weight:700;padding:0 4px}
.hl{background:var(--y);font-weight:700;padding:0 3px}
.r{color:var(--r);font-weight:700}
.note{font-size:.78em;color:#444;line-height:1.55}
/* 推荐意见 */
.rec{display:flex;gap:22px;border-top:6px solid var(--k);padding-top:14px}
.rn{font-size:64px;font-weight:900;line-height:.9;letter-spacing:-3px;flex:none;width:118px}
.rb p{font-size:1em;line-height:1.58;font-weight:500}
.lv{display:inline-block;margin-top:6px;font-size:.62em;font-weight:700;background:var(--k);color:var(--y);padding:2px 12px;letter-spacing:1px}
/* 要点框 */
.key{padding:18px 24px;border:4px solid var(--k)}
.key h4{font-size:.72em;letter-spacing:3px;font-weight:900;margin-bottom:6px}
.key.y{background:var(--y);border-color:var(--y)}
.key.k{background:var(--k);color:#fff;border-color:var(--k)}.key.k h4{color:var(--y)}.key.k .hl{color:var(--k)}
/* 表 */
.tb{width:100%;border-collapse:collapse;font-size:.84em;line-height:1.5;border-top:6px solid var(--k);border-bottom:3px solid var(--k)}
.tb th{text-align:left;font-weight:900;font-size:.84em;padding:9px 12px;border-bottom:3px solid var(--k);letter-spacing:1px}
.tb td{padding:10px 12px;vertical-align:top;border-bottom:1px solid var(--hair)}
.tb tr:last-child td{border-bottom:0}
.tb.fc td:first-child{font-weight:900;white-space:nowrap}
/* 三栏 */
.tri{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-top:6px solid var(--k)}
.tri>div{padding:14px 18px 14px 0}.tri>div+div{padding-left:18px;border-left:3px solid var(--k)}
.tri em{font-style:normal;font-size:54px;font-weight:900;line-height:1;display:block;color:var(--k);-webkit-text-stroke:0}
.tri h5{font-size:.9em;font-weight:900;margin:6px 0 4px}
.tri p{font-size:.78em;line-height:1.5}
/* 大数字 */
.big{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;border-top:6px solid var(--k);border-bottom:3px solid var(--k)}
.big>div{padding:14px 18px 14px 0}.big>div+div{padding-left:22px;border-left:3px solid var(--k)}
.big b{display:block;font-size:76px;font-weight:900;line-height:1;letter-spacing:-3px}
.big small{font-size:32px;margin-left:4px;letter-spacing:0}
.big span{font-size:.76em;color:var(--sub);display:block;margin-top:6px;line-height:1.4}
/* 图 */
.fig{flex:none}
.fig .fi{overflow:hidden;background:var(--k)}
.fig img{width:100%;height:100%;object-fit:cover;display:block}
.fig.dark img{object-fit:contain}
.fig.flex .fi{height:min(var(--fh,300px),520px)}
.fig.wid .fi{height:345px}
.fig figcaption{font-size:.68em;color:#333;line-height:1.5;margin-top:8px;border-left:6px solid var(--y);padding-left:12px}
.fig figcaption i{display:block;font-style:normal;color:#888;font-size:.9em}
.side{display:grid;grid-template-columns:420px 1fr;gap:26px;align-items:start}
.fig.tall .fi{height:min(var(--fh,600px),640px);min-height:420px}
.side>div{display:flex;flex-direction:column;gap:18px}
.pair2{display:grid;grid-template-columns:1fr 1fr;gap:16px}.pair2 .fi{height:min(var(--fh,300px),400px)}
.cols{display:grid;gap:18px}.cols.c2{grid-template-columns:1fr 1fr}.cols>div>.key{height:100%}
/* 标签 */
.labs{display:flex;flex-direction:column;border-top:6px solid var(--k)}
.lab{display:flex;gap:22px;align-items:center;padding:12px 0;border-bottom:2px solid var(--k)}
.ls{flex:none;width:96px;display:flex;justify-content:center}
.lab h5{font-size:1em;font-weight:900;line-height:1.2}.lab h5 small{font-size:.66em;font-weight:500;color:var(--sub);margin-left:12px}
.lab p{font-size:.78em;line-height:1.5;margin-top:3px}
/* 团队 & 步骤 */
.team{display:grid;grid-template-columns:repeat(4,1fr) 1.6fr;gap:8px}
.team>div{background:var(--k);color:#fff;padding:16px 12px;text-align:center;font-size:.86em}
.team>div.o{background:var(--y);color:var(--k)}.team span{display:block;font-size:.76em;margin-top:2px}
.steps4{display:grid;grid-template-columns:repeat(4,1fr);border-top:6px solid var(--k)}
.steps4>div{padding:12px 14px 12px 0}.steps4>div+div{padding-left:14px;border-left:3px solid var(--k)}
.steps4 em{font-style:normal;font-size:60px;font-weight:900;line-height:1;display:block}
.steps4 h5{font-size:.86em;font-weight:900;margin:4px 0}.steps4 p{font-size:.74em;line-height:1.5}
/* 设备三段 */
.dev{border-top:6px solid var(--k);padding-top:12px}
.dh{display:flex;align-items:center;gap:18px;margin-bottom:8px}
.dh em{font-style:normal;background:var(--y);font-weight:900;font-size:1.1em;padding:2px 14px}
.dh h3{font-size:1.3em;font-weight:900;flex:1}
.dev p{font-size:.92em;line-height:1.65}
.g4{display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:6px solid var(--k)}
.g4>div{padding:16px 20px 18px 0;border-bottom:3px solid var(--k)}.g4>div:nth-child(even){padding-left:20px;border-left:3px solid var(--k)}
.g4 em{font-style:normal;font-weight:900;font-size:1.25em;display:inline-block;background:var(--k);color:var(--y);padding:2px 14px;margin-bottom:8px}
.g4 p{font-size:.86em;line-height:1.6}
/* 四区 */
.zone{font-size:.74em;line-height:1.45}
.zone b{display:block;font-size:1.25em;font-weight:900}
.zone>div,.zone div div{padding:14px 18px 16px}
.z1{background:#f1f1ef;border:3px solid var(--k)}.z2{background:#e2e2df;margin-top:10px}.z3{background:var(--y);margin-top:10px}.z4{background:var(--k);color:#fff;margin-top:10px}
.z4 b{color:var(--y)}
/* 清单 */
.chk{display:flex;flex-direction:column;border-top:3px solid var(--k)}
.chk>div{display:flex;gap:20px;padding:9px 0;border-bottom:1px solid var(--hair);align-items:baseline}
.chk b{flex:none;width:150px;font-weight:900}.chk span{font-size:.84em;line-height:1.5}
/* 监测分级 */
.lvl{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.lvl>div{display:flex;gap:12px;align-items:center;padding:12px;border:3px solid var(--k)}
.lvl p{font-size:.74em;line-height:1.45}.lvl p b{display:block;font-size:1.15em}
.lvl .u{border-color:var(--r)}.lvl .c{background:var(--y);border-color:var(--y)}.lvl .s{border-color:var(--g)}
.tl3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.tl3>div{background:var(--pale);padding:12px 14px;border-top:6px solid var(--k)}
.tl3 b{display:block;font-size:1.2em;font-weight:900}.tl3 span{font-size:.74em;line-height:1.5;display:block}
.tl3>div:first-child{background:var(--y)}
/* 流程图 */
.flw{display:flex;flex-direction:column;gap:14px;font-size:.8em}
.bx{border:3px solid var(--k);padding:8px 10px;text-align:center;font-weight:700;line-height:1.3;background:#fff;position:relative}
.bx small{display:block;font-weight:400;font-size:.82em;color:#444;margin-top:2px}
.bx.m{background:var(--k);color:#fff}.bx.m small{color:#ccc}.bx.k{background:var(--y);color:var(--k);border-color:var(--y)}.bx.k small{color:#333}
.fr{display:grid;grid-template-columns:1fr 1.1fr 1fr;gap:14px;align-items:center}
.fd{display:flex;justify-content:center}.fd span{background:var(--y);font-weight:900;padding:8px 40px;transform:skewX(-14deg);font-size:1.15em}
.fr2{display:grid;grid-template-columns:1fr 1.1fr 1fr;gap:14px}
.fc{display:flex;flex-direction:column;gap:22px}
.fc .bx:not(:last-child):after{content:"↓";position:absolute;left:50%;bottom:-20px;transform:translateX(-50%);font-size:18px;line-height:1;color:var(--k);font-weight:900}
.fc.mid .bx:not(:last-child):after{color:var(--k)}
.yes,.no{display:block;text-align:center;font-weight:900;font-size:1.1em;background:var(--k);color:var(--y);padding:2px 0}
.no{background:#666;color:#fff}
.fx{background:var(--r);color:#fff;font-weight:900;text-align:center;padding:10px;font-size:1.05em}
/* 表单 */
.form{border:4px solid var(--k)}
.fh{background:var(--k);color:#fff;padding:10px 16px;font-weight:700;font-size:.9em}
.fh b{background:var(--y);color:var(--k);padding:0 10px;margin-right:12px}
.fh small{font-weight:400;color:#bbb;font-size:.8em;margin-left:14px}
.frw{display:flex;border-top:1px solid var(--hair);font-size:.74em;line-height:1.45}
.frw em{font-style:normal;font-weight:900;flex:none;width:190px;padding:8px 12px;background:var(--pale);display:flex;align-items:center;gap:8px}
.frw>span,.frw .ck{padding:8px 12px}
.ck{display:flex;flex-wrap:wrap;gap:4px 22px}
/* 总结 */
.sum{display:flex;flex-direction:column;border-top:6px solid var(--k);border-bottom:6px solid var(--k)}
.sum>div{display:flex;gap:20px;align-items:baseline;padding:12px 0;border-bottom:2px solid var(--k)}
.sum>div:last-child{border-bottom:0}
.sum em{font-style:normal;font-weight:900;flex:none;width:110px;background:var(--y);text-align:center;font-size:.92em;padding:1px 0}
.sum p{font-size:.95em;line-height:1.5}
/* 封面 */
.cover{background:var(--k);color:#fff;padding:52px 60px 40px}
.cv-img{position:absolute;right:0;top:0;width:560px;height:1060px;opacity:.5}
.cv-img img{width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.15)}
.cv-img:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,var(--k) 0%,rgba(17,17,17,.2) 45%,rgba(17,17,17,0) 70%),linear-gradient(0deg,var(--k) 0%,rgba(17,17,17,0) 30%)}
.cv-top{position:relative;display:flex;justify-content:space-between;font-size:21px;font-weight:700;letter-spacing:3px;color:var(--y);border-bottom:4px solid var(--y);padding-bottom:14px}
.cv-mri{position:relative;font-size:220px;font-weight:900;line-height:.86;letter-spacing:-10px;color:var(--y);margin-top:36px}
.cv-t{position:relative;font-size:76px;font-weight:900;line-height:1.12;letter-spacing:-3px;margin-top:30px}
.cv-sub{position:relative;font-size:30px;color:#cfcfcf;margin-top:22px;line-height:1.45}
.cv-sym{position:relative;display:flex;gap:46px;margin-top:40px}
.cv-sym>div{display:flex;flex-direction:column;align-items:center;gap:10px;font-size:22px;font-weight:700}
.cv-sym .safe{}
.cvh{position:absolute;left:0;right:0;top:1000px}
.cv-stat{position:absolute;left:60px;right:60px;top:1044px;display:grid;grid-template-columns:repeat(4,1fr)}
.cv-stat>div{padding:8px 0}.cv-stat>div+div{padding-left:22px;border-left:3px solid #444}
.cv-stat b{display:block;font-size:84px;font-weight:900;line-height:1;color:var(--y);letter-spacing:-3px}
.cv-stat span{font-size:22px;color:#cfcfcf}
.cv-cap{position:absolute;left:60px;right:60px;bottom:96px;font-size:16px;color:#8a8a8a}
.cv-foot{position:absolute;left:60px;right:60px;bottom:30px;font-size:15px;color:#8a8a8a;line-height:1.45;border-top:2px solid #333;padding-top:10px}
'''.replace('{FONTS}', FONTS)
total = len(CARDS)
html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, (cls, b) in enumerate(CARDS, 1):
    html += f'<section class="card {cls}">' + b.replace('{N}', f'{i:02d} / {total:02d}') + '</section>'
open(os.path.join(OUT, 'cards.html'), 'w').write(html + '</body></html>')
print('cards', total)
