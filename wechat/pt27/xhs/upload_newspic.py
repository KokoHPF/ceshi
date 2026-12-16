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

TITLE = "常见肌肉问题手法处理⑪｜体态评估·侧面"

CONTENT = """门诊里常听人说：站着总觉得腰往前挺、肚子往前凸；膝盖往后顶着站才舒服；久坐尾骨隐隐作痛；脚底一踩全平，走久了脚心发酸。从侧面看一眼，很多问题就有了方向。

一、铅垂线：放在外踝稍前方，看它是否平分腿、膝和骨盆
二、骨盆前倾：哪些肌肉变短、哪些被拉长
三、骶骨与腰：前倾、后倾对骶髂关节和腰椎的影响
四、骨盆后倾：腰变平，久坐尾骨可能疼
五、膝过伸与膝屈曲：侧面、背面、正面各看什么
六、踝的位置：背屈多了还是少了
七、高弓足与扁平足：费斯线、脚印和分级

几个容易被忽略的细节：
· 前倾、后倾做不出来，可能本来就已经在那个位置
· 从左侧看却能看到更多右腿膝窝，提示右膝过伸
· 膝肿胀会掩盖膝屈曲，要加测屈伸活动度
· 蘸湿脚踩在纸上，就能粗略看出足弓高低
· 扁平足看足舟骨是否落到费斯线下方

内容偏专业，自我放松和拉伸部分普通读者也能看懂，建议收藏备查。具体手法请在专业人员指导下进行。

#体态评估 #骨盆前倾 #骨盆后倾 #膝超伸 #膝过伸 #高弓足 #扁平足 #足弓 #腰椎前凸 #尾骨痛 #骨科科普"""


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
