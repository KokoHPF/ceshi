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

TITLE = "《中国痛风诊治指南》2026解读"

CONTENT = """门诊里常听人说：痛风不痛了，药是不是就能停？尿酸降到多少才算好？啤酒不喝了，饮料还能喝吗？《中国痛风诊治指南（2026）》围绕 11 个临床问题给出了新推荐，这里整理成一套速查卡。

一、诊断：参照 2015 年 ACR/EULAR 分类标准；在关节液或痛风石中找到尿酸盐结晶即可确诊。影像首选关节超声或双能 CT，病程短时双能 CT 容易漏。

二、评估：按阶段多维度评估，不建议只凭血尿酸判断疾病活动性。

三、急性发作：非甾体抗炎药、秋水仙碱、糖皮质类固醇都是一线，首选非甾体抗炎药；一线不行可考虑 IL-1 抑制剂。

四、何时降尿酸：每年发作 2 次及以上、有痛风石或慢性痛风性关节炎；首次发作但血尿酸 ≥ 540 μmol/L、年龄 < 40 岁或有合并症，也建议启动。

五、降到多少：血尿酸持续 < 360 μmol/L；有痛风石者 < 300 μmol/L，直到痛风石消退。

六、怎么选药：无禁忌者首选别嘌醇，从低剂量起步，用前尽量查 HLA-B*5801；用促排泄药要每天喝水 2000–3000 ml。

七、防发作与长期管理：开始降尿酸时联用小剂量秋水仙碱至少 3–6 个月；按节奏随访，戒酒、少喝含糖饮料，并筛查心、肾、代谢合并症。

几个容易被忽略的细节：
· 痛风石遇到破溃、感染、压迫神经，不必等尿酸达标再处理
· 择期外科处理前，血尿酸宜降到 300 μmol/L 以下
· 达标后每 3 个月复查，连续两次达标且稳定可延长到 6 个月
· 急性发作期，受累关节不做高强度或负重运动
· 痛风者慢性肾脏病风险约为无痛风者的 5.61 倍

内容偏专业，建议收藏备查。具体用药请在专业人员指导下进行。

#痛风 #高尿酸血症 #尿酸 #痛风指南 #秋水仙碱 #别嘌醇 #痛风石 #风湿免疫 #慢病管理 #健康科普 #读书笔记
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
