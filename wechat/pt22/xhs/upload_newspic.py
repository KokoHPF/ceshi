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

TITLE = "手法处理⑥｜髋没力？髋部力量怎么练"

CONTENT = """门诊里常听人说：脚踝崴了之后，养了一阵，结果腰和另一条腿也跟着不舒服；膝盖有问题，却被要求练臀部，心里犯嘀咕。手法放松之后，力量跟不上，问题往往还会回来。

一、力量训练入门：为什么手法之外还要练力量；功能训练和非功能训练各有用处
二、练多少、怎么加量：2–3 组、每组 5–7 次起步，逐步加到 12 次
三、训练计划为什么坚持不下去：原书总结的常见原因和对策
四、伸髋肌：用臀桥看有没有力；俯卧、侧卧、站立怎么练；坐站转换和上楼
五、髋外展肌：仰卧、侧卧、站立；弹力带放哪里；侧向移步和侧上台阶
六、髋内收肌：“青蛙腿”测试；从夹膝开始；走路本身就是训练
七、屈髋肌：坐位抬膝、靠墙抬腿、直腿抬高；水中训练

几个容易被忽略的细节：
· 做臀桥时看三件事：难不难、骨盆平不平、抖不抖
· 每天练好几遍反而容易酸痛、泄气，少做几组、做标准更好
· 膝有问题的人，练外展别把弹力带套在脚踝上
· 内收肌拉伤可能要 16 周才长好，力量训练要尽早开始
· 屈髋时腿伸直比屈膝更费力，加难度可以从这里入手

内容偏专业，自我放松和拉伸部分普通读者也能看懂，建议收藏备查。具体手法请在专业人员指导下进行。

#髋部力量 #臀桥 #臀中肌 #内收肌 #屈髋肌 #弹力带训练 #居家训练 #下肢力量 #运动损伤 #体态 #骨科科普"""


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
