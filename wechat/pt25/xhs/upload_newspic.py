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

TITLE = "下肢体态评估①｜正面观：骨盆、膝与Q角"

CONTENT = """门诊里常听人说：照镜子总觉得一边肩高一边肩低，裤腿一长一短；膝盖往里扣，走路脚尖朝外；站久了总是不自觉把重心压在一条腿上。这些站姿里的小偏差，往往是找肌肉问题的头一条线索。

一、体态评估：看到的只是线索，不是结论
二、站姿：宽站姿、窄站姿，重心偏不偏
三、骨盆侧倾与旋转：两侧髂前上棘一高一低、一前一后
四、肌肉围度：两条大腿一样粗吗
五、O 型腿、X 型腿：膝内外侧受力怎么变，哪些肌肉变短
六、髌骨位置、下肢旋转与胫骨扭转
七、Q 角、踝与足的朝向，以及其他观察

几个容易被忽略的细节：
· 骨盆一转，两只脚底的压力分布跟着变
· 光线投下的影子，会让两侧大腿看起来粗细不同
· Q 角站着量比躺着准，偏大也不等于一定出膝问题
· 小时候的踝部骨折，几十年后还看得出来
· 脚尖朝向不对称，先让对方走几步再站好看一次

内容偏专业，自我放松和拉伸部分普通读者也能看懂，建议收藏备查。具体手法请在专业人员指导下进行。

#体态评估 #骨盆侧倾 #高低肩 #O型腿 #X型腿 #膝内扣 #外八字 #髌骨 #扁平足 #站姿 #骨科科普"""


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
