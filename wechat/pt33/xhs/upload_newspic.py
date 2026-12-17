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

TITLE = "肌骨查体⑤｜肘活动度与肱二、三头肌腱"

CONTENT = """门诊里常听人说：胳膊伸不直，差一点就是伸不到头；摔了一跤手撑地，肘后面肿了，伸肘没劲；搬重物时肘窝“啪”一下，之后上臂前面鼓起一个包，拧螺丝使不上劲。这几种情况，分别要查活动度、肱三头肌腱和肱二头肌远端腱。

一、肘由三个关节共用一个关节囊，积液时肘常停在屈曲 70–80°
二、伸直位抗内外翻由骨、韧带、关节囊平分，屈曲位骨和内侧副韧带担大头
三、携带角男性约 11°、女性约 13°，要和健侧对比
四、量旋转时上臂贴身、屈肘 90°，伸肘量会被肩代偿
五、肱三头肌腱：能否抗重力伸肘是分界，配合 Viegas 试验和跌落试验
六、肱二头肌远端腱：量 BCI，摸腱膜，做钩拉试验
七、旋转试验、挤压试验、TILT 征，各有适用场景

几个容易被忽略的细节：
· 多数肘部问题先丢伸直，恢复时伸直也回来得晚
· 桡骨头骨折伴肘内侧肿痛，三头肌腱和内侧副韧带都要查
· X 线上鹰嘴上方的小骨片，可能是三头肌撕脱
· 腱膜完好时，二头肌远端腱回缩少，外形改变不明显
· 钩拉试验对部分撕裂不敏感，能钩住但疼也要警惕

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#肘关节 #肘痛 #肘关节僵硬 #肱二头肌 #肱三头肌 #肌腱断裂 #体格检查 #运动损伤 #健身 #力量训练 #肌骨"""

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
