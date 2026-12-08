"""채널에 '미니앱 열기' 버튼이 달린 게시물을 올리는 스크립트 (표준 라이브러리만 사용).

필요한 환경변수:
  BOT_TOKEN  BotFather에서 받은 봇 토큰
  CHANNEL    채널 아이디 (예: @my_link_channel)  ※ 봇이 채널 관리자여야 함
  APP_LINK   미니앱 링크 (예: https://t.me/내봇아이디/app)

사용법:
  python3 post_to_channel.py            # 실제 전송
  python3 post_to_channel.py --dry-run  # 보낼 내용만 출력
"""
import json
import os
import sys
import urllib.request


def build_payload(channel: str, app_link: str) -> dict:
    return {
        "chat_id": channel,
        "text": "오늘의 추천 사이트\n\n• Squoosh - 이미지 용량 줄이기\n• remove.bg - 사진 배경 지우기\n\n전체 목록은 아래 버튼에서!",
        # 채널 게시물에는 web_app 버튼을 못 달기 때문에 미니앱 링크를 일반 url 버튼으로 넣음
        "reply_markup": {
            "inline_keyboard": [[{"text": "전체 링크 보기", "url": f"{app_link}?startapp=channel"}]]
        },
    }


def main() -> None:
    channel = os.environ.get("CHANNEL", "@your_channel")
    app_link = os.environ.get("APP_LINK", "https://t.me/your_bot/app")
    payload = build_payload(channel, app_link)

    if "--dry-run" in sys.argv:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    token = os.environ["BOT_TOKEN"]
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as res:
        print("전송 완료" if json.loads(res.read())["ok"] else "전송 실패")


if __name__ == "__main__":
    main()
