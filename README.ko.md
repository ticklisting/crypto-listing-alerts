[English](README.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · 한국어

# 업비트·빗썸·바이낸스 신규 상장 무료 알림

**감지한 모든 신규 상장 소식을 텔레그램, 디스코드, 슬랙으로 무료로 보내 드립니다. 카드 등록은 필요 없습니다. 가장 쉬운 방법은 [@ticklisting_bot](https://t.me/ticklisting_bot) 봇입니다. 봇을 열고 시작을 누르세요. 직접 만든 채널이나 원하는 조건으로 받고 싶다면 여기에 있는 파일 하나짜리 파이썬 프로그램을 쓰면 됩니다.**

운영하시는 그룹이나 채널에도 봇을 추가할 수 있습니다. /settings에서 다른 언어를 고르기 전까지 봇은 영어로 씁니다. [상장 알림 안내](https://ticklisting.com/ko/alerts/) · [자주 묻는 질문](https://ticklisting.com/ko/answers/listing-alerts-telegram/)

| 거래소 | 신규 상장 | 상장폐지 |
|---|---|---|
| 업비트(Upbit) | 예 | 예 |
| 빗썸(Bithumb) | 예 | 예 |
| 바이낸스(Binance) | 예 | 예 |
| 로빈후드(Robinhood) | 예 | 아니요 |
| 코인베이스(Coinbase) | 예 | 아니요 |
| 하이퍼리퀴드(Hyperliquid) | 예 | 아니요 |

위 표는 봇이 보내는 알림입니다. 파이썬 프로그램은 저희 WebSocket을 수신하며, 지금은 업비트 공지를 전달하고 다른 거래소는 차례로 추가됩니다.

업비트에서 저희 감지기는 보통 가격이 처음 급등하기 13ms 전에 상장 공지를 포착합니다(2026년 코인 46개). 무료 알림은 Pro보다 3초 뒤에 나가며, 텔레그램·디스코드·슬랙에서 전달되는 시간이 여기에 더해집니다.

## 직접 실행하는 프로그램: 다섯 단계

1. 저장소를 내려받아 예시 세 개를 확인하세요. 키가 필요 없고 아무것도 전송하지 않습니다:

   ```sh
   git clone https://github.com/ticklisting/crypto-listing-alerts && cd crypto-listing-alerts
   python listing_alerts.py --dry
   ```

2. 프로그램이 쓰는 라이브러리 하나를 설치하세요(Python 3.10 이상):

   ```sh
   python -m pip install -r requirements.txt
   ```

3. 무료 키를 받으세요. [계정을 만든 뒤](https://ticklisting.com/ko/signup/?plan=free&src=alerts-repo) API 키 메뉴로 이동하세요. 인터넷에서 보이는 컴퓨터의 IP 주소를 입력하며, 키는 그 주소에서만 작동합니다. 점이 들어간 주소(IPv4)를 쓰세요. `curl -4 https://ticklisting.com/cdn-cgi/trace` 명령의 `ip=` 줄에 표시됩니다.

4. 프로그램과 같은 폴더에 `.env` 파일을 만드세요. 원하는 채팅을 적으세요. 여러 개도 됩니다:

   ```
   TICKLISTING_KEY=무료 키

   TELEGRAM_TOKEN=@BotFather가 봇에 발급한 토큰
   TELEGRAM_CHAT=채팅 번호

   DISCORD_WEBHOOK=https://discord.com/api/webhooks/…
   SLACK_WEBHOOK=https://hooks.slack.com/services/…
   ```

   텔레그램 채팅 번호: 봇에게 아무 메시지나 보낸 뒤 `https://api.telegram.org/bot<token>/getUpdates`를 열어 `chat` → `id` 값을 확인하세요.

5. 프로그램을 시작하고 그대로 두세요. 컴퓨터가 켜져 있어야 합니다:

   ```sh
   python listing_alerts.py
   ```

## `.env` 설정

- `KINDS=listing,delisting,caution`: 상장폐지와 업비트의 유의 종목 공지도 받습니다. 이 줄이 없으면 신규 상장만 받습니다
- `TESTS=1`: 서비스의 테스트 신호도 받습니다. “TEST, not real”로 표시됩니다

## 알아 두실 점

- 무료 키는 연결을 하나만 쓸 수 있고, IP 주소 한 곳에서만 작동합니다. 주소가 바뀌면 계정에서 변경하세요.
- `IP_NOT_ALLOWED`: 키가 다른 주소로 등록되어 있거나 VPN이 켜져 있습니다. `REPLACED`: 프로그램이 한 번 더 실행되어 나중에 켠 쪽이 계속 작동합니다. `AUTH_FAILED`: 2027년 1월 2일 이전에 만든 키이거나 폐기된 키입니다. 새 키를 만드세요.
- 연결이 끊기면 자동으로 다시 연결하고, 최근 15분 동안 들어온 소식을 이어서 보냅니다.
- 상장을 놓치거나 코인 이름 없이 알림이 올 수 있습니다. 거래소의 공식 공지가 기준입니다.
- 이 프로그램은 알림만 보냅니다. 거래소 키를 요구하지 않습니다. 키는 `.env`에만 두고 이 파일을 절대 업로드하지 마세요.

신호는 정보이며 조언이 아닙니다. 코드와 글은 AI로 작성했고 시험했습니다. 문의: 이슈를 열거나 support@ticklisting.com으로 보내 주세요. 라이선스: MIT.
