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

TITLE = "常见肌肉问题手法处理③｜小腿与胫骨前侧"

CONTENT = """门诊里常听人说：跑完步小腿硬得像石头，第二天下楼都疼。也有人半夜小腿抽筋疼醒，或者胫骨内侧一跑就疼，歇几天好了，一跑又犯。

一、小腿拉伤：急性期不推揉、不拉伸；亚急性期从不负重的勾脚开始
二、小腿紧张：仰卧、俯卧、侧卧的推揉；腓肠肌扳机点在哪、往哪放射；四种软组织松解
三、小腿抽筋：主动勾脚、站立拉伸；后侧抽筋要练胫骨前肌
四、胫骨内侧疼痛：动手前先排除应力性骨折；拉伸、练力量，再看看鞋和跑姿
五、胫骨前肌紧张：扳机点在胫骨嵴稍外侧；用肘时力度要小
六、腓骨肌紧张：拉伸很难到位，改用软组织松解定点处理

几个容易被忽略的细节：
· 夜里小腿抽筋，可能和腓肠肌扳机点有关
· 泡沫轴静止压住扳机点，比来回滚效果更好
· 传统小腿拉伸时脚尖朝正前方，外撇就拉不到位
· 腓骨头附近有神经经过，压到会发麻
· 胫骨前肌很快变成肌腱，不必一路压到踝

内容偏专业，自我放松和拉伸部分普通读者也能看懂，建议收藏备查。具体手法请在专业人员指导下进行。

#小腿紧张 #小腿抽筋 #腓肠肌 #胫骨痛 #跑步 #扳机点 #筋膜放松 #拉伸 #泡沫轴 #运动损伤 #骨科科普"""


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

    cards = sorted((HERE / "out").glob("card*.jpg"))[:20]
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
