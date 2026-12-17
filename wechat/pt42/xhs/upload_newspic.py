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

TITLE = "肌骨查体⑭｜膝的解剖、活动度与功能测试"

CONTENT = """门诊里常听人说：膝盖弯不到底，蹲不下去；伸直时总差一点，走路像踮着；韧带重建后半年了，到底能不能回场上；上下楼梯越来越慢。膝的检查不只看“痛不痛”，还要量得准、动得起来。

一、前交叉韧带两束分工：前内束伸直时紧，后外束屈曲和内旋时紧
二、内侧副韧带管外翻，外侧副韧带管内翻
三、半月板屈膝时向后走，外侧约 12 mm，内侧约 6 mm
四、MPFL 是拉住髌骨不往外跑的主要结构
五、日常活动屈膝约 110° 就够；过伸俯卧位更好量
六、复查活动度，尽量由同一人用同一种方法
七、功能测试：五次坐站、单腿跳、Y 平衡、T 形跑，量化又好比较

几个容易被忽略的细节：
· 内侧间室负荷大于外侧，膝内翻的后果往往更重
· 量角器读数比目测平均少约 8°，不同方法别混着比
· 饮食、压力、睡眠和代谢状况，都可能影响膝痛
· Y 平衡两侧差 4 cm 以上，提示控制不足
· 单腿跳要同一只脚落地，不能借手臂和对侧腿摆动

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#膝关节 #膝盖疼 #前交叉韧带 #半月板 #髌骨 #膝关节活动度 #运动测试 #重返运动 #运动损伤 #体格检查 #肌骨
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
