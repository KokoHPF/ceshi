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

TITLE = "肌骨查体⑪｜手腕骨折与手指关节脱位"

CONTENT = """门诊里常听人说：打球时手指被球戳了一下，肿了一个多月还伸不直；摔倒时手撑地，手腕不怎么肿，就是按着鼻烟窝那里疼；拇指被掰了一下，捏东西总使不上劲。手和腕的骨折、脱位，很多靠查体就能找到线索。

一、指骨骨折一定查旋转：伸指看指端是否平行，握拳看指尖是否都指向舟骨结节
二、骨性锤状指伸不直，骨性球衣指屈不了，都要尽早明确
三、掌骨颈骨折看掌骨头隆起是否消失；第 4、5 掌骨颈成角较能耐受
四、舟骨骨折：鼻烟窝和舟骨结节都按一按，腰部和近极血供差
五、桡骨远端骨折记住 22°、11 mm、12° 和 2 mm，并查肘、肩和神经血管
六、近侧指间关节：看肿胀分布、压痛点和侧方应力，分清伸肌滞后和屈曲挛缩
七、拇指尺侧副韧带：中立位、伸直和屈 30–40° 各查一次，看有没有终点

几个容易被忽略的细节：
· 握拳打到对方口部造成的掌指关节伤口，要按开放伤尽快处理
· 月骨周围损伤可合并急性正中神经病变
· 桡骨头骨折时要摸一下手腕，警惕 Essex-Lopresti 损伤
· 掌指关节背侧半脱位不要牵引、过伸，以免变成复杂脱位
· 拇指旋前位查尺侧副韧带会假阴性，旋后位会假阳性

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#手指骨折 #手腕骨折 #舟骨骨折 #桡骨远端骨折 #手指脱位 #滑雪者拇指 #锤状指 #运动损伤 #手外科 #体格检查 #肌骨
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
