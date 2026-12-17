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

TITLE = "肌骨查体⑬｜运动员腹股沟痛与儿童跛行"

CONTENT = """门诊里常听人说：踢球变向、射门时大腿根一阵刺痛，歇两周好了，一上场又犯；孩子感冒后突然一瘸一拐，说膝盖疼；十几岁的孩子偏胖，走路脚尖朝外，越来越跛。腹股沟和髋的问题容易叠在一起，查体要有顺序。

一、先分清痛在前方、外侧还是后方，再看疼痛性质
二、C 征：手扣在大转子上方，多是髋关节深部痛
三、按站、坐、俯卧、仰卧、侧卧的顺序查，坐位查内外旋骨盆更稳
四、儿童跛行先按年龄想，膝痛的孩子一定要查髋
五、Kocher 标准帮助区分化脓性关节炎和暂时性滑膜炎
六、长期腹股沟痛常是撞击、腹股沟结构和内收肌问题叠加
七、触诊腹股沟管外环、长收肌起点，FABER 试验价值较高

几个容易被忽略的细节：
· 坐位内旋减少，往往提示关节内问题
· 叩击足跟或支点试验疼痛，要警惕应力骨折
· 髋轻度屈曲外旋是孩子髋积液时的舒适姿势
· 股骨头骨骺滑脱有 25% 为双侧，另一侧也要留意
· 挤压试验单个价值有限，三种连起来看疼痛是否逐级加重

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#腹股沟痛 #运动员 #足球 #髋关节 #儿童跛行 #内收肌 #耻骨痛 #暂时性滑膜炎 #运动损伤 #体格检查 #肌骨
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
