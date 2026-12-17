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

TITLE = "常见肌肉问题手法处理④｜膝关节周围软组织"

CONTENT = """门诊里常听人说：膝盖一上下楼就疼，拍片说是骨关节炎，心里一下就慌了。也有跑步的人膝盖外侧一跑就疼，还有人站着膝盖往后顶、坐着腿伸不直，或者从小就是 O 型腿、X 型腿。

一、膝骨关节炎：怎么跟对方讲才不吓人；手法只是配合，运动才是主角
二、膝关节术后：消肿、恢复活动度，主动辅助松解更稳妥
三、跑步膝：外侧大腿怎么推；股外侧肌扳机点；为什么要一起处理臀肌
四、膝过伸：站着别把膝绷直锁住；三种贴法；放松股四头肌、练屈膝
五、膝屈曲：腘窝不能往里压；借重力在家拉伸膝后侧
六、O 型腿：分清骨性和姿势性；贴臀肌、拉伸、鞋垫
七、X 型腿：以减痛为主；阔筋膜张肌、髂胫束、腓骨肌的处理

几个容易被忽略的细节：
· “磨损”“退化”这些词会让人害怕，反而不利于管理
· 骨关节炎不推荐常规戴护膝，助行器可以考虑
· 跑步膝单拉髂胫束效果一般，改拉臀大肌和阔筋膜张肌
· 膝过伸的人坐着别把脚踝搭在凳子上
· X 型腿的人坐着别把脚勾在椅子腿上

内容偏专业，自我放松和拉伸部分普通读者也能看懂，建议收藏备查。具体手法请在专业人员指导下进行。

#膝盖疼 #膝骨关节炎 #跑步膝 #髂胫束 #膝超伸 #O型腿 #X型腿 #体态 #筋膜放松 #运动损伤 #骨科科普"""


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
