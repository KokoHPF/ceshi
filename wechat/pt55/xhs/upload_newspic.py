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

TITLE = "肥胖相关合并症诊疗指南2026解读"

CONTENT = """《肥胖相关合并症临床诊疗指南（2026版）》12月刚在中华医学杂志刊出，34条推荐意见，覆盖心血管、脂肪肝、2型糖尿病、睡眠呼吸暂停、骨关节炎、多囊卵巢、高尿酸/痛风、胃食管反流8类合并症。

读下来印象较深的几处：
1. 腰围比体重更值得盯。男性≥90 cm、女性≥85 cm 就算腹型肥胖，BMI 不高也可能需要干预。
2. 减重目标按合并症来定。约5%开始改善血糖、血压、血脂；约10%起，脂肪肝、睡眠呼吸暂停和心脏才明显获益；超过15%才谈得上逆转肝纤维化。
3. 每种合并症都给了“优先推荐”的药物，第4张卡把原文图1重画成了一张对照表，一眼能看出哪种药在哪种合并症里证据更足。
4. 高尿酸人士减重要慢，每周0.5~1 kg，饿得太狠反而容易诱发痛风发作。
5. 老年人和肌少型肥胖，重点从“减多少”变成“保住肌肉”。
6. 停用这类药1年内，多数人会回升约三分之二的已减体重，所以按慢病长期管理。

18张卡按章节拆开，适合收藏后对照原文看。图片均为 CC BY 开放许可素材，内容为个人读书整理，非原文转载，仅供交流参考，如有侵权请联系删除。

#肥胖 #体重管理 #减重 #脂肪肝 #糖尿病 #高尿酸 #多囊卵巢综合征 #睡眠呼吸暂停 #内分泌 #临床指南 #读书笔记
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
