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

TITLE = "退行性脊柱侧弯专家共识2026解读"

CONTENT = """门诊里常有五六十岁的人拿着片子问：年轻时背挺直的，怎么上了年纪反而弯了？

这类多半是退行性脊柱侧弯——椎间盘一侧先塌、小关节增生、骨头变松，几样叠在一起，脊柱慢慢歪了。

今年 12 月，《中华医学杂志》刊出《退行性脊柱侧弯专家共识（2026 版）》，围绕 12 个临床问题给出 24 条推荐意见。我把它拆成了 18 张卡，重点如下：

一、诊断：站立位 X 线 Cobb 角 ≥10°，加上至少两项退变特征，再结合症状。先排除神经系统疾病、代谢性骨病、肿瘤或感染等。
二、影像：站着拍全脊柱 + 动力位是首选；MRI 看神经受压；CT 三维重建用于术前规划。
三、分型：SRS-Schwab 看形态，Berjano、南京鼓楼、MISDEF 用来选术式，但决策主要看症状。
四、保守：核心训练打底，合并骨质疏松要全程管理；保守方法不能逆转退变。
五、外科指征：规范保守 3 个月以上无效且影响生活，或出现进展、失代偿。
六、术前：影像三件套，骨质量评估用 DXA 联合 CT HU 值。
七、术式与范围：局部压迫以减压为主，整体失衡才考虑融合和截骨，截骨"宁小勿大"；UIV 多在 T10~L2，LIV 慎止于 L4。
八、术后与随访：四阶段阶梯管理，影像和功能一起评；随访按风险分层。
九、预防：姿势管理、核心训练、抗骨质疏松，这一条是 Ⅰ 级证据。

卡片中的 X 线图片来自开放获取文献（CC BY）。内容为个人读书整理，偏专业，建议收藏备查；个体情况请听从专业人员意见。
非原文转载，仅供交流参考，如有侵权请联系删除。

#脊柱侧弯 #退行性脊柱侧弯 #腰背痛 #脊柱健康 #骨质疏松 #专家共识 #脊柱外科 #核心训练 #老年健康 #健康科普 #读书笔记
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
