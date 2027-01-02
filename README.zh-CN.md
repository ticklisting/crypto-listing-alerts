[English](README.md) · [Русский](README.ru.md) · 简体中文 · [Español](README.es.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [한국어](README.ko.md)

# Upbit、Binance 和 Bithumb 上币免费提醒

**检测到的每条上币公告都会发送到你的 Telegram、Discord 或 Slack，免费，无需绑卡。最简单的方式是使用机器人 [@ticklisting_bot](https://t.me/ticklisting_bot)：打开并点击 Start。如果你想用自己的频道或自己的规则，这里有一个 Python 程序，只有一个文件。**

机器人也可以加入你的群组或频道。在你于 /settings 中选择其他语言之前，它使用英语。[提醒如何运作](https://ticklisting.com/zh/alerts/) · [常见问题](https://ticklisting.com/zh/answers/listing-alerts-telegram/)

| 交易所 | 上币 | 下架 |
|---|---|---|
| Upbit | 有 | 有 |
| Bithumb | 有 | 有 |
| Binance | 有 | 有 |
| Robinhood | 有 | 无 |
| Coinbase | 有 | 无 |
| Hyperliquid | 有 | 无 |

表中是机器人发送的内容。Python 程序接收我们的 WebSocket，目前提供 Upbit 的消息，其他交易所会陆续加入。

在 Upbit 上，我们的检测器通常在币价首次跳涨前 13 毫秒看到上币公告（2026 年 46 个币）。免费提醒比 Pro 套餐晚 3 秒发出；Telegram、Discord 或 Slack 自身还需要一点时间。

## 自己的程序：五个步骤

1. 下载本仓库，先看三个示例。这一步不需要密钥，也不会发送任何内容：

   ```sh
   git clone https://github.com/ticklisting/crypto-listing-alerts && cd crypto-listing-alerts
   python listing_alerts.py --dry
   ```

2. 安装它使用的唯一一个库（Python 3.10 或更高版本）：

   ```sh
   python -m pip install -r requirements.txt
   ```

3. 获取免费密钥：[创建账户](https://ticklisting.com/zh/signup/?plan=free&src=alerts-repo)，然后打开“API 密钥”。页面会询问你的电脑在互联网上的 IP 地址，密钥只能从这个地址使用。请填写带点的地址（IPv4），可用 `curl -4 https://ticklisting.com/cdn-cgi/trace` 查看，在 `ip=` 一行。

4. 在程序旁边创建名为 `.env` 的文件。填写你需要的聊天，可以填多个：

   ```
   TICKLISTING_KEY=你的免费密钥

   TELEGRAM_TOKEN=@BotFather 给你的机器人的 token
   TELEGRAM_CHAT=你的聊天编号

   DISCORD_WEBHOOK=https://discord.com/api/webhooks/…
   SLACK_WEBHOOK=https://hooks.slack.com/services/…
   ```

   Telegram 聊天编号：先给你的机器人发一条消息，打开 `https://api.telegram.org/bot<token>/getUpdates`，取 `chat` → `id`。

5. 启动程序并让它一直运行，电脑需要保持开机：

   ```sh
   python listing_alerts.py
   ```

## `.env` 中的设置

- `KINDS=listing,delisting,caution`：同时接收下架和 Upbit 的警示公告；不写则只接收新上币
- `TESTS=1`：同时接收服务的测试信号，标有 “TEST, not real”

## 需要知道的事

- 免费密钥只有一个连接，只能从一个 IP 地址使用。地址变了，请在账户中修改。
- `IP_NOT_ALLOWED`：密钥属于另一个地址，或者开着 VPN。`REPLACED`：程序又启动了一次，由较新的那个继续运行。`AUTH_FAILED`：密钥是在 2027 年 1 月 2 日之前创建的，或已被撤销，请创建新密钥。
- 连接断开后会自动重连，并补发最近 15 分钟内的消息。
- 可能会漏掉某次上币，或者消息里没有币名。以交易所自己的公告为准。
- 对手动买入来说，这类提醒都已经晚了，其他任何提醒也一样：Upbit 上币十秒后，大部分典型涨幅已经走完。[现在买是不是太晚？](https://ticklisting.com/zh/answers/is-it-too-late-to-buy-after-a-listing/)
- 程序只发送提醒，不会下单，也不会索要交易所密钥。密钥请保存在 `.env` 中，切勿上传该文件。

信号是信息，不是建议。代码和文字借助 AI 编写，并经过测试。有问题请提交 issue 或写信至 support@ticklisting.com。许可证：MIT。
