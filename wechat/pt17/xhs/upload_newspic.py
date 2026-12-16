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

TITLE = "常见肌肉问题手法处理①｜臀部、腹股沟、髋屈肌"
CONTENT = """门诊里常听人说：屁股疼了好几个月，坐久了更明显。也有跑步、踢球的人，大腿根一发力就疼。臀部、腹股沟、髋前侧，这几处的问题经常搅在一起，分不清从哪下手。

一、臀肌扳机点：三块臀肌各自的位置和牵涉痛；前臂压、屈肘加压；靠墙网球自我放松
二、梨状肌综合征：侧躺按着疼，不能当诊断；拉伸要一点点加量，书中引用的研究给出了参考角度
三、腹股沟拉伤：急性期不深按、不拉伸，亚急性期再开始轻柔推揉和主动拉伸
四、髋内收肌紧张：前臂、拳、肘三档力度；被动拉伸时稳住骨盆、护好腰
五、髋屈肌紧张：髋屈肌紧，不代表臀肌没力；髂肌、阔筋膜张肌怎么找、怎么放松

几个容易被忽略的细节：
· 3/4 侧卧对压力更敏感，屈肘几度，压力就会猛增
· 平衡差的人，别做单腿站的网球动作
· 有腰伤史的人，俯卧拉股直肌要格外小心
· 髂肌位置私密，动手前先说明、先征得同意

内容偏专业，自我放松和拉伸部分普通读者也能看懂，建议收藏备查。具体手法请在专业人员指导下进行。

#梨状肌综合征 #臀部疼痛 #腹股沟拉伤 #髋屈肌 #筋膜放松 #拉伸 #久坐 #运动损伤 #下肢疼痛 #软组织 #骨科科普"""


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
