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

TITLE = "训练伤冲击波疗法指南解读"

CONTENT = """《军事训练相关肌肉骨骼损伤体外冲击波疗法临床应用指南（2026年版）》刚在《武警医学》刊出，挑了 8 种常见训练伤，把靶点、能量、频率、次数都写得很具体。

读下来的要点：
足底筋膜炎、肱骨外上髁炎、跟腱病证据充分，是 A 级推荐；
髌腱病、髂胫束摩擦综合征、胫骨应力综合征、骨应力性损伤、距骨骨软骨损伤是 B 级，多作辅助；
浅表软组织多用发散式，深部骨和骨软骨用聚焦式；
多数病种 1 次/周、共 3~5 次，靶点找压痛点；
跟腱病配合离心训练效果更好；
凝血功能障碍、冲击区肿瘤、急性感染不做。

结尾附了一张参数速查表，方便对照。平时跑步、健身的朋友，足跟痛、跟腱痛、膝外侧痛也可以参考。
原文非开放获取，仅供交流参考，如有侵权请联系删除。

#冲击波 #体外冲击波 #运动损伤 #足底筋膜炎 #跟腱病 #网球肘 #髌腱炎 #应力性骨折 #运动医学 #骨科 #读书笔记
"""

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
