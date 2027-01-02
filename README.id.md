[English](README.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Türkçe](README.tr.md) · Bahasa Indonesia · [Tiếng Việt](README.vi.md) · [한국어](README.ko.md)

# Notifikasi gratis listing baru di Upbit, Binance, dan Bithumb

**Setiap listing baru yang kami deteksi dikirim ke Telegram, Discord, atau Slack Anda, gratis dan tanpa kartu. Cara termudah adalah lewat bot [@ticklisting_bot](https://t.me/ticklisting_bot): buka lalu tekan Start. Kalau Anda ingin memakai channel atau aturan sendiri, di sini ada program Python yang hanya satu file.**

Bot ini juga bisa ditambahkan ke grup atau channel Anda. Bot menulis dalam bahasa Inggris sampai Anda memilih bahasa lain di /settings. [Cara kerja notifikasi](https://ticklisting.com/id/alerts/) · [Tanya jawab](https://ticklisting.com/id/answers/listing-alerts-telegram/)

| Exchange | Listing | Delisting |
|---|---|---|
| Upbit | ya | ya |
| Bithumb | ya | ya |
| Binance | ya | ya |
| Robinhood | ya | tidak |
| Coinbase | ya | tidak |
| Hyperliquid | ya | tidak |

Tabel ini menunjukkan apa yang dikirim bot. Program Python terhubung ke WebSocket kami, yang sekarang mengirim data Upbit; exchange lain menyusul.

Di Upbit, detektor kami biasanya melihat listing 13 ms sebelum harga koin melonjak pertama kali (46 koin pada 2026). Notifikasi gratis dikirim 3 detik setelah paket Pro; Telegram, Discord, atau Slack masih butuh waktunya sendiri.

## Program Anda sendiri: lima langkah

1. Unduh repositori ini dan lihat tiga contoh. Tidak perlu key, dan tidak ada yang dikirim:

   ```sh
   git clone https://github.com/ticklisting/crypto-listing-alerts && cd crypto-listing-alerts
   python listing_alerts.py --dry
   ```

2. Pasang satu-satunya pustaka yang dipakainya (Python 3.10 atau lebih baru):

   ```sh
   python -m pip install -r requirements.txt
   ```

3. Ambil key gratis: [buat akun](https://ticklisting.com/id/signup/?plan=free&src=alerts-repo), lalu buka bagian API key. Anda akan diminta alamat IP komputer Anda di internet; key hanya berfungsi dari alamat itu. Pakai yang bertitik (IPv4): perintah `curl -4 https://ticklisting.com/cdn-cgi/trace` menampilkannya di baris `ip=`.

4. Buat file bernama `.env` di folder yang sama dengan program. Tulis chat yang Anda inginkan; boleh lebih dari satu:

   ```
   TICKLISTING_KEY=key gratis Anda

   TELEGRAM_TOKEN=token yang diberikan @BotFather untuk bot Anda
   TELEGRAM_CHAT=nomor chat Anda

   DISCORD_WEBHOOK=https://discord.com/api/webhooks/…
   SLACK_WEBHOOK=https://hooks.slack.com/services/…
   ```

   Nomor chat Telegram: kirim pesan ke bot Anda, buka `https://api.telegram.org/bot<token>/getUpdates`, lalu ambil `chat` → `id`.

5. Jalankan dan biarkan tetap berjalan. Komputer harus tetap menyala:

   ```sh
   python listing_alerts.py
   ```

## Pengaturan di `.env`

- `KINDS=listing,delisting,caution`: delisting dan peringatan Upbit juga; tanpa baris ini, hanya listing baru
- `TESTS=1`: sinyal uji dari layanan juga, bertanda “TEST, not real”

## Yang perlu diketahui

- Key gratis punya satu koneksi dan berfungsi dari satu alamat IP. Kalau alamat Anda berubah, ganti di akun Anda.
- `IP_NOT_ALLOWED`: key itu untuk alamat lain, atau VPN sedang aktif. `REPLACED`: program dijalankan sekali lagi, dan yang lebih baru yang terus berjalan. `AUTH_FAILED`: key dibuat sebelum 2 Januari 2027 atau sudah dicabut; buat key baru.
- Koneksi yang terputus tersambung lagi sendiri; yang masuk dalam 15 menit terakhir dikirim menyusul.
- Sebuah listing bisa terlewat atau datang tanpa nama koin. Yang menentukan adalah pengumuman exchange itu sendiri.
- Untuk membeli secara manual, notifikasi ini terlambat, begitu juga yang lain: sepuluh detik setelah listing di Upbit, sebagian besar kenaikan tipikal sudah lewat. [Apakah sudah terlambat untuk membeli?](https://ticklisting.com/id/answers/is-it-too-late-to-buy-after-a-listing/)
- Program ini hanya mengirim notifikasi. Ia tidak memasang order dan tidak pernah meminta key exchange. Key Anda tetap di `.env`; jangan pernah mengunggah file itu.

Sinyal adalah informasi, bukan saran. Kode dan teks ditulis dengan AI dan diuji. Pertanyaan: buka issue atau tulis ke support@ticklisting.com. Lisensi: MIT.
