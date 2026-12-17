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

TITLE = "常见肌肉问题手法处理②｜腘绳肌、股四头肌"

CONTENT = """门诊里常听人说：跑着跑着大腿后面一紧，第二天走路都疼。也有久坐的上班族，大腿后侧总是绷着，弯腰够不着脚尖。还有人半夜腿抽筋，疼醒好几回。

一、腘绳肌拉伤：轻、中、重三级怎么分；急性期先停深层推揉和拉伸，亚急性期轻推、主动拉伸、练力量
二、腘绳肌紧张：扳机点在哪、痛往哪放射；拇指、肘、网球三种放松；肌肉能量技术和三种软组织松解
三、腘绳肌抽筋：让股四头肌发力，抽筋就停下来；孕期夜间抽筋怎么拉伸
四、股四头肌紧张：几块肌肉的扳机点分布；用肘施压要有引导手；坐位锁定和网球自我松解

几个容易被忽略的细节：
· 疼痛消退远早于愈合完成，不疼了不代表长好了
· 大腿后侧往下放射的痛，不一定来自坐骨神经，也可能是腘绳肌扳机点
· 坐在网球上放松，大约 30 秒就要换个位置
· 抽筋时别用叩击类手法，它会让肌肉更兴奋
· 股四头肌扳机点常被腘绳肌拖累，先处理后侧，前侧才容易松开

内容偏专业，自我放松和拉伸部分普通读者也能看懂，建议收藏备查。具体手法请在专业人员指导下进行。

#腘绳肌 #股四头肌 #大腿后侧疼痛 #肌肉拉伤 #抽筋 #扳机点 #筋膜放松 #拉伸 #久坐 #运动损伤 #骨科科普"""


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
