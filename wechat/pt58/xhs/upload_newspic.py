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

TITLE = "围术期止血药物分场景用药解读"

CONTENT = """TXA（一种抗纤溶药）是不是开刀前都该来一支？这份共识的答案是：不一定。
《中国药房》2026 年刊出成人围术期止血药物分场景临床应用专家共识，80 名专家、9 条推荐，按骨科、心外、普外肝胆、神外、耳鼻喉口腔、妇产、乳腺整形烧伤、局部材料与抗凝逆转逐个场景讲。整理成 18 张卡片。

几个值得记住的点：
· 先控源再用药，不推荐任一止血药跨术式常规预防使用
· TKA / THA 推荐 TXA（1B），体外循环心脏外科推荐 TXA（1A）
· 肝癌肝切除不建议常规预防用 TXA：输血没减少，并发症反而升高
· 产后出血确诊后 3 h 内静滴 TXA 1 g，但不对所有产妇常规预防
· 纤维蛋白原、PCC、rFⅦa 只在明确缺乏或危及生命时用
· 华法林相关大出血：维生素 K + 4F-PCC，剂量按 INR 分层
· 服抗凝药拔牙：华法林 INR 达标一般不停药，局部 TXA 含漱 + 压迫缝合

卡片第 3 张有分级读法，第 7 张把几项关键研究的数字放在一张图里。
照片来自 CC BY 文献插图，数据图为编者重绘。
内容据共识原文整理，原文版权归原刊，仅供交流参考，如有侵权请联系删除。具体用药请遵医嘱。

#止血 #TXA #围术期管理 #临床药学 #专家共识 #骨科 #麻醉 #产后出血 #抗凝 #读书笔记 #药学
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
