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

TITLE = "肌骨查体·番外｜髋踝常用评分量表"

CONTENT = """门诊里常听人说：做完之后到底恢复得怎么样？“好多了”是好了多少？文献里的 HHS、HOOS、AOFAS 又都是什么？这一期作为番外，把书里髋和踝两章评分量表整理成一份速查。

一、评分量表多是患者报告结局（PROM）：由本人填写，把疼痛、功能和生活质量变成可以前后对比的数字。常见做法是一份通用量表（SF-36 / SF-12）加一份部位专用量表。

二、Oxford 髋评分 12 条，新版满分 48 分为好；旧版 60 分为差，方向相反，读文献要看清版本。

三、Harris 髋评分满分 100，含疼痛、功能、畸形、活动度，需要检查者参与；改良版 mHHS 只看疼痛和功能，髋关节镜前后常用。

四、HOOS 40 条，是 WOMAC 的扩展版，可同时算出 WOMAC，更适合较年轻、爱活动的髋骨关节炎人士；NAHS 面向影像诊断不明确的年轻髋痛。

五、爱运动的髋痛：HAGOS（37 条）、iHOT-33 / iHOT-12，都有中文验证版；髋外侧痛可用 VISA-G。

六、AOFAS 踝-后足评分用得多，但信度、效度都不足，美国足踝外科学会已呼吁停用；VAS 测疼痛，特异性低。

七、足踝专病量表按问题选：踝骨关节炎看 AOS、FFI，慢性踝不稳看 FAAM、FAOS、FADI；PROMIS 等自适应测验题少、填得快。

几个容易被忽略的细节：
· 不同量表的分数不能直接换算
· 随访要用同一量表、同一版本
· 自行翻译或删改条目，结果就不可比
· 分区计分的量表，各分区单独看更有信息
· 量表替代不了体格检查和影像

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#评分量表 #髋关节 #踝关节 #Harris髋评分 #HOOS #AOFAS #足踝 #运动医学 #体格检查 #肌骨 #读书笔记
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
