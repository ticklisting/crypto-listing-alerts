[English](README.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · Türkçe · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [한국어](README.ko.md)

# Upbit, Binance ve Bithumb listelemeleri için ücretsiz bildirim

**Tespit ettiğimiz her yeni listeleme Telegram, Discord veya Slack’e mesaj olarak gelir; ücretsizdir, kart istenmez. En kolayı [@ticklisting_bot](https://t.me/ticklisting_bot) botudur: açın ve Başlat’a basın. Kendi kanalınızı veya kendi kurallarınızı istiyorsanız burada tek dosyalık bir Python programı var.**

Botu grubunuza veya kanalınıza da ekleyebilirsiniz. Bot, /settings içinde başka bir dil seçene kadar İngilizce yazar. [Bildirimler nasıl çalışır](https://ticklisting.com/tr/alerts/) · [Sorular ve yanıtlar](https://ticklisting.com/tr/answers/listing-alerts-telegram/)

| Borsa | Listeleme | Delist |
|---|---|---|
| Upbit | var | var |
| Bithumb | var | var |
| Binance | var | var |
| Robinhood | var | yok |
| Coinbase | var | yok |
| Hyperliquid | var | yok |

Tablo, botun gönderdiklerini gösterir. Python programı WebSocket’imizi dinler; WebSocket şu anda Upbit duyurularını iletiyor, diğer borsalar sonra eklenecek.

Upbit’te dedektörümüz bir listelemeyi genellikle fiyatın ilk sıçramasından 13 ms önce görür (2026’da 46 coin). Ücretsiz bildirim, Pro planınkinden 3 saniye sonra çıkar; Telegram, Discord veya Slack’in kendi süresi buna eklenir.

## Kendi programınız: beş adım

1. Bu depoyu indirin ve üç örneğe bakın. Bunun için anahtar gerekmez ve hiçbir şey gönderilmez:

   ```sh
   git clone https://github.com/ticklisting/crypto-listing-alerts && cd crypto-listing-alerts
   python listing_alerts.py --dry
   ```

2. Kullandığı tek kütüphaneyi kurun (Python 3.10 veya üzeri):

   ```sh
   python -m pip install -r requirements.txt
   ```

3. Ücretsiz anahtarı alın: [hesap açın](https://ticklisting.com/tr/signup/?plan=free&src=alerts-repo), ardından API anahtarları bölümüne gidin. Bilgisayarınızın internetteki IP adresi sorulur; anahtar yalnızca o adresten çalışır. Noktalı olanı (IPv4) yazın: `curl -4 https://ticklisting.com/cdn-cgi/trace` komutunun çıktısındaki `ip=` satırında görünür.

4. Programın yanına `.env` adlı bir dosya oluşturun. İstediğiniz sohbeti yazın; birden fazla olabilir:

   ```
   TICKLISTING_KEY=ücretsiz anahtarınız

   TELEGRAM_TOKEN=@BotFather’ın botunuza verdiği token
   TELEGRAM_CHAT=sohbetinizin numarası

   DISCORD_WEBHOOK=https://discord.com/api/webhooks/…
   SLACK_WEBHOOK=https://hooks.slack.com/services/…
   ```

   Telegram sohbetinin numarası: botunuza bir şey yazın, `https://api.telegram.org/bot<token>/getUpdates` adresini açın ve `chat` → `id` değerini alın.

5. Başlatın ve açık bırakın. Bilgisayarın açık kalması gerekir:

   ```sh
   python listing_alerts.py
   ```

## `.env` ayarları

- `KINDS=listing,delisting,caution`: delist duyuruları ve Upbit’in uyarıları da; satır yoksa yalnızca yeni listelemeler
- `TESTS=1`: hizmetin test sinyalleri de, “TEST, not real” işaretiyle

## Bilmeniz gerekenler

- Ücretsiz anahtarın tek bağlantısı vardır ve tek bir IP adresinden çalışır. Adresiniz değişirse hesabınızda değiştirin.
- `IP_NOT_ALLOWED`: anahtar başka bir adrese ait veya VPN açık. `REPLACED`: program ikinci kez başlatıldı, yeni olan çalışmaya devam eder. `AUTH_FAILED`: anahtar 2 Ocak 2027’den önce oluşturulmuş veya iptal edilmiştir; yenisini oluşturun.
- Kopan bağlantı kendiliğinden yeniden kurulur; son 15 dakikada gelenler sonradan gönderilir.
- Bir listeleme kaçırılabilir veya coin adı olmadan gelebilir. Belirleyici olan borsanın kendi duyurusudur.
- Elle alım için bu bildirimler geçtir, diğerleri de öyle: Upbit listelemesinden on saniye sonra tipik yükselişin büyük kısmı geride kalmıştır. [Almak için çok mu geç?](https://ticklisting.com/tr/answers/is-it-too-late-to-buy-after-a-listing/)
- Program yalnızca bildirim gönderir. Emir vermez ve borsa anahtarı istemez. Anahtarlarınız `.env` içinde kalır; bu dosyayı asla hiçbir yere yüklemeyin.

Sinyaller bilgidir, tavsiye değildir. Kod ve metin yapay zekâ ile yazıldı ve denendi. Sorular için issue açın veya support@ticklisting.com adresine yazın. Lisans: MIT.
