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

TITLE = "肌骨查体㉑｜足跟痛、前足痛与应力骨折"

CONTENT = """门诊里常听人说：早上下床刚踩下去，脚跟像扎了钉子；拇外翻越来越明显，穿鞋都磨；前脚掌一走路就烧着痛，脱了鞋反而舒服；加练之后，脚背某一点越来越痛。这些常见的足部痛，查法各有门道。

一、足跟痛先分三类：足底筋膜病是起步痛、筋膜止点压痛；跟骨应力骨折挤压试验阳性；脂肪垫萎缩各种挤压都不诱发，痛点在跟底负重处。

二、拇外翻不只看角度：查跖趾关节和籽骨有无关节炎，查第 1 跖列，与健侧比移动超过 1 cm 为过度活动。女性发生率约为男性 15 倍。

三、跖痛症是症状不是诊断：光脚走减轻想到 Morton 神经瘤，光脚走加重想到跖趾关节问题；垂直抽屉试验查小趾跖趾关节是否不稳，特异度 99.8%。

四、应力骨折：骨头上的钝痛，越动越痛、休息减轻。被动内翻痛提示第 5 跖骨，挤压痛提示跟骨，单足跳试验可作筛查。

五、X 线早期假阴性率可高达 87%；临床怀疑时先 CT 找骨折线，CT 阴性再用 MRI 看应力反应。

六、内踝、距骨颈、舟骨中央背侧、第 5 跖骨近端、拇趾籽骨属于高危部位，愈合慢、易不愈合。

七、单侧高弓内翻、走路绊脚、反复崴脚，要想到 CMT；Morton 神经瘤多在第 3 趾蹼，Mulder 征敏感度 94–98%，但这个病可能被过度诊断。

几个容易被忽略的细节：
· 足底瘀斑有时是轻微 Lisfranc 损伤仅有的线索
· 每位前足痛的人都应做 Silfverskiöld 试验
· 二分籽骨常为双侧、边缘光滑，别当成骨折
· 女性要问月经、进食问题和近期体重下降
· 多个趾蹼都痛时，先别下 Morton 神经瘤的结论

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#足跟痛 #足底筋膜 #拇外翻 #跖痛症 #应力骨折 #Morton神经瘤 #高弓足 #足踝 #体格检查 #运动医学 #读书笔记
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
