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

TITLE = "ACL重建术后膝关节感染共识2026解读"

CONTENT = """前交叉韧带重建做得越来越多，术后感染虽然少见（文献报道 0.14%~1.7%），一旦发生却很棘手：移植物和内固定物表面容易形成生物膜，拖久了软骨和移植物都保不住。

今年《中华骨科杂志》刊出了国内首部针对这个问题的专家共识，12 条推荐意见全部是高度共识。这组卡片把每一条拆开讲清楚：

一、定义：术后 90 天内发生在深部切口、关节腔、骨隧道的感染；≤30 天为早期，31~90 天为晚期
二、五个信号：疼痛肿胀、发热、皮温高、渗液或窦道、活动受限；表皮葡萄球菌感染可以很不典型
三、CRP 看走势：3~5 天达峰后应回落，降得慢或二次升高要警惕
四、先穿刺再用抗菌药物，需氧 + 厌氧培养，反复阴性可考虑 mNGS
五、确诊：关节液白细胞 >20×10⁹/L 且中性粒 >90%，或培养阳性，或病理化脓
六、抗菌药物共 4~6 周：静脉 ≥2 周 + 口服 2~4 周；效果不好尽早关节镜清理
七、什么时候再清理，什么时候该把移植物拿掉
八、二期翻修的三个前提，间隔不少于 3 个月
九、愈合达标线、三阶段功能恢复和围术期预防要点

文中配图均来自 CC BY 开放获取文献，已在图下注明出处；CRP 曲线为示意图。

内容依据：前十字韧带重建术后膝关节感染诊疗专家共识（2026 版）. 中华骨科杂志, 2026, 46(21): 1393-1400. 本文为读书整理，非原文转载，仅供交流参考，如有侵权请联系删除。

#前交叉韧带 #ACL重建 #膝关节 #运动医学 #关节感染 #专家共识 #运动损伤 #骨科 #术后管理 #健康科普 #读书笔记"""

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
