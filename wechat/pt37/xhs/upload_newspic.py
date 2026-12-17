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

TITLE = "肌骨查体⑨｜手麻怎么查：正中、尺、桡神经"

CONTENT = """门诊里常听人说：半夜被手麻醒，甩一甩才好；小指和无名指一直木木的，扣扣子越来越不利索；胳膊压了一晚上，第二天手腕抬不起来。手麻不只有“腕管”，先分清是哪根神经，再找卡在哪一段。

一、查感觉先找“独占区”：示指指腹看正中，小指指腹看尺，第 1 指蹼背侧看桡
二、两点辨别觉小于 6 mm 为正常，大于 15 mm 只剩保护性感觉
三、腕管综合征不影响手掌感觉，手掌也麻要往近端找
四、腕管诱发试验：Durkan、Phalen、Tinel、搔抓—塌陷
五、尺神经：第 1 背侧骨间肌萎缩、Froment 征、Wartenberg 征
六、桡神经：固定腕在伸直位查掌指关节能否伸直，分清高位和低位
七、手的间室综合征：被动活动掌指关节痛是敏感信号

几个容易被忽略的细节：
· 只有鱼际萎缩、没有麻木，要警惕运动神经元病
· 手背尺侧也麻，病变在腕以上，不在 Guyon 管
· 桡管综合征没有无力，骨间后神经综合征以无力为主
· 尺神经样表现伴拇短展肌萎缩，要想到下颈神经根
· 神经卡压一定要查颈部，近端和远端会互相“放大”

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#手麻 #腕管综合征 #肘管综合征 #鼠标手 #手指发麻 #神经卡压 #尺神经 #正中神经 #桡神经 #体格检查 #肌骨"""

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
