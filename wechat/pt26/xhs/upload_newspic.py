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

TITLE = "手法处理⑩｜体态背面看：长短腿、足外翻"

CONTENT = """门诊里常听人说：两条腿好像不一样长，裤脚总是一边拖地；站着时膝盖往里转，脚尖却朝前；鞋底总是内侧先磨平。从背后看，这些线索往往更清楚。

一、骨盆边缘：蹲在身后用手摸，比用眼看更稳妥
二、坐骨与腘绳肌：一侧骨盆抬高，两侧腿后侧长度不同
三、髂后上棘与臀横纹：腰下两个小窝、臀部褶皱一深一浅
四、骨盆旋转与髋内旋：背面和正面的发现要对得上
五、肌肉围度、膝窝与小腿中线
六、跟腱与足跟：足外翻、足内翻怎么认
七、足的朝向：从背后数一数能看到几根脚趾

几个容易被忽略的细节：
· 把骨盆想成桌面、大腿想成桌腿，侧倾的影响一下就懂
· 臀横纹是脂肪褶皱，不代表臀大肌下缘的位置
· 脚尖正对前方，也可能藏着髋内旋
· 足外翻时外踝更低，鞋底内侧磨得多
· 平常内八的人改成外八站，觉得别扭，可能是内旋肌紧

内容偏专业，自我放松和拉伸部分普通读者也能看懂，建议收藏备查。具体手法请在专业人员指导下进行。

#体态评估 #长短腿 #骨盆侧倾 #骨盆旋转 #髋内旋 #膝内扣 #足外翻 #足内翻 #扁平足 #跟腱 #骨科科普"""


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

    cards = sorted((HERE / "out").glob("card*.jpg"))[:20]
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
