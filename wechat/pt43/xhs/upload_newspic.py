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

TITLE = "肌骨查体⑮｜膝韧带与半月板怎么查"

CONTENT = """门诊里常听人说：打球扭了一下膝盖，当时“啪”一声，之后总觉得腿发软；下楼时膝盖前面痛；蹲下去起来卡一下，偶尔还会“卡住”伸不直。韧带、髌骨还是半月板，查体能先帮你分清方向。

一、髌骨不稳先分五类原因：髌骨形态、内侧髌股韧带、伸膝装置、下肢力线、软组织松弛
二、Q 角常被提起，但角度大不等于会痛，别靠它下结论
三、Lachman 查前交叉韧带敏感度高，屈膝 30°，看前移和终点
四、轴移试验清醒时容易被肌肉紧张抵消，麻醉下特异度可达 98%
五、后抽屉查后交叉韧带，先摸清胫骨台阶再推
六、外翻应力 0° 也阳性，说明不只是内侧副韧带
七、半月板：内旋痛想外侧，外旋痛想内侧；Thessaly 屈 20° 更有价值

几个容易被忽略的细节：
· 有脱位史的人，髌骨恐惧试验也只有约四成阳性
· 半月板“门挡”效应会让前抽屉看起来有硬终点
· 后交叉韧带断裂时，胫骨回到中立位容易被误判为前抽屉阳性
· 查到交叉韧带问题，记得把 Dial 试验和后外侧一起查完
· 外侧膝痛别忘了摸腓骨头，上胫腓关节损伤常被漏掉

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#膝关节 #膝盖疼 #前交叉韧带 #后交叉韧带 #半月板损伤 #髌骨脱位 #韧带损伤 #运动损伤 #体格检查 #骨科查体 #肌骨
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
