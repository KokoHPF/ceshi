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

TITLE = "肌骨查体⑯｜膝的力线、滑囊与前膝痛"

CONTENT = """门诊里常听人说：跑着跑着大腿后面一抽；膝盖前面鼓了个包，一跪就痛；腿弯后面有个“水泡”；久坐看完电影站起来，膝盖前面酸痛。膝周的问题不全在关节里，肌肉、神经、力线和滑囊都要查到。

一、大腿肌肉拉伤多发在肌腱连接处，摸到凹陷提示撕裂较重
二、慕尼黑分类把损伤分成功能性和结构性，MRI 阴性不代表没问题
三、足下垂查内翻：内翻也无力，病变就不只在腓总神经
四、看力线要前、后、侧三面，再配合站立位全长片
五、髌前滑囊炎先分感染和非感染，两侧皮温差 ≥2.2 °C 要警惕
六、腘窝囊肿多与关节内问题有关，伸直时硬、屈膝时软
七、髌股疼痛常说不出具体痛点，单腿蹲和台阶下降更能看出问题

几个容易被忽略的细节：
· 取腱后膝前内侧“牙痛样”痛，可能是隐神经髌下支受累
· 跪压、跷腿、体重骤减都可能压到腓骨颈的神经
· 鹅足滑囊炎常和膝骨关节炎同时存在
· 腘窝囊肿破裂后小腿肿痛，容易被当成血栓
· 髌骨被动滑动正常约 2 份，两侧对比才有意义

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#膝关节 #膝盖疼 #髌骨 #滑囊炎 #腘窝囊肿 #肌肉拉伤 #足下垂 #下肢力线 #跑步膝 #体格检查 #肌骨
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
