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

TITLE = "肌骨查体④｜肩周神经卡压、冻结肩与投掷肩"

CONTENT = """门诊里常听人说：肩膀后面一块肉好像瘪下去了；肩膀转不动、梳头够不着，夜里也疼；打球的人说投出去的球没以前快了，胳膊发沉。这些情况，分别要往神经、关节囊和投掷适应上去想。

一、肩胛上神经：只有冈下肌弱看冈盂切迹，冈上冈下都弱看肩胛上切迹
二、冈上肌、冈下肌的试验：Jobe、Yocum、Patte、抗阻外旋
三、肌皮神经：屈肘在旋后位、旋前位各测一次
四、腋神经：三角肌前、中、后三部分分开测，加 Akimbo 试验
五、僵硬肩：丢的是被动活动度，冻结肩各个方向都受限
六、投掷的六个时相，投掷肩外旋多、内旋少
七、投掷肩查体：先查整条动力链，再做盂唇试验和胸廓出口检查

几个容易被忽略的细节：
· 冈上肌和肱二头肌能代偿外展，能抬手不代表三角肌没问题
· 旋后位屈肘有肱桡肌帮忙，旋前位才看得清真实力量
· 冻结肩的磁共振假阳性不少，常被报成肩袖部分撕裂
· 僵硬肩一定要拍 X 线，别漏掉骨关节炎、钙化和肿瘤
· 投掷侧内旋比对侧少 20° 以上称为 GIRD，要与对侧比较

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#肩关节 #肩痛 #冻结肩 #肩周炎 #肩关节僵硬 #神经卡压 #腋神经 #投掷肩 #棒球 #体格检查 #运动损伤"""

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
