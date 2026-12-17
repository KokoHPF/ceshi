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

TITLE = "肌骨查体⑩｜手指肌腱、手部感染与类风湿"

CONTENT = """门诊里常听人说：打球时手指被撞了一下，指尖就再也伸不直；手腕一转就“咔哒”一声；手指被扎了个小口，两天后整根肿得像香肠；类风湿多年，小指突然抬不起来了。手上的肌腱、腱鞘和关节问题，查体能告诉我们很多。

一、休息位看手指排列，某根手指“掉队”，先想到肌腱断了
二、腱固定效应：屈伸腕时手指不跟着动，提示肌腱断裂
三、掌指关节的伸直只靠指总伸肌，指间关节能伸不代表伸肌腱完好
四、Elson 试验查中央束：远侧指间关节变硬说明中央束断了
五、查指浅屈肌要把其他手指按住；小指查不出时先看另一只手
六、屈肌腱鞘感染看 Kanavel 四征，少一条也不能排除
七、类风湿手：先量活动度，再看捏、握、钩，用 Bunnell 试验查内在肌

几个容易被忽略的细节：
· 无移位的桡骨远端骨折后，拇长伸肌也可能断
· 掌指关节弹响不一定是扳机指，可能是矢状束断了
· 指缘、指腹感染不越过远侧指间关节，腱鞘感染整根手指都肿
· 拇指、小指腱鞘与腕部滑囊相通，感染会往上走
· 类风湿腕尺骨头“翘起”，多半是腕骨向掌侧下沉

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#手指伸不直 #锤状指 #扳机指 #腱鞘炎 #妈妈手 #类风湿关节炎 #手部感染 #肌腱断裂 #手外科 #体格检查 #肌骨"""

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
