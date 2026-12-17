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

TITLE = "肌骨查体⑫｜髋的解剖、发育不良与骨关节炎"

CONTENT = """门诊里常听人说：孩子两条腿的皮纹不一样，要不要紧；年轻时跑跳没事，现在久坐、爬楼梯大腿根就酸痛；年纪大了穿袜子、系鞋带越来越费劲；走路时大腿外侧总是“咔”一声。髋的问题，很多从查体就能看出方向。

一、髋臼盂唇前方纤维走向更“吃亏”，前方撕裂更多见
二、单腿站立时外展肌拉住骨盆，无力就出现 Trendelenburg 步态
三、新生儿看皮纹、长短和外展，Ortolani 试验更常用
四、3 个月内首选超声，Graf 分型看 α 角是否 ≥60°
五、成人髋发育不良：活动后腹股沟痛，屈曲和内旋往往正常
六、骨关节炎常见腹股沟痛，可放射到膝；FABER、FADIR 与对侧比较
七、弹响髋分内外：内侧多听得到，外侧多看得见

几个容易被忽略的细节：
· 膝痛的中老年人，别忘了查一下髋
· 8–12 周以后，新生儿髋手法检查不再可靠
· 下肢长度差要站着评估，才能看到骨盆是否平衡
· 坐下、起身的动作，也能看出髋旋转是否丢失
· 坐骨结节外侧压痛和内侧压痛，指向的问题不同

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#髋关节 #髋关节发育不良 #髋关节炎 #弹响髋 #腹股沟痛 #大腿根疼 #股骨髋臼撞击 #新生儿髋 #运动损伤 #体格检查 #肌骨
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
