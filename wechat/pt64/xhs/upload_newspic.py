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

TITLE = "冲击波国际专家共识解读"

CONTENT = """冲击波在门诊和运动队里用得越来越多，但参数五花八门：有人打 1500 下，有人打 3000 下；有人隔三天，有人隔两周。BJSM 2025 年这份国际共识，请了 13 个国家的 41 位专家，三轮匿名投票，118 条陈述里有 69 条达成一致。

几条读下来印象比较深的：

1. 叫法先分清。聚焦式才算真正的冲击波，发散式建议叫“径向压力波”，写病历和文章时要注明是哪种、用的哪档能量。

2. 足底筋膜病、止点性跟腱病、近端腘绳肌腱病、肘外侧伸肌腱病，专家全票推荐；膝骨关节炎没过共识线。

3. 肌腱筋膜：不用局麻，按痛点定位，低中能量，间隔 1~2 周，共 3~5 次。骨的问题：聚焦式加高能量，至少 3~4 次。

4. 疗程期间避开非甾体抗炎药和氟喹诺酮类；肌腱、筋膜病打完不限活动、不限负重，在赛季中的运动员也一样。

5. 冲击区有活动性肿瘤不打，聚焦式不打在肺所在区域。

另外，每个部位打多少下、骨病多久复查、类固醇注射后隔多久，这些都还没有共识，卡片里把专家投票的分布也画出来了，方便对照自己的做法。

原文：Rhim HC, et al. Br J Sports Med 2025;59:1287-1301。图表为自己重绘，照片为 CC BY 文献插图。仅供交流参考，如有侵权请联系删除。

#冲击波 #运动医学 #肌腱病 #足底筋膜炎 #跟腱 #网球肘 #骨应力损伤 #专家共识 #运动损伤 #读书笔记 #骨科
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
