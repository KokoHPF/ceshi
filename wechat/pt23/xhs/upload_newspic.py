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

TITLE = "手法处理⑦｜膝盖不稳，先把腿练有力"

CONTENT = """门诊里常听人说：膝盖不舒服，上下楼、从椅子上站起来都费劲；膝关节术后腿总是伸不直，蹲下去就不敢起来。放松做完舒服几天，腿上没劲，问题又回来了。

一、膝部力量怎么测：不只看屈和伸，还要看日常动作
二、屈膝肌：俯卧、仰卧屈膝；屈不到底，不一定是没力
三、伸膝肌：坐位伸膝；从仰卧毛巾卷开始；俯卧弹力带
四、坐站转换：常被忽略的训练，快起慢坐更有效
五、靠墙小蹲与分腿蹲：一步步加深，前膝别超过脚踝
六、单腿屈膝、走路与上台阶：下台阶比上台阶更难
七、水中训练与平衡

几个容易被忽略的细节：
· 一侧屈膝受限、另一侧正常，更要想想是不是力量或局部问题
· 腘绳肌抽筋时，收紧大腿前侧能很快缓解
· 坐下比站起更难，慢慢坐下就是很好的加难度方法
· 弓步时让后膝往地面落，而不是身体往前冲
· 手杖不“显老”，在家里用起来，就能多走不少路

内容偏专业，自我放松和拉伸部分普通读者也能看懂，建议收藏备查。具体手法请在专业人员指导下进行。

#膝盖疼 #膝骨关节炎 #股四头肌 #腘绳肌 #靠墙静蹲 #分腿蹲 #弹力带训练 #居家训练 #下肢力量 #运动损伤 #骨科科普"""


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
