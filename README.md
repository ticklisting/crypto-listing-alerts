English · [Русский](README.ru.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [한국어](README.ko.md)

# Free alert when a new coin is listed on Upbit, Binance or Bithumb

**You get a message for every new listing we detect, in Telegram, Discord or Slack, free and without a card. The simplest way is the bot [@ticklisting_bot](https://t.me/ticklisting_bot): open it and press Start. For a channel or rules of your own there is one Python file here;
a computer that stays on is enough.**

The table is what the bot sends. The Python file listens to our WebSocket, which carries Upbit now; the other exchanges follow.

| Exchange | New listing | Delisting | How soon after the exchange's post | Price |
|---|---|---|---|---|
| Upbit | yes | yes | seconds | $0 |
| Bithumb | yes | yes | seconds | $0 |
| Binance | yes | yes | seconds | $0 |
| Robinhood | yes | no | seconds | $0 |
| Coinbase | yes | no | seconds | $0 |
| Hyperliquid | yes | no | seconds | $0 |

Measured in milliseconds, against the market: on Upbit our detector typically sees a listing 13 ms before the coin's price first jumps (46 coins in 2026; for 10 of them the price had already moved). On
Binance it sees the post within 5 ms of the first move for 44 of 48 coins. [How we measure it](https://ticklisting.com/speed-and-accuracy/). The way to you comes on top: a free key gets each alert 3 seconds
after the paid Pro plan, and Telegram, Discord or Slack need their own second or two.

An alert of the program looks like this:

```
New listing on Upbit: XMPL (KRW, USDT)
Market Support for Example (XMPL)
Posted 08:15:31 UTC
```

## Five steps

1. Download this repository, or only [`listing_alerts.py`](listing_alerts.py), and look at three examples. This needs no key and sends nothing:

   ```sh
   python listing_alerts.py --dry
   ```

2. Install the one library it uses (Python 3.10 or newer):

   ```sh
   python -m pip install -r requirements.txt
   ```

3. Get the free key: [open an account](https://ticklisting.com/signup/?plan=free&src=alerts-repo), then API keys. It asks for the IP address your computer has on the internet; the key works from
   that one address only. Take the one with dots (IPv4), for example from `curl -4 https://ticklisting.com/cdn-cgi/trace`, line `ip=`. The program always uses that one.

4. Write a file called `.env` beside the program. Name the chat you want; you can name several:

   ```
   TICKLISTING_KEY=your free key

   TELEGRAM_TOKEN=the token @BotFather gave your bot
   TELEGRAM_CHAT=the number of your chat

   DISCORD_WEBHOOK=https://discord.com/api/webhooks/…
   SLACK_WEBHOOK=https://hooks.slack.com/services/…
   ```

   The number of a Telegram chat: write something to your bot, open `https://api.telegram.org/bot<token>/getUpdates` and take `chat` → `id`.

5. Start it and leave it running:

   ```sh
   python listing_alerts.py
   ```

## Settings

| Line in `.env` | What it does |
|---|---|
| `KINDS=listing,delisting,caution` | also delistings and Upbit's warnings; without the line new listings only |
| `TESTS=1` | also the service's test signals, marked "TEST, not real" |

## Good to know

- **A lost connection** is opened again by itself. What came in the last 15 minutes meanwhile is sent afterwards, with "(4 min ago)" behind it.
- **A chat that does not answer** gets four tries. If it refuses, the program says so in its own window, without printing your token.
- **A headline can't call @everyone**: it comes from outside, so mentions are switched off.
- **Your keys stay in `.env`.** It is in `.gitignore`; never upload it.

## Limits

- The free key is 3 seconds behind Pro, has one connection and works from one IP address. If your address changes, change it in your account.
- `IP_NOT_ALLOWED` in the window: the key belongs to another address, or a VPN is on. `REPLACED`: the program was started a second time, and the newer one goes on. `AUTH_FAILED`: the key was made before 2 January 2027 or has been revoked; make a new one.
- For trading by hand these alerts are late, and so are all others: ten seconds after an Upbit listing most of the typical gain is gone. Measured on 149 coins:
  [is it too late to buy?](https://ticklisting.com/answers/is-it-too-late-to-buy-after-a-listing/) and, coin by coin,
  [what coins do after an Upbit listing](https://ticklisting.com/how-much-do-coins-move-after-upbit-listing/).
- No exchange announces everything the same way, so a listing can be missed or come without the coin's name. The exchange's own post decides.
- It sends alerts and nothing else. It places no orders and never asks for an exchange key.

You don't want to run anything? The same free alerts come [in Telegram and on the website](https://ticklisting.com/alerts/).

Signals are information, not advice.

Code and text were written with AI and tested. A fault or a question: open an issue, or write to support@ticklisting.com.

MIT
