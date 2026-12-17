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

TITLE = "常见肌肉问题手法处理⑤｜踝关节与足部"

CONTENT = """门诊里常听人说：崴了脚以为几天就好，结果大半年还在反复；早上刚下床一脚踩下去，脚跟像被扎了一下。也有人跟腱一跑就疼，脚踝蹲不下去，或者扁平足、高弓足站久了脚累。

一、踝扭伤：多为内翻扭伤；不负重、在不痛范围内尽早活动
二、踝骨折：先征得同意，再从轻柔的活动开始
三、跟腱病：先减负荷，再谈手法和拉伸
四、踝僵硬：先找出哪个方向受限，勾脚要超过 90°
五、足底筋膜炎：不只是“炎”；拉伸与小球滚压
六、扁平足：控制跟骨外翻，留意胫骨后肌
七、高弓足：练平衡、配鞋垫，前脚掌和足跟受力大
八、足外翻：放松腓骨肌，加强内翻
九、足内翻：处理内侧，加强外翻

几个容易被忽略的细节：
· 崴脚后只盯着脚踝，常忘了脚本身也要动起来
· 踝关节只恢复到 90° 能站平，但走路仍会别扭
· 足底拉伸可以借体重，在台阶上就能做
· 跟腱血供差，恢复慢，负荷要一点点加
· 手法很难改变足的形状，力量和鞋垫更实在

内容偏专业，自我放松和拉伸部分普通读者也能看懂，建议收藏备查。具体手法请在专业人员指导下进行。

#脚踝扭伤 #崴脚 #跟腱 #足底筋膜炎 #脚跟疼 #扁平足 #高弓足 #足外翻 #筋膜放松 #运动损伤 #骨科科普"""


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
