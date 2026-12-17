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

TITLE = "肌骨查体⑳｜后足不稳、力线与肌腱病"

CONTENT = """门诊里常听人说：脚踝崴了好多次，外踝也查过了，可走不平的路还是打软腿；中足肿了几天，以为是扭伤；脚越走越扁，鞋跟内侧磨得厉害；一跑坡，脚踝前面就痛。这几类问题，都要在后足和中足里找答案。

一、距下不稳常被踝不稳“盖住”：慢性踝不稳的人中，可高达约 80% 合并距下不稳。跟腓韧带是距下复合体主要的稳定结构。

二、距下不稳的查法：内侧距下滑移、前外侧抽屉，加上距骨倾斜和前抽屉，四项都和健侧对比；临床诊断看五条标准里是否满足四条。

三、Lisfranc 损伤约 20% 被漏诊或晚发现。足底瘀斑、跗跖关节压痛、第 1 趾蹼背侧感觉改变、琴键试验、拇趾与第 2 趾间隙增大，都是高度提示信号。

四、Lisfranc 要拍负重片：正位第 2 跖骨内缘对齐中间楔骨，第 1、2 跖骨基底间距不超过 2 mm；斑点征提示韧带撕脱。

五、后足力线先看鞋底磨损和足底胼胝，再从后面数脚趾（多趾征），从前面看脚跟（躲猫猫征）。

六、Coleman 木块试验：让第 1 跖列悬空，后足内翻能纠正，说明是前足驱动；纠正不了，说明已僵硬或问题在后足。

七、后足肌腱病的核心是“太早、太多、太频繁”：疼痛与负荷剂量相关，沿肌腱压痛较特异；胫后、胫前、腓骨、拇长屈、拇长伸五条肌腱各有抗阻诱发方法。

几个容易被忽略的细节：
· 高弓内翻足，尤其单侧的，要做完整的神经系统检查
· 距下活动度检查时踝要保持中立，内翻约为外翻的 2 倍
· 查跟腱紧张前，先把后足扳到中立位
· 拇长屈肌腱卡压：踝中立位伸不动拇趾，跖屈位却能伸开
· 喹诺酮类、类固醇药物、他汀等药物与肌腱病有关

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#足踝 #距下关节 #Lisfranc #后足力线 #扁平足 #高弓足 #胫后肌腱 #肌腱病 #体格检查 #运动医学 #读书笔记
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
