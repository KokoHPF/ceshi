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

TITLE = "肌骨查体⑥｜肘关节不稳与神经卡压"

CONTENT = """门诊里常听人说：肘以前脱过一次，之后撑着扶手站起来总觉得要错开；投球投到一半肘内侧一阵疼，球速掉了；前臂说不清的酸胀，小指和无名指发麻。前两种多和韧带有关，后一种要往神经卡压上想。

一、肘关节不稳常见两类：后外侧旋转不稳多来自脱位，外翻不稳多来自反复投掷
二、触诊内侧副韧带要屈肘 50–70°，让屈肌让开位置
三、外侧轴移试验清醒时不敏感，撑椅、俯卧撑、桌面复位试验更好用
四、外翻应力试验屈肘 20–30°、前臂旋前，开口只多 1–2 mm，必须和健侧比
五、动态外翻应力试验在 120°–70° 之间复现内侧痛
六、桡神经分支：骨间后神经、桡管、Wartenberg 综合征
七、正中神经和尺神经：旋前圆肌综合征、骨间前神经、肘管综合征

几个容易被忽略的细节：
· 外翻应力放在旋后位做，轻度外侧不稳会伪装成内侧松弛
· 内侧副韧带压痛敏感但特异度低，要结合位置判断
· 抗阻旋后时屈肘更痛偏向神经，伸肘更痛偏向二头肌腱
· 旋前圆肌综合征夜间麻木不明显，Phalen 征阴性
· 肌电图阴性不能排除神经卡压，颈椎和腕部要一起查

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#肘关节 #肘痛 #肘关节脱位 #投掷肘 #棒球 #尺神经 #肘管综合征 #手麻 #神经卡压 #体格检查 #运动损伤"""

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
