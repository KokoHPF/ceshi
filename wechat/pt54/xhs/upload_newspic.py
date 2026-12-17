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

TITLE = "体内有植入物能做核磁吗？2026共识解读"

CONTENT = """起搏器、人工耳蜗、脑深部电刺激器、动脉瘤夹、骨科内固定……体内有植入物的人越来越多，需要做核磁的也越来越多。能不能做、在什么条件下做，靠的不是经验，而是标签和流程。

今年《磁共振成像》刊出了《体内植入物患者行 MRI 检查全流程管理专家共识（2026）》，共 19 条推荐意见和 3 份附件。这组卡片换了一种更醒目的排版，按"检查前—检查中—检查后"拆开讲：

一、先看标签：MR Safe / MR Conditional / MR Unsafe，再加"状态未确定"和"非 MRI 条件系统"，一共 5 类
二、多学科一起筛，高风险者单独签慎用知情同意书
三、伪影提前预判，条件允许优先 1.5 T
四、脑深部电刺激器、人工耳蜗、心脏电子器械、输液泵、动脉瘤夹、眼内植入物，各自的要点
五、多发植入物、孕妇、无法自述、急诊四种特殊情况
六、四区管理和双重筛查，急救配置与检查前程控
七、摆位、SAR 限值、分级监测和异常处置
八、检查后再程控、留观 30 分钟、1~3 个月随访
九、附件：标准化检查流程图，临床科室确认单和风险评估表的要点重排

文中 X 线与 CT 图片均来自 CC BY 开放获取文献，已在图下注明出处；MR 标签图形按通用样式重绘。

内容依据：Chin J Magn Reson Imaging, 2026, 17(11): 1-11. 本文为读书整理，非原文转载，仅供交流参考，如有侵权请联系删除。

#核磁共振 #MRI #植入物 #心脏起搏器 #人工耳蜗 #影像科 #专家共识 #放射科 #检查须知 #健康科普 #读书笔记"""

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
