#!/usr/bin/env python3
"""敏感词 / 限制词检测（逐字子串匹配）。来源：用户本地《_敏感词限制词对照表》及句易网实测汇总（2026-11-16 版）。
用法：python3 sensitive_words.py <文件或目录...> [--strict]
  默认查 20 词红线；--strict 再叠加句易网极严扩展表（小红书用）。HTML 标签会先剥掉。"""
import re, sys, os, html

RED20 = ['最', '第一', '首屈一指', '根治', '神药', '彻底治愈', '百分之百', '关注', '骨科大夫', '医学生', '医生', '大夫',
         '护士', '操', '死', '精准', '安全', '群', '阴道', '评论']
STRICT = ['最先', '唯一', '100%', '顶级', '极品', '超强', '强效', '极度', '必看', '必存', '闭眼入', '神器', '打折', '治愈', '治好',
          '包好', '包治', '特效', '保证', '彻底', '无副作用', '立竿见影', '永不复发', '万能', '解决', '预测', '留言', '习', '甲',
          '主管', '医院', '就诊', '手术', '治疗', '治疗师', '康复', '按摩', '理疗', '红外线', '处方', '体位', '利尿', '镇静',
          '助眠', '激素', '消炎', '止痛', '红肿', '毛细血管', 'B超', '经痛', '头痛', '干针', '针刀', '封闭']
# 推荐替换（替换后不得再含敏感子串）
SUGGEST = {'医生': '医师', '大夫': '医师', '护士': '医护人员', '安全': '稳妥', '精准': '准确', '群': '肌肉/人士', '操': '手法/动作/步骤',
           '死': '缺血变性/危及生命', '最': '删去或改“关键/尽量”', '第一': '头一步/首要', '关注': '收藏/留意', '评论': '交流',
           '留言': '交流', '习': '锻炼/方式', '治疗师': '复健师', '治疗': '处理', '康复': '复健/恢复', '按摩': '推揉',
           '医院': '就医/线下评估', '就诊': '就医', '手术': '开刀/术式', '体位': '姿势', '止痛': '缓解酸痛', '彻底': '充分'}


def text_of(path):
    s = open(path, encoding='utf-8', errors='ignore').read()
    s = re.sub(r'(?is)<style.*?</style>|<script.*?</script>', '', s)
    s = re.sub(r'data:image/[^"\']+', '', s)
    return html.unescape(re.sub(r'<[^>]+>', '', s))


def scan(text, strict=False):
    words = RED20 + (STRICT if strict else [])
    hits = {}
    for w in sorted(set(words), key=len, reverse=True):
        for m in re.finditer(re.escape(w), text):
            hits.setdefault(w, []).append(text[max(0, m.start() - 8):m.end() + 8].replace('\n', ' '))
    return hits


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; strict = '--strict' in sys.argv
    files = []
    for a in args:
        files += [os.path.join(r, f) for r, _, fs in os.walk(a) for f in fs if f.endswith(('.html', '.md', '.txt'))] if os.path.isdir(a) else [a]
    total = 0
    for f in files:
        h = scan(text_of(f), strict)
        for w, ctx in h.items():
            total += len(ctx)
            print(f'[{w}] ×{len(ctx)}  → {SUGGEST.get(w, "")}\n    ' + '\n    '.join(ctx[:4]))
    print('命中', total, '处' if total else '处，干净')
    sys.exit(1 if total else 0)
