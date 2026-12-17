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

TITLE = "减下去怎么不弹回来？2026共识解读"

CONTENT = """《成人肥胖反弹预防与长期体重维持管理专家共识（2026版）》11月发表在中华糖尿病杂志，20条推荐，专门讲“减完之后”这件事。

挑几处读着有意思的：
· 每天秤上差1~2 kg 多半是水分，不算反弹。用药减重的，停药后2年内回升超过已减体重的一半，才叫显著反弹。
· 反弹不是意志力差。身体会开“省电模式”，饥饿信号变强，脂肪细胞还带着“肥胖记忆”。
· 停药后体重平均每月回升约0.4 kg，按模型推算约1.7年回到原点，所以共识建议达标后可以长期药物维持，别自己说停就停。
· 维持期每周150分钟运动不够，要200~300分钟，再加2~3次抗阻。
· 称体重贵在坚持得稳：每周称6天以上，晨起空腹、同衣同秤。
· 强化随访至少12个月，之后每年至少1次，管理不终止。

这次换了手账风，17张，压轴一张是“防反弹小抄”，可以截图贴冰箱上。内容为个人读书整理，非原文转载，仅供交流参考，如有侵权请联系删除。

#体重管理 #减肥 #减重 #反弹 #肥胖 #健康生活 #内分泌 #营养 #运动 #专家共识 #读书笔记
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
