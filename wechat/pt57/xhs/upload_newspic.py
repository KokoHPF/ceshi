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

TITLE = "咳嗽诊治指南2026版解读"

CONTENT = """咳了三周还没好，算不算慢性咳嗽？要不要上抗菌药？
中华医学会呼吸病学分会刚更新了咳嗽诊治指南（2026年版），28 个临床问题、28 条推荐。整理成 18 张卡片，按“分类—机制—检查—急性—亚急性—慢性—难治—儿童”的顺序排好了。

几个值得记住的点：
· 按病程分三类：急性 <3 周，亚急性 3~8 周，慢性 >8 周
· 慢性咳嗽先想五个常见病因：咳嗽型哮喘、UACS、EB、胃食管反流性咳嗽、变应性咳嗽，合计占 70%~95%
· 本版把咳嗽变异性哮喘和咳嗽优势型哮喘统称为“咳嗽型哮喘”
· 急性支气管炎、儿童急性咳嗽，都不推荐常规用抗菌药
· 难治性慢性咳嗽：加巴喷丁、语言病理干预、P2X3 受体拮抗剂
· 儿童不推荐常规用镇咳药，2 岁以下不用右美沙芬

每条后面的（2B）（1A）是推荐强度和证据质量，卡片第 2 张有读法。
配图来自 CC BY 文献插图，已改成中文标注。
内容据指南原文整理，仅供交流参考，如有侵权请联系删除。具体用药请遵医嘱。

#咳嗽 #慢性咳嗽 #咳嗽变异性哮喘 #呼吸科 #临床指南 #指南解读 #胃食管反流 #鼻后滴流 #儿童咳嗽 #医学科普 #读书笔记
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
