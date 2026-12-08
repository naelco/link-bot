# 링크모음 미니앱 - 최소 예제 (방식 ②)

채널 게시물 버튼 → 미니앱이 열리는 흐름만 확인하는 예제입니다.

```
webapp/index.html     미니앱 화면 (정적 HTML 한 장)
post_to_channel.py    채널에 버튼 달린 게시물 올리기
```

## 실행 순서

1. **봇 만들기**: @BotFather → `/newbot` → 토큰 받기
2. **미니앱 페이지 올리기** (HTTPS 주소 필요). 둘 중 하나:
   - GitHub Pages: 이 저장소를 GitHub에 올리고 Settings → Pages 켜기
     → `https://<아이디>.github.io/<저장소>/webapp/`
   - 내 PC에서 임시로: `python3 -m http.server 8000` 실행 후
     `cloudflared tunnel --url http://localhost:8000` → 나온 주소 + `/webapp/`
3. **미니앱 등록**: @BotFather → `/newapp` → 봇 선택 → 2번 주소 입력
   → short name에 `app` 입력 → 링크 `https://t.me/<봇아이디>/app` 생성
4. **채널 준비**: 채널 만들기 → 관리자에 봇 추가 (메시지 게시 권한)
5. **게시물 올리기**:
   ```bash
   export BOT_TOKEN=123456:ABC...
   export CHANNEL=@내채널아이디
   export APP_LINK=https://t.me/<봇아이디>/app
   python3 post_to_channel.py
   ```
6. 텔레그램 앱에서 채널 게시물의 **[전체 링크 보기]** 버튼 누르기
   → 미니앱이 열리고 내 이름과 `startapp 값: channel`이 보이면 성공
