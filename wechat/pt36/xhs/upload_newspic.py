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

TITLE = "肌骨查体⑧｜腕手活动度与尺侧腕痛"

CONTENT = """门诊里常听人说：拧毛巾、开门把手时手腕小指那一侧疼；撑着桌子起身，腕外侧一阵刺痛；手腕摔过一次，之后转动时总有“咔哒”声。腕痛先分桡侧还是尺侧，再按压痛点和试验一步步缩小范围。

一、桡骨绕尺骨旋转约 135°，下尺桡关节主要靠 TFCC 里的桡尺韧带稳住
二、近排腕骨容易失稳：舟月韧带断裂可见间隙增宽和 DISI
三、腕屈伸用背—掌侧法量更可靠，几种方法不要混用
四、拇指对掌可用 Kapandji 评分，手指建议在握拳位量
五、压痛点地图：第 1 伸肌间室、鼻烟窝、3–4 入口、尺骨小凹
六、浮动试验、琴键试验查下尺桡关节稳定性，研磨试验查 TFC
七、尺侧腕伸肌问题用协同试验和半脱位试验区分

几个容易被忽略的细节：
· 中立位浮动试验有 5 mm 以内的移动可以是正常的，旋前、旋后位不应有
· 主动伸不直但被动可以伸直，是伸直迟滞，不是挛缩
· 与白人相比，华人屈腕更多、伸腕更少
· 看到桡骨头骨折，也要摸一摸腕尺侧
· 尺侧腕伸肌腱炎也会让研磨试验阳性，别全算在 TFCC 头上

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#手腕疼 #腕关节 #三角纤维软骨 #TFCC #腱鞘炎 #妈妈手 #鼠标手 #手部 #体格检查 #运动损伤 #肌骨"""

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
