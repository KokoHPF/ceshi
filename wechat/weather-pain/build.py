#!/usr/bin/env python3
"""《一降温就关节疼，关节真的能预报天气吗？》推文正文（第 2 版，沿用本号草稿箱的版式与字体）。

用法：python3 tools/make_figs.py <字体目录> images && python3 build.py → article_body.html 和 preview.html
数字均已按 PubMed 摘要 / PMC 原文核对。实景照片放在 images/ph_*.jpg，缺哪张就跳过哪张；
署名写在 photos.json（{"bottle": {"cap": "图源：…", "credit": "…，CC …"}}）。
"""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
TEAL, RED = "#0e5e6f", "#c0392b"


# ---------- 行内强调 ----------
def b(t): return f'<strong style="color:{TEAL};">{t}</strong>'
def hl(t): return f'<span style="background-color:#fdf1b8;padding:1px 3px;">{t}</span>'
def tint(t): return f'<strong style="background-color:#fde7df;color:#a0372a;padding:2px 3px;">{t}</strong>'
def wave(t): return f'<strong style="color:#a72c27;text-decoration:underline wavy #c4473d;text-underline-offset:4px;">{t}</strong>'


# ---------- 块 ----------
def p(t): return f'<p style="margin:0 0 18px;">{t}</p>'


def h2(no, t):
    return ('<section style="margin:44px 0 22px;text-align:center;">'
            f'<p style="margin:0;font-size:34px;line-height:1;color:{TEAL};font-family:Georgia,serif;font-weight:bold;">{no}</p>'
            f'<p style="margin:10px auto 0;font-size:18px;font-weight:bold;color:#2b2b2b;line-height:1.5;">{t}</p>'
            f'<p style="margin:10px auto 0;width:36px;height:3px;background-color:{RED};"></p></section>')


def h3(t): return f'<p style="margin:30px 0 12px;font-size:16.5px;font-weight:bold;color:{TEAL};">▍ {t}</p>'


def box(title, inner, kind="info"):
    bg, bd, tc = {"info": ("#e8f3f4", TEAL, TEAL), "warn": ("#fbf0ee", RED, "#a0372a"), "intro": ("#f4f7f7", RED, TEAL)}[kind]
    t = f'<p style="margin:0 0 6px;font-size:14px;font-weight:bold;color:{tc};">{title}</p>' if title else ''
    return (f'<section style="margin:20px 0 24px;padding:14px 16px;background-color:{bg};border-top:2px solid {bd};'
            f'font-size:14.5px;line-height:1.85;">{t}{inner}</section>')


def fig(src, cap):
    return (f'<section style="margin:20px 0 26px;"><img src="{src}" style="width:100%;display:block;">'
            f'<p style="margin:8px 0 0;font-size:13.5px;color:#505e64;line-height:1.7;text-align:left;">{cap}</p></section>')


def table(cap, head, rows, first=30):
    th = "".join(f'<th style="padding:7px 6px;background-color:{TEAL};color:#fff;font-weight:normal;text-align:left;">{h}</th>' for h in head)
    td = 'padding:7px 6px;border-bottom:1px solid #dfe9ea;vertical-align:top;'
    body = "".join(
        "<tr>" + "".join(
            f'<td style="{td}{f"color:{TEAL};font-weight:bold;width:{first}%;text-align:left;" if i == 0 else ""}">{c}</td>'
            for i, c in enumerate(r)) + "</tr>" for r in rows)
    return (f'<section style="margin:20px 0 26px;"><p style="margin:0 0 8px;font-size:14px;"><strong style="color:{TEAL};">{cap}</strong></p>'
            f'<table style="width:100%;border-collapse:collapse;font-size:13.5px;line-height:1.65;"><tr>{th}</tr>{body}</table></section>')


def toc(items):
    rows = "".join(
        f'<span style="display:block;padding:5px 2px;color:#284751;text-decoration:none;line-height:1.55;font-size:14px;">'
        f'<span style="display:inline-block;width:28px;font:700 12px Georgia,serif;color:{TEAL};">{n:02d}</span>{t}</span>'
        for n, t in enumerate(items, 1))
    return (f'<section aria-label="目录" data-article-toc="1" style="margin:4px 0 22px;padding:12px 14px 11px;background:#f4f7f7;border-left:3px solid {TEAL};">'
            f'<p style="margin:0 0 4px;color:{TEAL};font-size:15px;font-weight:bold;">目录</p>{rows}</section>')


# ---------- 实景照片（Wikimedia Commons，CC 授权；本号旧文已上传过的直接用 mmbiz 地址） ----------
PHOTOS = {
    "street": ["https://mmbiz.qpic.cn/sz_mmbiz_jpg/5e8siau7oOniapymYDvib2k4ksgsXgacQ3o8af39Oe7YkrUPwWAgJ9DZCXE5r2qtzjE4bYHKxl1xGL3c1jwaXLeV5lW8yI7CJ7UlHlJcmzLefs/640?from=appmsg",
               "入冬后的街道，阴天，路边还有残雪。很多人说，这样的日子膝盖最不舒服。图源：JIP，Wikimedia Commons。",
               "入冬街道，JIP，CC BY-SA 4.0"],
    "knee": ["images/ph_knee.jpg",
             "膝骨关节炎的 X 线片，内侧关节间隙变窄。片子上的严重程度，和每天疼多少并不总是一致。{src}", None],
    "walkers": ["https://mmbiz.qpic.cn/sz_mmbiz_jpg/5e8siau7oOnjhxgrKS7sedToQWO4DEWWBPgLwzvvl7Nt5sMgNgb8Izibk8xhw3ctsk0wj0nCqGia1mbAFLUibcYnT5kKAneWgRa3DhnialINpXMg/640?from=appmsg",
                "路面结冰的冬日。天冷路滑，不少老人干脆不出门，活动量跟着往下掉。图源：Wilfredo Rodríguez，Wikimedia Commons。",
                "冬季行人，Wilfredo Rodríguez，CC BY-SA 4.0"],
    "bottle": ["images/ph_bottle.jpg", "热水袋。热敷能让人舒服一些，但改变不了关节本身。{src}", None],
    "bike": ["images/ph_bike.jpg", "室内固定自行车。天冷不方便出门时，可以靠它保持每天的活动量。{src}", None],
}
_meta = HERE / "photos.json"
for k, v in (json.loads(_meta.read_text(encoding="utf-8")) if _meta.exists() else {}).items():
    PHOTOS[k][1] = PHOTOS[k][1].replace("{src}", v["cap"]); PHOTOS[k][2] = v["credit"]
used_credits = []


def photo(key):
    src, cap, credit = PHOTOS[key]
    if not credit or (src.startswith("images/") and not (HERE / src).exists()):
        return ""
    used_credits.append(credit)
    return fig(src, cap)


def chart(n, cap): return fig(f"images/img{n:02d}.jpg", f"图 {n}　{cap}")


TOC = ['有关联，但没有想象中强', '潮湿、刮风，比寒冷更可疑', '为什么有人特别“准”', '天冷时更疼，可能有哪几条原因',
       '关节能预报天气吗', '冬天关节疼，怎么办', '要点回顾']

parts = []
A = parts.append

A(toc(TOC))
A(box(None,
      '每年一入冬，门诊上总有人说：“我这膝盖比天气预报还准，一降温、快下雨，它就开始疼。”<br><br>'
      '这句话我听了很多年。疼是真疼，可到底是关节在“感应”天气，还是我们只记住了应验的那几次？'
      f'这次把近三十年的十几项研究翻了一遍，想弄清三件事：{b("天气会不会让关节更疼？哪种天气最可疑？天冷时又该怎么办？")}',
      "intro"))
A(photo("street"))

# 01
A(h2('01', TOC[0]))
A(p(f'先看一个数字。欧洲六国调查了 712 名 65～85 岁的骨关节炎患者，{tint("67.2% 认为天气会影响自己的关节痛")}。这部分人平时也更疼，两周平均疼痛 4.1 分，不觉得敏感的人是 3.1 分。女性和容易焦虑的人，更常这样说。[1]'))
A(chart(1, '自觉“天气敏感”的比例和两组平均疼痛。编者据文献 [1] 的数据绘制。'))
A(p('患者的感受很一致，研究结果却不太一致。近几年有两篇荟萃分析，结论几乎相反。'))

A(h3('2023 年：骨关节炎疼痛，和气温、气压有关'))
A(p(f'Wang 等纳入 14 项研究，其中 13 项报告至少一种天气因素与骨关节炎疼痛有关。合并以后，{b("气温越低越疼，气压越高越疼")}，湿度看不出关系。[2]'))
A(chart(2, '条的长短表示关联强弱。气温为负相关，即越冷越疼。编者据文献 [2] 的数据绘制。'))
A(box('条越长，就是疼得越厉害吗？',
      f'不是。条长代表两件事一起变化的程度，{wave("不代表降温以后疼痛涨了多少")}。0.36 左右在统计上算中等偏弱。'
      '另外，气温、气压两项各自只合并了 3 项研究；原文湿度一项的两种写法结论也不一致，一处显著、一处不显著，这里按“看不出关系”处理。'))

A(h3('2024 年：换个问法，多数病看不出“触发”'))
A(p(f'Ferreira 等只收病例交叉研究。做法是同一个人，比较疼痛加重那几天和平常日子的天气。{hl("每个人自己和自己比")}，年龄、体重、病程这些因素就抵消掉了。一共 11 项研究，15,315 人。[3]'))
A(p(f'结果，膝痛、腰痛、类风湿关节炎，都没找到与天气的稳定关联。髋痛，作者的结论是天气不像危险因素。'
    f'唯一的例外是痛风：{tint("天气又热又干时，发作几率约是平时的 2 倍")}。[3]'))
A(table('表 1　两篇荟萃分析，问的其实不是同一个问题', ['', '2023 年', '2024 年'], [
    ['研究对象', '骨关节炎', '多种关节、肌肉疼痛'],
    ['看的是', '平时疼的程度', '疼痛有没有突然加重'],
    ['怎么比', '多种观察性研究', '每个人自己和自己比'],
    ['结论', '气温、气压有关联', '多数病没有稳定的触发']], first=22))
A(p(f'我的理解是：天气也许会让一部分人{b("平时疼得多一点")}，但{wave("很少像开关一样，直接引爆一次发作")}。'))

# 02
A(h2('02', TOC[1]))
A(p('英国曼彻斯特大学有个项目，名字起得很好听，叫“多云，有可能疼痛”（Cloudy with a Chance of Pain）。'
    f'慢性疼痛患者每天用手机给疼痛打分，系统按定位自动匹配当地天气。1.3 万多人下载，{b("2658 人坚持得够久，进入分析")}，前后 15 个月。[4]'))
A(chart(3, '由原文比值比换算成百分比。负值表示疼痛加重的几率下降。编者据文献 [4] 的数据绘制。'))
A(p(f'跟疼痛加重有关的，是{tint("湿度高、风大、气压低")}。参与者事先最怀疑的冷和雨，在数据里反而不明显。[4]'))
A(p(f'效应也不大。作者算过一个“最糟糕的日子”：9℃、湿度 88%、风速 9.5 米/秒、气压 988 百帕。'
    f'这样的一天，疼痛加重的几率{hl("比普通日子高 20% 出头")}。[4]'))

A(h3('下雨天，来看关节痛的人也没变多'))
A(p(f'Jena 等调出美国医保数据，{b("155 万名 65 岁以上老人、1167 万次门诊")}，按就诊当天下没下雨分成两组。[5]'))
A(chart(5, '校正年龄、性别、慢性病等因素后的结果。编者据文献 [5] 的数据绘制。'))
A(p('雨天每 100 次门诊里，因关节痛、背痛来的是 6.35 次，不下雨时 6.39 次。'
    '要说明的是，这项研究数的是“去了医院”，疼了不一定当天就诊，它只能说明下雨没让看病的人变多。[5]'))

# 03
A(h2('03', TOC[2]))
A(p(f'2022 年，同一批英国数据又被分析了一次。这回不算平均数，而是{b("给每个人单独判断")}：他的疼痛到底跟不跟着天气走。模型里还校正了情绪、活动量和本人对天气的看法。[6]'))
A(chart(4, '每 100 位慢性疼痛患者中对气温敏感的人数，按原文比例取整。编者据文献 [6] 的数据绘制。'))
A(p(f'对气温敏感的约 11%。其中 6.3% 越冷越疼，{wave("还有 4.7% 是越热越疼")}。对湿度、风、气压敏感的人更少，大多数人看不出跟哪种天气有关。[6]'))
A(p('这就能解释门诊里常见的情况：同样是膝骨关节炎，有人一变天就疼，有人什么也感觉不到。把这两类人放在一起算平均数，关联自然就弱了。'))
A(photo("knee"))

A(h3('记忆，会帮我们“挑数据”'))
A(p(f'1996 年，Redelmeier 和心理学家 Tversky 跟踪了 18 名类风湿关节炎患者一年多，{b("没有找到疼痛和天气的关联")}。'
    '他们又给 97 名大学生看随机配对的“疼痛—天气”数据，不少学生仍然“看出”了规律。[7]'))
A(table('表 2　同样四种日子，记住的却不一样', ['那天的情况', '事后怎么记'], [
    ['下雨，膝盖疼', '印象很深：“果然又准了”'],
    ['下雨，膝盖不疼', '很快就忘了'],
    ['晴天，膝盖疼', '多半归到“今天累着了”'],
    ['晴天，膝盖不疼', '根本不会留意']], first=38))
A(p(f'这不是说患者的疼是想出来的。{hl("疼是真的")}，只是“每次变天都疼”这个印象，可能比实际次数多一些。'))

A(h3('其他研究怎么说'))
A(table('表 3　更多研究一览', ['地区与年份', '研究对象', '主要发现'], [
    ['美国 2007', '200 名膝骨关节炎', '气压变化、气温与疼痛有关 [9]'],
    ['欧洲六国 2015', '810 名老年骨关节炎', '湿度与疼痛有关，天冷时更明显 [8]'],
    ['澳大利亚 2016', '171 名膝骨关节炎', '各项天气指标都与膝痛加重无关 [10]'],
    ['澳大利亚 2021', '129 名髋骨关节炎', '只有前几天的日内温差与加重有关 [11]'],
    ['日本 2014', '2131 名类风湿患者', '气压越低，关节肿胀越明显 [12]'],
    ['法国 2025', '377 名手骨关节炎', '疼痛、僵硬与天气基本无关 [13]'],
    ['荟萃 2026', '8 项类风湿研究', '疼痛与天气无总体关联 [14]']], first=24))
A(p(f'规律大致是：{wave("研究越大、设计越严格，天气触发疼痛的证据越弱")}。但“部分人、部分天气”的信号，几十年来也没有完全消失。'
    '2026 年一篇综述把天气看作背景里的调节因素，起主要作用的还是关节本身和活动情况。[15]'))

# 04
A(h2('04', TOC[3]))
A(p('先说清楚：下面几条，大多还停留在推测和动物实验，没有一条被完整证实。'))
A(chart(6, '天冷时关节更疼的几种可能解释。编者据文献 [7, 16–18] 整理绘制。'))
A(h3('冷刺激：比想象中复杂'))
A(p(f'皮肤和组织里有专门感受冷的通道。2025 年一项 36 人的随机交叉试验，把这几类通道一起阻断，冷痛的阈值变了，'
    f'但 3℃ 冷刺激带来的疼痛{b("并没有明显减轻")}。冷为什么会痛，目前还说不全，更不能直接推到“降温引起关节痛”。[16]'))
A(h3('已经发炎的关节，可能更“敏感”'))
A(p(f'2004 年一项大鼠实验，把气压降 20 毫米汞柱、温度降 7℃，都在自然天气的波动范围内。{b("关节炎大鼠更疼了，正常大鼠没有变化")}。'
    '这提示本来就有炎症的关节，也许更容易受天气影响。不过这是动物实验。[17]'))
A(h3('天冷不想动'))
A(p(f'欧洲六国 2439 名 65～85 岁老人的研究里，天气会影响户外活动时间；骨关节炎患者本来就动得少，每天活动时间中位数约 43 分钟，没有骨关节炎的约 51 分钟。[18]'
    f'{hl("冬天久坐、不出门、训练停了")}，第二天起床关节更僵，这一条在门诊上最常见。'))
A(photo("walkers"))
A(box('“气压一降，关节就胀”？',
      '这是最常听到的解释，但目前没有足够的人体研究证实。各研究连方向都不一致：2023 年的荟萃分析是气压高更疼，英国手机研究却是气压低更疼。[2, 4]'))

# 05
A(h2('05', TOC[4]))
A(p(f'1997 年澳大利亚一项 25 人的小研究里，92% 的关节炎患者认为天气影响症状，{b("48% 说自己能靠关节预报天气")}。[19]'))
A(p('要说关节真能预报，至少得过这几关：'))
A(box(None,
      f'{b("① 先后顺序")}　疼在变天之前，而不是之后。<br>'
      f'{b("② 准确率")}　疼了以后，真的变天的比例要高。<br>'
      f'{b("③ 误报和漏报")}　变天时没疼、没变天却疼，次数要少。<br>'
      f'{b("④ 可重复")}　换一个季节、换一年，还得准。'))
A(p(f'到目前为止，{b("没有研究按这个标准验证过")}。所以更稳妥的说法是：'))
A(p(f'{wave("一部分人的关节痛可能对天气敏感，但关节不是一台可靠的天气预报机。")}'))

A(h3('不穿秋裤，会得“老寒腿”吗？'))
A(table('表 4　四个常被混在一起的问题', ['问题', '目前的证据'], [
    ['天冷时关节会更疼吗？', '一部分人可能会'],
    ['寒冷一定会诱发关节炎发作吗？', '没有充分证据'],
    ['平时受凉会导致骨关节炎吗？', '缺乏因果证据'],
    ['疼得更厉害，就是磨损更重吗？', '不一定，疼痛程度不等于损伤程度']], first=50))
A(p(f'所以冬天多穿一点，{b("图的是舒服")}，不是因为“不穿就会得关节炎”。长期在冷库、冰水里作业，或者冻伤，是另外的问题。'))

# 06
A(h2('06', TOC[5]))
A(h3('保暖、热敷：舒服，但只是辅助'))
A(p(f'美国风湿病学会 2019 年的骨关节炎指南，对局部冷敷或热敷给的是{b("有条件推荐")}。[20] 它能让人短时间舒服一些，{tint("但修复不了软骨，也替代不了运动")}。'))
A(photo("bottle"))
A(h3('训练别停，搬进室内'))
A(p(f'英国 NICE 指南和欧洲抗风湿病联盟 2023 年的更新，都把{hl("个体化的运动治疗")}放在髋、膝骨关节炎管理的核心位置。[21, 22]'
    '冬天要做的，是把训练搬进室内、热身做得久一点，而不是停下来等天暖。'))
A(table('表 5　冬季室内训练举例', ['类别', '动作举例', '练什么'], [
    ['活动度', '坐位屈伸膝、仰卧足跟滑动', '保持关节活动范围'],
    ['肌力', '坐站练习、坐位伸膝', '大腿前侧力量'],
    ['髋周', '扶椅侧抬腿、臀桥', '髋部力量和稳定'],
    ['平衡', '扶物重心转移、扶物单腿站', '站得稳'],
    ['有氧', '室内步行、固定自行车', '每天的活动量']], first=18))
A(p('<span style="font-size:13.5px;color:#505e64;">动作只是举例，次数和强度需要按自己的情况调整，最好请医生或治疗师看过再定。</span>'))
A(photo("bike"))
A(h3('记 4～8 周日志，再下结论'))
A(p(f'与其凭印象，不如{b("每天固定时间记一笔")}，连续 4～8 周，再看疼痛到底跟着天气走，还是跟着活动量、睡眠、心情走。下面这张表可以长按保存或打印。'))
A(chart(8, '疼痛与天气记录表。编者设计。'))
A(box('这些情况，别只怪天气',
      '关节突然<strong>红、肿、发热</strong>；伴有<strong>发烧、寒战</strong>；疼痛突然加重，<strong>不能负重</strong>；晨僵时间明显变长；外伤以后一直疼。<br>'
      '尤其是单个关节突然红肿热痛，需要尽快就医，排除感染、痛风等急性关节炎。', "warn"))

# 07
A(h2('07', TOC[6]))
A(chart(7, '全文要点。编者整理绘制。'))
A(box('这个冬天，最值得记住的四件事',
      f'{b("① 有关联，但没那么强。")} 骨关节炎的疼痛和气温、气压有中等偏弱的关联，多数病看不出稳定的“触发”。<br><br>'
      f'{b("② 更可疑的是潮湿和刮风。")} 冷和雨本身不明显，最差的天气组合，疼痛加重的几率也只高 20% 出头。<br><br>'
      f'{b("③ 敏感的是少数人。")} 对气温敏感的约十分之一，有人怕冷，也有人怕热。<br><br>'
      f'{b("④ 保暖让人舒服，运动才是根本。")} 天冷把训练搬进室内，坚持记录，再判断自己是不是“天气敏感型”。'))
A(p('你的关节也会“报天气”吗？欢迎在留言区说说你的经历。'))

# ---------- 参考文献 ----------
refs = [
    'Timmermans 等，2014｜欧洲六国老年骨关节炎患者的自觉天气敏感',
    'Wang 等，2023｜天气与骨关节炎疼痛的系统综述和荟萃分析',
    'Ferreira 等，2024｜天气与肌肉骨骼疼痛：病例交叉研究的荟萃分析',
    'Dixon 等，2019｜英国手机打卡研究：天气如何影响慢性疼痛',
    'Jena 等，2017｜美国医保数据：降雨与关节痛、背痛就诊',
    'Yimer 等，2022｜慢性疼痛患者天气敏感性的个体差异',
    'Redelmeier 与 Tversky，1996｜关节炎疼痛与天气的“信念”',
    'Timmermans 等，2015｜欧洲六国天气与骨关节炎关节痛',
    'McAlindon 等，2007｜气压、气温变化与膝骨关节炎疼痛',
    'Ferreira 等，2016｜天气与膝骨关节炎疼痛加重的病例交叉研究',
    'Fu 等，2021｜天气因素与髋骨关节炎疼痛加重',
    'Terao 等，2014｜气压与类风湿关节炎滑膜炎',
    'Pezot 等，2025｜手骨关节炎 DIGICOD 队列的天气与症状',
    'Hu 等，2026｜天气与类风湿关节炎的荟萃分析',
    'Strašunskas 等，2026｜气象因素与骨关节炎症状、活动的叙述性综述',
    'Resch 等，2025｜人体冷痛机制的随机交叉试验',
    'Sato 等，2004｜人工气象变化加重关节炎大鼠疼痛',
    'Timmermans 等，2016｜天气与欧洲老年人的户外活动',
    'Aikman，1997｜关节炎与天气的关系',
    '美国风湿病学会 / 关节炎基金会，2019｜手、髋、膝骨关节炎管理指南',
    '英国 NICE，2022｜骨关节炎诊断与管理指南（NG226）',
    'EULAR，2023｜髋、膝骨关节炎非药物核心管理建议',
]
ref_html = "".join(f'[{i}] <span style="color:#46737c;text-decoration:underline;">{r}</span><br>' for i, r in enumerate(refs, 1))
photo_html = "".join(f'<span style="color:#46737c;text-decoration:underline;">{c}</span><br>' for c in used_credits)
A('<section style="margin:36px 0 0;padding-top:14px;border-top:1px solid #e3e3e3;font-size:12px;color:#999;line-height:1.8;">'
  f'参考文献：<br>{ref_html}<br>'
  '版权说明：本文汇总已发表的观察研究和指南，不属于新开展的系统综述。八张图表均由编者根据文献公开数据重新绘制，未使用论文原图。'
  '实景及影像照片仅做了排版尺寸调整，封面进行了裁切。<br><br>'
  f'<strong>图片来源</strong><br>{photo_html}<br>'
  '本文仅供专业学习交流，不构成诊疗建议。</section>')

body = "".join(x for x in parts if x)
body = ('<section style="font-family:Optima-Regular, \'Songti SC\', \'STSong\', \'Noto Serif SC\', serif;font-size:15.5px;'
        f'line-height:1.9;color:#2b2b2b;letter-spacing:0.3px;"><section style="overflow-wrap:anywhere;">{body}</section></section>')
(HERE / "article_body.html").write_text(body, encoding="utf-8")
(HERE / "preview.html").write_text(
    '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>推文预览</title></head><body style="max-width:640px;margin:0 auto;padding:16px;background:#fff;">'
    '<img src="images/cover.jpg" style="width:100%;margin-bottom:16px;">' + body + '</body></html>', encoding="utf-8")
print("ok", len(body), "photos:", used_credits)
