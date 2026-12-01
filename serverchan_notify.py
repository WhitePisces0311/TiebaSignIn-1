import os
import urllib.parse
import urllib.request


def send_markdown(content: str, title: str = "贴吧签到结果", sendkey: str | None = None) -> bool:
    key = (sendkey or os.getenv("SERVERCHAN_SENDKEY") or "").strip()
    if not key:
        return False

    url = f"https://sctapi.ftqq.com/{key}.send"
    data = urllib.parse.urlencode({
        "title": title[:32],
        "desp": content[:30000],
    }).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return 200 <= resp.status < 300
    except Exception as exc:
        print(f"Server酱推送失败: {exc}")
        return False
