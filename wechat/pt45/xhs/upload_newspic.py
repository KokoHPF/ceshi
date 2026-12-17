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

TITLE = "肌骨查体⑰｜踝扭伤、下胫腓与跟腱"

CONTENT = """门诊里常听人说：崴了脚，肿得像馒头，不知道要不要拍片；扭伤好几次了，走在不平的路上还是发软；打球时后脚跟“啪”一下，像被人踢了一脚。踝的检查，时机和方法都很关键。

一、渥太华规则：四个压痛点加能否走 4 步，帮你决定要不要拍片
二、急性期肿痛查不准，伤后 4–5 天再细查更可靠
三、前抽屉查距腓前韧带，外侧皮肤凹陷就是“吸吮征”
四、距骨倾斜查跟腓韧带，比健侧多 5° 以上要警惕
五、高位踝扭伤：挤压、外旋试验敏感度低，但阳性时价值高
六、跟腱断裂三查：摸凹陷、捏小腿、看静息位
七、跟腱病分中段和止点，背伸后压痛减轻是线索

几个容易被忽略的细节：
· 外侧韧带断裂的人，不少内踝和下胫腓处也会压痛
· 压痛沿小腿往上越高，下胫腓损伤往往越重
· 还能踮脚不代表跟腱没断，其他肌肉可以代偿
· 约 1/4 的跟腱断裂因延误或误诊没有及时处理
· 慢性外侧不稳的人，约两成合并三角韧带伤

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#踝关节 #崴脚 #踝扭伤 #韧带损伤 #高位踝扭伤 #跟腱断裂 #跟腱炎 #运动损伤 #足踝 #体格检查 #肌骨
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
