#!/usr/bin/env python3
"""《一降温就关节疼，关节真的能预报天气吗？》推文正文生成（文献综述型科普）。

用法：python3 tools/make_figs.py <字体目录> images && python3 build.py → article_body.html 和 preview.html
数字均已按 PubMed 摘要 / PMC 原文核对。
"""
import pathlib

HERE = pathlib.Path(__file__).parent

# ---------- 样式（公众号会过滤 <style> 和 class，只能用内联样式） ----------
NAVY = "#1F3A5F"
RED = "#AB1942"
BLUE = "#3E7CB1"
GREEN = "#2E8B57"
TEXT = "#333333"
P_STYLE = f"margin:0 0 16px;font-size:15px;line-height:1.8;letter-spacing:0.5px;color:{TEXT};text-align:justify;"


def p(html, extra=""):
    return f'<p style="{P_STYLE}{extra}">{html}</p>'


def b(t):
    return f'<strong style="color:#000;">{t}</strong>'


def red(t):
    return f'<strong style="color:{RED};">{t}</strong>'


def blue(t):
    return f'<strong style="color:{BLUE};">{t}</strong>'


def hl(t):
    """黄色荧光笔高亮"""
    return f'<span style="background-color:#FFF1A8;padding:0 2px;font-weight:bold;color:#000;">{t}</span>'


def wave(t, c=RED):
    """波浪线"""
    return (f'<span style="text-decoration:underline wavy {c};-webkit-text-decoration:underline wavy {c};'
            f'text-decoration-line:underline;text-decoration-style:wavy;text-decoration-color:{c};text-underline-offset:4px;">{t}</span>')


def h2(no, t):
    return (
        '<section style="margin:40px 0 20px;text-align:center;">'
        f'<p style="margin:0;font-size:13px;letter-spacing:3px;color:{RED};font-weight:bold;">PART {no}</p>'
        f'<p style="margin:6px 0 0;font-size:19px;line-height:1.5;font-weight:bold;color:{NAVY};">{t}</p>'
        f'<p style="margin:10px auto 0;width:40px;height:3px;background-color:{RED};line-height:3px;font-size:0;">&nbsp;</p>'
        '</section>'
    )


def h3(t):
    return (f'<p style="margin:28px 0 14px;font-size:16px;line-height:1.6;font-weight:bold;color:{NAVY};'
            f'border-left:4px solid {RED};padding-left:10px;">{t}</p>')


def box(title, inner, color=NAVY, bg="#F2F6FA"):
    return (
        f'<section style="margin:0 0 20px;padding:14px 16px;background-color:{bg};border-radius:8px;border:1px solid {color}33;">'
        f'<p style="margin:0 0 10px;font-size:15px;font-weight:bold;color:{color};">{title}</p>{inner}</section>'
    )


def ul(items, color=RED, size=15):
    return "".join(
        f'<p style="margin:0 0 8px;padding-left:1.2em;text-indent:-1.2em;font-size:{size}px;line-height:1.75;color:{TEXT};">'
        f'<span style="color:{color};">●</span>&nbsp;{i}</p>' for i in items)


def quote(t):
    return (f'<blockquote style="margin:0 0 20px;padding:14px 16px;border-left:4px solid {RED};background-color:#FBF1F3;">'
            f'<p style="margin:0;font-size:15px;line-height:1.8;color:#444;">{t}</p></blockquote>')


def table(head, rows, widths=None, hl_col=None):
    th = "".join(
        f'<th style="border:1px solid #d5dce3;background-color:{NAVY};padding:7px 5px;font-size:13px;line-height:1.5;color:#fff;text-align:center;font-weight:bold;'
        f'{"width:" + widths[i] + ";" if widths else ""}">{h}</th>' for i, h in enumerate(head))
    body = ""
    for k, r in enumerate(rows):
        bg = "#F7F9FB" if k % 2 else "#FFFFFF"
        tds = "".join(
            f'<td style="border:1px solid #d5dce3;background-color:{bg};padding:7px 6px;font-size:13px;line-height:1.6;color:{TEXT};vertical-align:middle;'
            f'{"font-weight:bold;color:#000;" if i == 0 else ""}">{c}</td>' for i, c in enumerate(r))
        body += f"<tr>{tds}</tr>"
    return f'<table style="width:100%;border-collapse:collapse;margin:0 0 8px;"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'


def img(n, caption=None, src=None):
    html = (f'<p style="margin:0 0 6px;text-align:center;"><img src="{src or f"images/img{n:02d}.jpg"}" alt="图{n}" '
            'style="width:100%;max-width:100%;height:auto;display:block;margin:0 auto;"></p>')
    if caption:
        html += f'<p style="margin:0 0 22px;font-size:12px;line-height:1.6;color:#888;text-align:center;">▲ 图{n}　{caption}</p>'
    return html


def tcap(t):
    return f'<p style="margin:0 0 22px;font-size:12px;line-height:1.6;color:#888;text-align:center;">▲ {t}</p>'


def small(t):
    return f'<p style="margin:0 0 10px;font-size:12px;line-height:1.65;color:#888;">{t}</p>'


# ---------- 正文 ----------
parts = []
A = parts.append

A(quote('“医生，我这膝盖比天气预报还准。一降温、快下雨，它就开始疼。”'))
A(p(f'在骨科和康复科，这句话几乎每个冬天都能听到。欧洲六国的一项调查里，{red("67.2%")} 的老年骨关节炎患者认为天气会影响自己的关节疼痛，而且这些人平时的疼痛也更重。'))
A(img(1, '自觉天气敏感的比例与两组平均疼痛（编者根据原文数据绘制）'))
A(p(f'那么，这是{b("真实的生理现象")}，还是{b("一种错觉")}？低温、潮湿、气压，到底哪个更“可疑”？关节又能不能真的{b("预报天气")}？'))
A(p(f'这篇文章按证据从强到弱，梳理了国内外十余项研究。先说结论：{wave("答案并不是简单的“是”或“不是”。")}'))

A(box('⏱ 30 秒看结论', ul([
    f'{b("有关联，但很弱")}：部分骨关节炎患者的疼痛程度与气温、气压有关（2023 Meta 分析）',
    f'{b("多数人不会被“触发”")}：看疼痛发作风险，膝痛、腰痛、类风湿关节炎都没有稳定关联（2024 Meta 分析）',
    f'{b("个体差异很大")}：真正对气温敏感的约 {red("1/10")}，而且有人怕冷、有人怕热',
    f'{b("能感觉，不能预报")}：疼痛可能对天气敏感，但没有证据表明关节能可靠地预测天气',
    f'{b("天冷别停练")}：保暖只是辅助，{hl("运动治疗才是骨关节炎管理的核心")}',
]), color=RED, bg="#FBF1F3"))

# PART 1
A(h2('01', '天气真的会影响关节疼痛吗？<br>两篇“打架”的 Meta 分析'))
A(h3('2023 年：支持“越冷越疼”'))
A(p(f'上海中医药大学附属曙光医院等团队在 Annals of Medicine 发表的系统综述，纳入 14 项观察性研究，其中 {b("13 项")}报告至少一种气象因素与骨关节炎疼痛有关。定量合并后：'))
A(ul([f'{blue("气温")}：r = −0.36，{b("气温越低，疼痛越重")}',
      f'{red("气压")}：r = 0.35，气压越高，疼痛越重',
      f'相对湿度：r = 0.086，几乎没有关联']))
A(img(2, '2023 年 Meta 分析的合并相关系数（编者根据原文数据绘制）'))
A(box('⚠️ 读数据时注意', ul([
    f'纳入 14 项研究，但真正用于气温、气压合并的{red("各只有 3 项")}，湿度 5 项',
    f'r = −0.36 是{b("相关系数")}，{wave("不是“降温后疼痛增加 36%”")}，更不能证明寒冷损伤关节',
    '原文湿度结果的 Fisher Z 值显著，但换算后的 r 置信区间跨过 0，两处表述并不一致',
], color=NAVY, size=14)))

A(h3('2024 年：多数疾病看不到稳定的“触发”'))
A(p(f'悉尼大学 Ferreira、Hunter 团队只纳入{b("病例交叉研究")}：同一个人在“疼痛发作的那几天”和“没发作的对照日”之间比较天气，相当于{hl("每个人都和自己比")}，能排除性别、遗传等不随时间变化的因素。'))
A(table(['研究规模', '数字'], [
    ['纳入研究', '11 项病例交叉研究'], ['参与者', '15,315 人'], ['疼痛发作等事件', '28,010 次'], ['对照时段', '102,536 个']], widths=['45%', '55%']))
A(tcap('2024 年 Meta 分析的规模'))
A(table(['疾病', '与天气的关系'], [
    ['膝关节痛', '未发现关联'], ['下腰痛', '未发现关联'], ['类风湿关节炎', '未发现关联'],
    ['髋关节痛', '作者结论：天气不像是危险因素'],
    ['痛风', f'{red("高温 + 低湿度")}：发作风险 OR 2.04（95% CI 1.26–3.30）']], widths=['35%', '65%']))
A(tcap('2024 年 Meta 分析的主要结果'))
A(p(f'有意思的是唯一“阳性”的痛风，恰恰是{b("又热又干")}时更容易发作，{wave("说明并不是所有关节病都“越冷越疼”。")}'))

A(h3('两篇为什么结论不同？'))
A(table(['', '2023 年 Meta', '2024 年 Meta'], [
    ['研究对象', '骨关节炎', '多种肌骨疾病'],
    ['看什么', '平时的<b>疼痛程度</b>', '疼痛<b>新发或加重</b>的风险'],
    ['研究设计', '多种观察性研究', '只纳入病例交叉研究'],
    ['统计指标', '相关系数 r', '比值比 OR'],
    ['结论', '部分天气因素与疼痛相关', '多数疾病无稳定短期触发']], widths=['22%', '39%', '39%']))
A(tcap('编者整理'))
A(box('💡 一句话理解', p(f'两篇回答的其实是{b("不同的问题")}：{hl("天气可能影响某些人平时疼得多一点还是少一点，但不一定会“引爆”一次明显的疼痛发作。")}', 'margin:0;'), color=NAVY))

# PART 2
A(h2('02', '哪种天气最“可疑”？<br>不是寒冷，而是潮湿'))
A(h3('英国 2658 人的手机打卡研究'))
A(p(f'英国曼彻斯特大学的“Cloudy with a Chance of Pain”（多云，有可能疼痛）项目，让慢性疼痛患者用手机每天记录疼痛，再自动匹配当地天气。App 有 1.3 万多人下载，最终 {b("2658 人")}进入分析，研究持续 15 个月，结果发表在 npj Digital Medicine。'))
A(img(3, '各气象因素与疼痛加重的关联（编者根据原文数据绘制）'))
A(p(f'结果有点出人意料：与疼痛加重相关的是{red("湿度高、风大、气压低")}，而{wave("气温和降雨本身并不显著", BLUE)}。考虑情绪和活动量后，湿度和气压的关联仍然存在。'))
A(p(f'但效应很小。作者估算，{b("最“糟糕”的天气组合")}（如 9 ℃、湿度 88%、风速 9.5 m/s、气压 988 hPa）比普通的一天，疼痛事件的几率也只{red("高出 20% 多一点")}。参与者入组前最常怀疑的“元凶”是雨天和寒冷，这和数据并不一致。'))

A(h3('BMJ：155 万老人，下雨天就诊并没有更多'))
A(p(f'哈佛医学院团队用美国 Medicare 数据，分析了 2008–2012 年 {b("1,552,842 名")} 65 岁以上老人的 {b("11,673,392 次")}门诊。'))
A(img(5, '下雨天与不下雨天，关节痛或背痛相关门诊占比（编者根据原文数据绘制）'))
A(p(f'校正后雨天 6.35%、非雨天 6.39%，{b("雨天反而略低")}，差异小到没有临床意义。不过要注意，这项研究统计的是{b("就诊行为")}，不是每天的疼痛感受，疼了不一定当天去医院。'))

# PART 3
A(h2('03', '为什么有人特别“准”？<br>天气敏感是少数人的事'))
A(h3('6213 人的再分析：约 1/10 对气温敏感'))
A(p(f'同一项目的研究者在 2022 年换了个角度：不看“平均”，而是用统计模型找出{b("每个人")}是不是对天气敏感。校正年龄、性别、对天气的信念、情绪和活动量后：'))
A(img(4, '统计模型判定的天气敏感比例（编者根据原文数据绘制）'))
A(ul([f'对{b("气温")}敏感的约 {red("1/10")}（11%）：其中 6.3% 越冷越疼，{red("4.7% 却是越热越疼")}',
      f'对湿度敏感约 1/25，对风速约 3/100，对气压约 1/50',
      f'{wave("大多数人看不出明确的天气敏感性")}']))
A(p(f'这就解释了临床上的“矛盾”：同样是膝骨关节炎，有人一变天就疼，有人毫无感觉。'))

A(h3('“自觉敏感”和“统计上敏感”不是一回事'))
A(p(f'开头提到的 67.2% 是{b("自我报告")}；而统计模型测出来的只有一成左右。两者差距这么大，可能和人的{b("记忆方式")}有关。'))
A(p(f'1996 年，医生 Redelmeier 和认知心理学家 Tversky 在 PNAS 发表研究：追踪 18 名关节炎患者一年多，{b("没有发现")}疼痛与天气有统计学关联；另一组 97 名大学生则在完全随机的数据里也“看出”了规律。'))
A(table(['当天情况', '大脑怎么记'], [
    ['下雨，膝盖疼', f'{red("印象深刻")}：“果然又准了”'],
    ['下雨，膝盖不疼', '容易忘掉'],
    ['晴天，膝盖疼', '归因于“累着了”'],
    ['晴天，膝盖不疼', '根本不会注意']], widths=['40%', '60%']))
A(tcap('选择性记忆如何强化“天气–疼痛”联想（编者整理）'))
A(p(f'需要强调：{hl("认知偏差存在，不代表患者的疼是“装的”或“想出来的”")}，也不能排除少数人确实对天气敏感。'))

# PART 4
A(h2('04', '更多研究一览'))
A(table(['地区·年份', '研究对象', '主要发现'], [
    ['美国 2007', '200 名膝骨关节炎', '气压变化、气温与疼痛独立相关'],
    ['欧洲六国 2015', '810 名老年骨关节炎', '湿度与疼痛有关，<b>天冷时更明显</b>；相邻两天的天气变化无关'],
    ['澳大利亚 2016', '171 名膝骨关节炎（病例交叉）', '气温、湿度、气压、降雨均与膝痛加重<b>无关</b>'],
    ['澳大利亚 2021', '129 名髋骨关节炎（病例交叉）', '只有前 72 小时的<b>日内温差</b>与疼痛加重有关'],
    ['日本 2014', '2131 名类风湿，23,064 次评估', '气压越低，滑膜炎（关节肿胀）越明显'],
    ['法国 2025', '377 名手骨关节炎', '疼痛、僵硬、功能与天气基本无关，仅零星压痛指标有关'],
    ['Meta 2026', '8 项类风湿研究', '疼痛与天气无总体关联；压痛、肿胀关节数仅有极弱相关（r≈−0.08）']], widths=['22%', '33%', '45%']))
A(tcap('编者根据各研究摘要整理'))
A(p(f'可以看到：{wave("研究越大、设计越严格，“天气触发疼痛”的证据越弱")}；但“部分人、部分天气、部分部位”有关联的信号，也一直没有消失。2026 年的一篇综述把天气定位为{b("背景调节因素")}，而不是决定症状的主要因素。'))

# PART 5
A(h2('05', '天冷时为什么会更疼？<br>可能的机制'))
A(img(6, '天气相关关节疼痛的可能机制（编者整理绘制，多为假说或间接证据）'))
A(h3('① 外周：冷刺激与痛觉'))
A(p(f'人体有感受冷的离子通道（如 TRPM8、TRPA1）。2025 年 PAIN 杂志一项 36 人的随机交叉试验发现：同时阻断这些通道和两种钠通道后，冷痛{b("阈值")}下降了 5.8 ℃，但 3 ℃ 冷刺激引起的疼痛{b("并没有明显减轻")}。说明冷痛机制比想象中复杂，{wave("也不能直接推到“降温引起骨关节炎疼痛”。", BLUE)}'))
A(h3('② 神经：已经敏化的关节更“怕”变化'))
A(p(f'2004 年日本名古屋大学的大鼠实验：把气压降低 20 mmHg、温度降低 7 ℃（都在自然波动范围内），{b("关节炎大鼠")}的痛觉过敏进一步加重，还出现了触摸痛；而{b("正常大鼠没有变化")}。提示已有炎症、敏化的关节可能更容易受天气影响，但这是动物实验。'))
A(h3('③ 气压让关节“膨胀”？证据不足'))
A(p(f'常见说法是“气压下降 → 关节组织膨胀 → 压迫神经 → 疼痛”。但目前{red("没有足够的人体研究证实这条链条")}，而且各研究连方向都不一致：'))
A(table(['研究', '气压与疼痛'], [
    ['2023 骨关节炎 Meta', '气压<b>高</b>，疼痛重'], ['2019 英国手机研究', '气压<b>低</b>，疼痛重'], ['2024 病例交叉 Meta', '无稳定关联']], widths=['50%', '50%']))
A(tcap('编者整理'))
A(h3('④ 行为：天冷就不动了'))
A(p(f'欧洲六国 2439 名 65–85 岁老人的研究显示，气温、湿度确实影响户外活动时间；有骨关节炎的人本来就动得更少（中位数每天 42.9 分钟 vs 51.4 分钟）。{hl("冬天少动、久坐、训练中断")}，本身就可能让关节更僵、更不舒服。'))

# PART 6
A(h2('06', '关节到底能不能预报天气？'))
A(p(f'1997 年澳大利亚一项 25 人的小研究里，{b("92%")} 的关节炎患者认为天气影响症状，{b("48%")} 声称能靠关节“预报天气”。但{wave("“自称能预报”和“真的报得准”是两回事。")}'))
A(p('要证明关节能预报天气，至少要回答这些问题：'))
A(ul([f'{b("先后顺序")}：疼痛是否出现在天气变化{red("之前")}？',
      f'{b("准确率")}：疼了以后，天气真的变了的比例有多少？',
      f'{b("漏报和误报")}：变天时有多少次没疼？没变天时有多少次白疼？',
      f'{b("可重复")}：换一段时间还准不准？'], color=BLUE))
A(p(f'目前的研究几乎都在看“天气和疼痛有没有关联”，{b("没有研究证明疼痛能提前、准确地预测天气")}。所以更严谨的说法是：'))
A(box('📌 结论', p(f'{red("部分人的关节疼痛可能对天气变化敏感，但关节不是一台可靠的“天气预报机”。")}', 'margin:0;font-size:16px;'), color=RED, bg="#FBF1F3"))

# PART 7
A(h2('07', '不穿秋裤会得“老寒腿”吗？'))
A(p('很多人把下面四个问题混在了一起：'))
A(table(['问题', '目前的证据'], [
    ['天冷时关节可能更疼吗？', '<b>部分人</b>可能会'],
    ['寒冷一定会诱发关节炎发作吗？', f'{red("没有")}充分证据'],
    ['日常受凉会直接导致骨关节炎吗？', f'{red("缺乏")}因果证据'],
    ['疼得更厉害 = 软骨磨损更严重吗？', f'{red("不一定")}，疼痛程度不等于组织损伤程度']], widths=['52%', '48%']))
A(tcap('编者整理'))
A(p(f'所以，{wave("天冷时多穿点是为了舒服，不是因为“不穿就会得关节炎”。")}长期职业性寒冷暴露、冻伤等特殊情况另当别论。'))

# PART 8
A(h2('08', '冬天关节疼，康复上怎么做？'))
A(h3('1. 保暖、热敷：舒服，但只是辅助'))
A(p(f'美国风湿病学会 / 关节炎基金会 2019 年骨关节炎指南，对膝、髋、手骨关节炎使用局部冷热疗给出了{b("有条件推荐")}。它能改善短期舒适度，但{red("不能修复软骨，也不能替代运动治疗")}。'))
A(h3('2. 天冷别停练：运动治疗是核心'))
A(p(f'英国 NICE 指南和欧洲抗风湿病联盟（EULAR）2023 年更新，都把{hl("个体化运动治疗")}作为髋、膝骨关节炎的核心措施。冬天可以把训练搬进室内、延长热身，而不是干脆停下来。'))
A(table(['训练类别', '动作举例', '目的'], [
    ['活动度', '坐位屈伸膝、足跟滑动', '维持关节活动'],
    ['肌力', '坐站练习、坐位伸膝', '加强股四头肌'],
    ['髋周', '扶物侧抬腿、臀桥', '髋部力量与稳定'],
    ['平衡', '扶物重心转移、辅助单腿站', '姿势控制'],
    ['有氧', '室内步行、固定自行车', '保持活动量']], widths=['20%', '45%', '35%']))
A(tcap('编者整理的冬季室内训练举例，具体剂量请在医生或治疗师指导下调整'))
A(h3('3. 记一份自己的“疼痛 × 天气”日志'))
A(p(f'与其凭印象，不如{b("连续记录 4–8 周")}，每天固定时间打分，再看疼痛到底跟天气走，还是跟活动量、睡眠、情绪走。下面这张表可以{b("长按保存或打印")}：'))
A(img(8, '疼痛与天气观察日志（编者设计）'))
A(h3('4. 这些疼，别只怪天气'))
A(box('🚩 出现以下情况，请及时就医', ul([
    '关节突然<b>红、肿、热、痛</b>',
    '伴有<b>发热、寒战</b>',
    '疼痛突然加剧，<b>无法负重或活动</b>',
    '晨僵时间明显延长',
    '外伤后持续疼痛、功能受限',
], size=14) + p(f'尤其是{red("单个关节突然红肿热痛")}，需要排除感染性关节炎、痛风等急性关节炎。', 'margin:8px 0 0;font-size:14px;'), color=RED, bg="#FBF1F3"))

# 总结
A(h2('09', '一张图总结'))
A(img(7, '全文思维导图（编者整理绘制）'))
A(p(f'{wave("天气可能影响疼痛，但疼痛并不完全由天气决定；关节可能对环境变化敏感，却不能可靠地预报天气。")}与其等天转暖，不如{hl("把运动和个体化康复坚持下去")}。'))
A(p(f'你的关节也会“预报天气”吗？欢迎在评论区说说你的感受 👇', f'text-align:center;color:{NAVY};font-weight:bold;'))

# 参考文献
refs = [
    'Wang L, et al. Associations between weather conditions and osteoarthritis pain: a systematic review and meta-analysis. Ann Med. 2023;55(1):2196439.',
    'Ferreira ML, et al. Come rain or shine: Is weather a risk factor for musculoskeletal pain? A systematic review with meta-analysis of case-crossover studies. Semin Arthritis Rheum. 2024;65:152392.',
    'Dixon WG, et al. How the weather affects the pain of citizen scientists using a smartphone app. NPJ Digit Med. 2019;2:105.',
    'Yimer BB, et al. Heterogeneity in the association between weather and pain severity among patients with chronic pain: a Bayesian multilevel regression analysis. Pain Rep. 2022;7(1):e963.',
    'Timmermans EJ, et al. Self-perceived weather sensitivity and joint pain in older people with osteoarthritis in six European countries (EPOSA). BMC Musculoskelet Disord. 2014;15:66.',
    'Jena AB, et al. Association between rainfall and diagnoses of joint or back pain: retrospective claims analysis. BMJ. 2017;359:j5326.',
    'Redelmeier DA, Tversky A. On the belief that arthritis pain is related to the weather. Proc Natl Acad Sci U S A. 1996;93(7):2895-6.',
    'McAlindon T, et al. Changes in barometric pressure and ambient temperature influence osteoarthritis pain. Am J Med. 2007;120(5):429-34.',
    'Timmermans EJ, et al. The influence of weather conditions on joint pain in older people with osteoarthritis (EPOSA). J Rheumatol. 2015;42(10):1885-92.',
    'Ferreira ML, et al. The influence of weather on the risk of pain exacerbation in patients with knee osteoarthritis – a case-crossover study. Osteoarthritis Cartilage. 2016;24(12):2042-7.',
    'Fu K, et al. Association of weather factors with the risk of pain exacerbations in people with hip osteoarthritis. Scand J Rheumatol. 2021;50(1):68-73.',
    'Terao C, et al. Inverse association between air pressure and rheumatoid arthritis synovitis. PLoS One. 2014;9(1):e85376.',
    'Pezot M, et al. Association between weather features and symptoms in hand osteoarthritis: results from the DIGICOD cohort. Osteoarthr Cartil Open. 2025;7(3):100639.',
    'Hu C, et al. Association between weather conditions and rheumatoid arthritis: a systematic review and meta-analysis. Autoimmun Rev. 2026;25(1):103941.',
    'Strašunskas K, et al. The influence of meteorological factors on osteoarthritis symptoms and physical activity: a narrative review. Acta Med Litu. 2026;33(1):33-47.',
    'Resch FJ, et al. Human cold pain: a randomized crossover trial. Pain. 2025;166(6):1406-17.',
    'Sato J, et al. Artificially produced meteorological changes aggravate pain in adjuvant-induced arthritic rats. Neurosci Lett. 2004;354(1):46-9.',
    'Timmermans EJ, et al. The influence of weather conditions on outdoor physical activity among older people with and without osteoarthritis in 6 European countries. J Phys Act Health. 2016;13(12):1385-95.',
    'Aikman H. The association between arthritis and the weather. Int J Biometeorol. 1997;40(4):192-9.',
    'Kolasinski SL, et al. 2019 American College of Rheumatology/Arthritis Foundation guideline for the management of osteoarthritis of the hand, hip, and knee. Arthritis Rheumatol. 2020;72(2):220-33.',
    'National Institute for Health and Care Excellence. Osteoarthritis in over 16s: diagnosis and management (NG226). 2022.',
    'Moseng T, et al. EULAR recommendations for the non-pharmacological core management of hip and knee osteoarthritis: 2023 update. Ann Rheum Dis. 2024;83(6):730-40.',
]
A('<p style="margin:36px 0 10px;font-size:14px;font-weight:bold;color:#888;">参考文献</p>')
A("".join(small(f'[{i}] {r}') for i, r in enumerate(refs, 1)))
A(small('文中图表均由编者根据上述文献公开数据重新绘制，未使用论文原图。本文为科普内容，不能替代医生面诊；具体诊疗请遵医嘱。'))

body = "\n".join(x for x in parts if x)
body = f'<section style="padding:0 2px;">{body}</section>'
(HERE / "article_body.html").write_text(body, encoding="utf-8")
(HERE / "preview.html").write_text(
    '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>推文预览</title></head><body style="max-width:640px;margin:0 auto;padding:16px;background:#fff;">'
    '<img src="images/cover.jpg" style="width:100%;margin-bottom:16px;">' + body + '</body></html>', encoding="utf-8")
print("ok", len(body))
