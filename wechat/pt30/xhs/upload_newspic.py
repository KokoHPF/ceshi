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

TITLE = "肌骨查体②｜肩胛胸壁、肩锁与胸锁关节"

CONTENT = """门诊里常听人说：肩膀抬起来没毛病，放下时却一顿一顿的；摔了一跤，锁骨外头鼓起个包；手往对侧肩一搭，肩顶就疼。肩的问题，不全在盂肱关节里，肩胛和两头的小关节也要查。

一、肩胛像一个会动的三角形，外展时肱骨与肩胛约 2:1 配合
二、肩胛运动障碍 Kibler 三型，站在身后、看手臂放下的过程
三、肩胛辅助试验、回缩试验，帮着区分肩袖是否完整
四、外侧肩胛滑动试验：两侧差值超过 1.5 厘米视为异常
五、翼状肩胛：前锯肌和斜方肌无力的表现不一样
六、肩锁关节：主动挤压、交叉内收、Paxinos 三个激发试验
七、胸锁关节：后脱位要警惕纵隔受压

几个容易被忽略的细节：
· 肌力不足和轻度运动障碍，手臂下落时比抬起时更容易看出
· 夹紧肩胛坚持不到 15 秒就出现灼痛，提示肩胛肌力不足
· 前后推看肩锁韧带，上下推看喙锁韧带
· 单个肩锁试验特异度不高，两个以上联合可达 95% 以上
· 急性期疼痛会掩盖肩胛问题，伤后 10 天到 3 周再评估

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#肩关节 #肩胛骨 #翼状肩胛 #肩胛运动障碍 #肩锁关节 #锁骨 #胸锁关节 #肩袖 #体格检查 #运动损伤 #骨科科普"""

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
