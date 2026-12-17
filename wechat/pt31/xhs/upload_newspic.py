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

TITLE = "肌骨查体③｜肩袖肌力试验与盂肱关节不稳"

CONTENT = """门诊里常听人说：胳膊能抬起来，就是使不上劲；夜里压着那边肩膀睡不着；打球时肩膀“滑”了一下，之后总觉得不踏实。到底是肩袖出了问题，还是关节不稳，查体能先分出个大概。

一、先问、先看、先摸：夜间痛、冈上冈下窝凹陷、肌腱触诊的姿势
二、肌力分级 0–5 级，测力计怎么摆
三、冈上肌：空罐试验、落臂试验
四、冈下肌：外旋迟滞征、坠落征
五、小圆肌与肩胛下肌：吹号征、抬离、压腹、熊抱
六、撞击与肱二头肌长头：Neer、Hawkins-Kennedy、Speed、Yergason
七、盂肱关节不稳：沟槽征、Beighton 评分、恐惧与复位试验、Jerk 和 Kim 试验

几个容易被忽略的细节：
· 先测活动度，内旋不够时抬离试验做不准
· 测外旋时要固定肘部，否则容易被代偿
· 压腹试验看腕：屈腕 90° 与 30–60° 意义不同
· 沟槽征超过 2 厘米，要想到多向不稳和韧带松弛
· 单个试验敏感度、特异度差别很大，几个试验联合判断更可靠

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#肩关节 #肩袖 #肩袖损伤 #肩痛 #肩峰下撞击 #肩关节不稳 #肩关节脱位 #盂唇 #体格检查 #运动损伤 #骨科科普"""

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
