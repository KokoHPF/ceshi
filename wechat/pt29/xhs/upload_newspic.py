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

TITLE = "肌骨查体①｜盂肱关节活动度"

CONTENT = """门诊里常听人说：胳膊抬到一半就疼，再往上又不疼了；手背到身后够不着后背；打完一季球，投掷那侧的肩膀转不过来。肩的问题，很多从活动度上就能看出端倪。

一、盂肱关节：活动度大、稳定性差，稳定主要靠肌肉
二、肩痛定位：肩关节本身的痛常止于肘，颈源性的痛从耳根放射到肩胛
三、主动与被动活动度：两者都受限，先想到粘连性关节囊炎或骨关节炎
四、休息位：外展约 40°、前屈 30°、旋转中立
五、外展、内收、前屈：疼痛弧 60–120° 提示肩峰下撞击
六、后伸与内外旋：背后摸脊柱的 Constant 分级
七、GIRD 与肩功能评分：Constant 与牛津肩评分

几个容易被忽略的细节：
· 外展在肩胛平面里测，纯冠状面外展会让前方结构受力
· 冈上肌启动外展的头 15°，之后由三角肌接力
· 背后摸脊柱还用到肘、腕、手，不只反映肩内旋
· 投掷运动员优势侧外旋常增大，内旋比对侧少 20° 以上即为 GIRD
· 测旋转时要固定肩胛，防止肩胛胸壁关节代偿

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#肩关节 #肩痛 #肩关节活动度 #肩峰下撞击 #冻结肩 #肩袖 #GIRD #投掷肩 #体格检查 #运动损伤 #骨科科普"""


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
