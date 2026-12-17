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

TITLE = "肌骨查体⑲｜足的解剖、力学与活动度"

CONTENT = """门诊里常听人说：脚“往里崴、往外翻”到底怎么说才准确？足弓靠什么撑着？拇外翻为什么越来越歪？其实，想看懂足部检查，先得把骨、关节和运动术语理清楚。

一、26 块骨分三段：后足（距骨、跟骨）、中足（舟骨、骰骨、3 块楔骨）、前足（跖骨、趾骨）。Chopart 关节在后足与中足之间，Lisfranc 关节在中足与前足之间。

二、距下关节像一个“足的髋臼”：距骨头坐在跟骨、舟骨和弹簧韧带围成的窝里。内翻约 25–30°，外翻约 5–10°。

三、Lisfranc 三柱活动差别大：内侧柱约 3.5 mm，中间柱只有约 0.6 mm，外侧柱可达 13 mm。第 2 跖骨基底嵌在楔骨之间，像拱心石。

四、纵弓的静力支撑：弹簧韧带复合体、三角韧带浅层、长足底韧带和足底腱膜一起出力。

五、运动术语：旋前 = 背伸 + 外展 + 外翻，旋后 = 跖屈 + 内收 + 内翻。各学会说法不一，记录时注明所用定义。

六、拇外翻时拇长伸肌腱向外偏移，反而成了让拇趾内收的力量，畸形越拉越重；籽骨加大了拇趾的屈曲力臂。

七、手机也能量踝：倾角类应用测得的跖屈均值 62.96°，量角器为 62.79°，两者无显著差异。负重背伸要两侧对比。

几个容易被忽略的细节：
· 距骨上没有肌腱附着
· 第 1、2 跖骨基底之间没有背侧或足底韧带相连
· 拇外翻时籽骨跟着近节趾骨走
· 跖骨倾角从第 1 到第 5 依次减小（18–25° 到 5°）
· 跗骨联合时足很难摆到旋后位，两侧对比一目了然

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#足部解剖 #足踝 #距下关节 #Lisfranc #足弓 #拇外翻 #踝关节活动度 #体格检查 #运动医学 #肌骨 #读书笔记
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
