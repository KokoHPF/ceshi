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

TITLE = "肌骨查体⑱｜踝撞击、应力损伤与小腿痛"

CONTENT = """门诊里常听人说：脚踝前面一蹲就顶着痛；跳舞踮脚时后跟深处卡着疼；这阵子加了跑量，小腿某一点越按越痛；打网球时小腿后面像被人打了一下。这些问题的查法各不相同。

一、踝撞击先分区：前内、后外多为骨性，前外、后内多为软组织
二、前外侧撞击：跖屈位按住前外侧沟再背伸，疼痛加重为阳性
三、后外侧撞击查被动强力跖屈，后内侧多为拇长屈肌腱问题
四、应力骨折常有近期训练量增加，压痛局限在一点
五、扁平外翻和高弓内翻容易出的问题不一样，先看力线
六、屈膝测力看比目鱼肌，伸膝测力看腓肠肌
七、踝前抽屉其实是“前移加内旋”，拉的时候让足向内转

几个容易被忽略的细节：
· X 线有距后三角骨，不等于它就是疼痛来源
· 前内侧骨刺在常规片上可能被漏掉
· 正面能看到足跟内侧，提示后足内翻
· 双侧小腿痛要想到血管和腰椎问题
· 慢性踝不稳的人，三角韧带损伤并不少见

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#踝关节 #踝关节撞击 #应力性骨折 #跑步损伤 #小腿疼 #网球腿 #扁平足 #高弓足 #足踝 #体格检查 #肌骨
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
