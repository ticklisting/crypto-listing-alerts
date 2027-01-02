[English](README.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · Tiếng Việt · [한국어](README.ko.md)

# Thông báo miễn phí khi Upbit, Binance và Bithumb niêm yết coin mới

**Mỗi tin niêm yết mới mà chúng tôi phát hiện được gửi đến Telegram, Discord hoặc Slack của bạn, miễn phí và không cần thẻ. Cách đơn giản nhất là dùng bot [@ticklisting_bot](https://t.me/ticklisting_bot): mở bot và bấm Start. Nếu bạn muốn dùng kênh riêng hoặc quy tắc riêng, ở đây có một chương trình Python chỉ gồm một tệp.**

Bạn cũng có thể thêm bot vào nhóm hoặc kênh của mình. Bot viết bằng tiếng Anh cho đến khi bạn chọn ngôn ngữ khác trong /settings. [Thông báo hoạt động thế nào](https://ticklisting.com/vi/alerts/) · [Hỏi và đáp](https://ticklisting.com/vi/answers/listing-alerts-telegram/)

| Sàn | Niêm yết | Hủy niêm yết |
|---|---|---|
| Upbit | có | có |
| Bithumb | có | có |
| Binance | có | có |
| Robinhood | có | không |
| Coinbase | có | không |
| Hyperliquid | có | không |

Bảng này cho biết bot gửi những gì. Chương trình Python nhận dữ liệu từ WebSocket của chúng tôi, hiện có Upbit; các sàn khác sẽ được thêm sau.

Trên Upbit, bộ phát hiện của chúng tôi thường thấy tin niêm yết 13 ms trước cú nhảy giá đầu tiên (46 coin trong năm 2026). Thông báo miễn phí được gửi sau gói Pro 3 giây; Telegram, Discord hoặc Slack cần thêm thời gian của riêng chúng.

## Chương trình của riêng bạn: năm bước

1. Tải kho mã này về và xem ba ví dụ. Bước này không cần key và không gửi gì đi:

   ```sh
   git clone https://github.com/ticklisting/crypto-listing-alerts && cd crypto-listing-alerts
   python listing_alerts.py --dry
   ```

2. Cài thư viện duy nhất mà chương trình dùng (Python 3.10 trở lên):

   ```sh
   python -m pip install -r requirements.txt
   ```

3. Lấy key miễn phí: [tạo tài khoản](https://ticklisting.com/vi/signup/?plan=free&src=alerts-repo), rồi mở mục API key. Trang sẽ hỏi địa chỉ IP của máy bạn trên internet; key chỉ hoạt động từ địa chỉ đó. Hãy dùng địa chỉ có dấu chấm (IPv4): lệnh `curl -4 https://ticklisting.com/cdn-cgi/trace` hiển thị nó ở dòng `ip=`.

4. Tạo tệp tên `.env` cạnh chương trình. Ghi cuộc trò chuyện bạn muốn nhận thông báo; có thể ghi nhiều:

   ```
   TICKLISTING_KEY=key miễn phí của bạn

   TELEGRAM_TOKEN=token mà @BotFather cấp cho bot của bạn
   TELEGRAM_CHAT=mã số cuộc trò chuyện của bạn

   DISCORD_WEBHOOK=https://discord.com/api/webhooks/…
   SLACK_WEBHOOK=https://hooks.slack.com/services/…
   ```

   Mã số cuộc trò chuyện Telegram: nhắn gì đó cho bot của bạn, mở `https://api.telegram.org/bot<token>/getUpdates` và lấy `chat` → `id`.

5. Khởi động và để chương trình chạy. Máy tính phải luôn bật:

   ```sh
   python listing_alerts.py
   ```

## Cài đặt trong `.env`

- `KINDS=listing,delisting,caution`: cả tin hủy niêm yết và cảnh báo của Upbit; không có dòng này thì chỉ nhận niêm yết mới
- `TESTS=1`: cả tín hiệu thử của dịch vụ, có ghi “TEST, not real”

## Những điều nên biết

- Key miễn phí có một kết nối và hoạt động từ một địa chỉ IP. Nếu địa chỉ của bạn thay đổi, hãy đổi trong tài khoản.
- `IP_NOT_ALLOWED`: key thuộc địa chỉ khác, hoặc đang bật VPN. `REPLACED`: chương trình được khởi động thêm lần nữa, bản mới hơn tiếp tục chạy. `AUTH_FAILED`: key được tạo trước ngày 2 tháng 1 năm 2027 hoặc đã bị thu hồi; hãy tạo key mới.
- Kết nối bị ngắt sẽ tự nối lại; tin đến trong 15 phút gần nhất được gửi bù.
- Một tin niêm yết có thể bị bỏ sót hoặc đến mà không có tên coin. Bài đăng của chính sàn mới là căn cứ.
- Với việc mua thủ công, các thông báo này đến muộn, và mọi thông báo khác cũng vậy: mười giây sau khi Upbit niêm yết, phần lớn mức tăng điển hình đã qua. [Mua lúc này có quá muộn không?](https://ticklisting.com/vi/answers/is-it-too-late-to-buy-after-a-listing/)
- Chương trình chỉ gửi thông báo. Nó không đặt lệnh và không bao giờ yêu cầu key của sàn. Key của bạn nằm trong `.env`; đừng bao giờ tải tệp đó lên mạng.

Tín hiệu là thông tin, không phải lời khuyên. Mã và nội dung được viết với sự hỗ trợ của AI và đã được thử nghiệm. Câu hỏi: mở issue hoặc viết cho support@ticklisting.com. Giấy phép: MIT.
