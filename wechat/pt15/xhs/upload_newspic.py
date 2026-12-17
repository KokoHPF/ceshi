#!/usr/bin/env python3
"""把 out/card*.jpg 作为「图片消息」(newspic) 上传到公众号草稿箱（只进草稿箱，不会群发）。

用法：
    export WX_APPID=你的AppID WX_SECRET=你的AppSecret
    python3 upload_newspic.py
    # 更新已有草稿（不新建）：再加 WX_DRAFT_ID=草稿的 media_id
"""
import json
import os
import pathlib
import sys
import urllib.request
import uuid

HERE = pathlib.Path(__file__).parent
API = "https://api.weixin.qq.com/cgi-bin"

TITLE = "2026 运动预防骨折指南：45 条推荐一次看懂"
CONTENT = """骨质疏松怕的不是骨密度数字本身，而是骨折。德语区骨质疏松联合学会（DVO）2026 年发布了一份运动防骨折实践指南（BMC Endocrine Disorders），把 45 条推荐拆成三件事：练骨头、防跌倒、摔得安全。

几个值得记住的点：

1️⃣ 先分人群再定方案：只是骨量减少或骨质疏松、跌倒风险不高的，重点放在提高骨强度；容易跌倒或已经骨折过的，先把防跌倒排在前面。

2️⃣ 练骨头要有“冲击”和“负荷”：抗阻训练、能做时加上跳跃类冲击，比单纯散步更能刺激骨骼；陆上训练整体优于水中运动。

3️⃣ 不必练到力竭：次数少、负荷够、动作有一定速度，负荷还要有变化，中间安排恢复期。

4️⃣ 防跌倒靠平衡和功能性训练，太极也在推荐里；练得够量、够难，效果才更明显。

5️⃣ 摔得安全也能练：快速下蹲、屈肘、顺势翻滚这类着地方法，能减轻摔倒时骨头受到的冲击。

卡片里还整理了：不同人群先练什么、运动要素怎么理解、8 条训练原则，以及怎样落到一份训练计划。建议收藏，复诊或康复时对照着问一问医生和治疗师。

原文 CC BY-NC-ND 4.0，图 2、3 为编者按原结构重绘的中文示意图；封面照片来自美国国防部 DVIDS 图库（公有领域）。仅供学习交流，如有侵权请联系删除。具体训练请在医生或治疗师指导下进行。

#骨质疏松 #骨密度 #预防骨折 #防跌倒 #老年人运动 #抗阻训练 #平衡训练 #运动康复 #骨科康复 #中老年健康 #康复训练 #健康科普"""


def call(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=60) as r:
        res = json.loads(r.read().decode("utf-8"))
    if res.get("errcode"):
        raise SystemExit(f"微信接口报错：{res}")
    return res


def upload(url, path):
    boundary = uuid.uuid4().hex
    body = (
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"media\"; filename=\"{path.name}\"\r\n"
        "Content-Type: image/jpeg\r\n\r\n"
    ).encode() + path.read_bytes() + f"\r\n--{boundary}--\r\n".encode()
    return call(url, body, {"Content-Type": f"multipart/form-data; boundary={boundary}"})


def main():
    appid, secret = os.environ.get("WX_APPID"), os.environ.get("WX_SECRET")
    if not appid or not secret:
        sys.exit("请先设置环境变量 WX_APPID 和 WX_SECRET")
    token = call(f"{API}/token?grant_type=client_credential&appid={appid}&secret={secret}")["access_token"]

    cards = sorted((HERE / "out").glob("card*.jpg"))[:18]
    ids = []
    for p in cards:
        mid = upload(f"{API}/material/add_material?access_token={token}&type=image", p)["media_id"]
        ids.append(mid)
        print("上传", p.name)

    article = {
        "article_type": "newspic",
        "title": TITLE,
        "content": CONTENT,
        "need_open_comment": 1,
        "only_fans_can_comment": 0,
        "image_info": {"image_list": [{"image_media_id": i} for i in ids]},
    }
    draft_id = os.environ.get("WX_DRAFT_ID")
    if draft_id:
        body = {"media_id": draft_id, "index": 0, "articles": article}
        call(f"{API}/draft/update?access_token={token}", json.dumps(body, ensure_ascii=False).encode())
        print("已更新草稿", draft_id)
    else:
        res = call(f"{API}/draft/add?access_token={token}",
                   json.dumps({"articles": [article]}, ensure_ascii=False).encode())
        print("草稿 media_id:", res["media_id"])


if __name__ == "__main__":
    main()
