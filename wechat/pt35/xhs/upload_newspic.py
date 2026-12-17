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

TITLE = "肌骨查体⑦｜网球肘、间室综合征与儿童肘"

CONTENT = """门诊里常听人说：拧毛巾、提水壶时肘外侧一阵疼；打完球前臂胀得发硬，歇一会儿又好了；孩子摔了一跤手撑地，肘肿了不肯动。这几种情况，分别要往肌腱病、筋膜间室和儿童肘的骨化中心上去想。

一、肘部肌腱病分外侧、内侧、前方、后方四类，先用五个问题问清楚
二、网球肘：压痛在外上髁稍前、稍远，配合 Cozen、Maudsley、Mill 试验
三、高尔夫球肘：反向 Mill、抗阻屈腕、抗阻旋前，还要查尺神经
四、急性间室综合征早期看三点：被动牵拉痛、痛与查体不相称、张力逐渐升高
五、慢性劳力性间室综合征门诊查体可能正常，要在活动前后测压
六、儿童肘骨化中心按 CRITOE 顺序出现，X 线要拍健侧对照
七、肱骨前线、桡骨—小头线、脂肪垫，是看儿童肘片的三个重点

几个容易被忽略的细节：
· 外上髁痛出现在 25 岁以下或 65 岁以上，要先想别的问题
· 抗阻旋前比抗阻屈腕更痛，提示旋前圆肌受累更多
· 无脉通常是间室综合征的晚期表现，疼痛减轻也不一定是好转
· 孩子说不清疼，镇痛药需求增加、焦虑、哭闹也是信号
· 投掷少年的内上髁撕脱骨块可能卡进关节，要查尺神经

内容偏专业，建议收藏备查。具体检查请在专业人员指导下进行。

#网球肘 #高尔夫球肘 #肘痛 #肘关节 #间室综合征 #儿童骨折 #运动损伤 #羽毛球 #网球 #体格检查 #肌骨"""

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
