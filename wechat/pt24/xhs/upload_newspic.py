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

TITLE = "常见肌肉问题手法处理⑧｜足踝力量与平衡"

CONTENT = """门诊里常听人说：脚崴过一次，后来总是反复崴；拆了石膏走路发飘，单腿站不了几秒；小腿半夜抽筋，一抽就是好几分钟。脚踝光放松不够，力量和平衡也得跟上。

一、踝的四个方向都要练：只练提踵是常见误区
二、踝部力量怎么测：严重崴脚后别急着单腿提踵
三、跖屈肌：从坐着踮脚开始；站着提踵；比目鱼肌与离心提踵
四、背屈肌：对侧脚给阻力、弹力带、脚跟走路
五、外翻肌和内翻肌：外侧崴脚后必练；双脚一起做更容易
六、平衡：单腿站怎么测；坡面、软垫、“时钟”练法
七、功能训练与足趾：重心转移、走直线、抓毛巾

几个容易被忽略的细节：
· 小腿抽筋时，用力勾脚能很快缓解
· 比目鱼肌撕裂后，直腿提踵反而比屈膝提踵容易
· 单腿站做 3 次取平均，记在日记里看进步
· 平衡板用得太早，反而容易再受伤
· 收紧臀部，能看到足弓抬起来

内容偏专业，自我放松和拉伸部分普通读者也能看懂，建议收藏备查。具体手法请在专业人员指导下进行。

#脚踝扭伤 #崴脚 #提踵 #小腿抽筋 #平衡训练 #单腿站立 #扁平足 #弹力带训练 #居家训练 #运动损伤 #骨科科普"""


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
