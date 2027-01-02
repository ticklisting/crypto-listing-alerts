"""An alert in Telegram, Discord or Slack when Upbit lists a new coin.

    python listing_alerts.py --dry      shows three alerts as they would look; no key, no network
    python listing_alerts.py            listens and sends; without a chat it prints here

Put your settings into a file called .env beside this one, a line each:
    TICKLISTING_KEY=...                 the free key from ticklisting.com, your account, API keys
    TELEGRAM_TOKEN=... and TELEGRAM_CHAT=...    your own bot from @BotFather, and the chat's number
    DISCORD_WEBHOOK=https://...         Discord: channel, Integrations, Webhooks
    SLACK_WEBHOOK=https://...           Slack: an app with "Incoming Webhooks"
    KINDS=listing,delisting,caution     leave it out for new listings only
Python 3.10 or newer; python -m pip install "websockets>=15"
"""

import asyncio
import json
import os
import socket
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ENV = Path(__file__).resolve().parent / ".env"
if ENV.exists():
    for line in ENV.read_text(encoding="utf-8").splitlines():
        name, is_setting, value = line.partition("=")
        if is_setting and not line.lstrip().startswith("#"):
            os.environ.setdefault(name.strip(), value.strip().strip("\"'"))


def words(name, default=""):
    return {w.strip().lower() for w in os.environ.get(name, default).split(",") if w.strip()}


URL = os.environ.get("TICKLISTING_URL", "wss://ws.ticklisting.com/v1/stream")
KEY = os.environ.get("TICKLISTING_KEY", "")
FINAL = {"AUTH_FAILED", "AUTH_REQUIRED", "REVOKED", "TOKEN_EXPIRED", "IP_NOT_ALLOWED"}
FINAL |= {"CONN_LIMIT", "REPLACED", "BAD_FRAME"}  # after these, do not connect again
KINDS = words("KINDS", "listing")
HEAD = {"listing": "New listing", "delisting": "Delisting", "caution": "Warning", "other": "Notice"}
TRIES = 4


def say(*what):
    print(datetime.now(timezone.utc).strftime("%H:%M:%S"), *what, flush=True)


def wanted(signal):
    if signal["test"] and os.environ.get("TESTS") != "1":
        return False
    return signal["event"]["kind"] in KINDS


def alert(signal):
    """The message: what, where, which coins with their markets, the exchange's own headline."""
    event = signal["event"]
    coins = []
    for a in event["assets"]:  # ABC (KRW, USDT); no markets: the notice did not say
        coins.append(a["symbol"] + (f" ({', '.join(a['markets'])})" if a["markets"] else ""))
    head = HEAD.get(event["kind"], event["kind"].capitalize())
    head += f" on {event['source'].title()}" + (f": {', '.join(coins)}" if coins else "")
    if event["update"] or event["edited"]:
        head = f"Changed notice. {head}"
    if signal["test"]:
        head = f"TEST, not real. {head}"
    if signal["replay"]:  # it came while the connection was gone
        minutes = round((time.time() * 1000 - signal["timing"]["published_ms"]) / 60_000)
        head += f" ({minutes} min ago)"
    posted = datetime.fromtimestamp(signal["timing"]["published_ms"] / 1000, timezone.utc)
    return "\n".join([head, event["title"], f"Posted {posted:%H:%M:%S} UTC"])


def requests(text):
    """(chat, address, what to send) for every chat in the settings."""
    get = os.environ.get
    if get("TELEGRAM_TOKEN") and get("TELEGRAM_CHAT"):
        yield "Telegram", f"https://api.telegram.org/bot{get('TELEGRAM_TOKEN')}/sendMessage", {
            "chat_id": get("TELEGRAM_CHAT"), "text": text[:4000],
            "link_preview_options": {"is_disabled": True},
        }
    if get("DISCORD_WEBHOOK"):
        # a headline comes from outside: it must not be able to call @everyone
        yield "Discord", get("DISCORD_WEBHOOK"), {
            "content": text[:1900], "allowed_mentions": {"parse": []},
        }
    if get("SLACK_WEBHOOK"):
        safe = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        yield "Slack", get("SLACK_WEBHOOK"), {"text": safe[:3500]}


def post(address, body):
    """None when it was taken, else (why not, seconds to wait or None for "never")."""
    try:
        data = json.dumps(body).encode()
        head = {"content-type": "application/json", "user-agent": "listing-alerts/1.0"}
        with urllib.request.urlopen(urllib.request.Request(address, data, head), timeout=10):
            return None
    except urllib.error.HTTPError as e:
        # never print the address: a bot's token or a webhook's secret is in it
        why = f"{e.code} {e.read(200).decode('utf-8', 'replace')}"
        if e.code == 429:
            wait = e.headers.get("retry-after", "")
            return why, min(60, float(wait) if wait.replace(".", "", 1).isdigit() else 5)
        return why, 2 if e.code >= 500 else None
    except (OSError, ValueError) as e:
        return type(e).__name__, 2


async def send(chat, address, body):
    why = ""
    for _ in range(TRIES):
        answer = await asyncio.to_thread(post, address, body)
        if answer is None:
            return say(f"sent to {chat}")
        why, wait = answer
        if wait is None:
            break
        await asyncio.sleep(wait)
    say(f"NOT SENT to {chat}: {why}")


async def deliver(text):
    say(text.replace("\n", " | "))
    await asyncio.gather(*(send(*r) for r in requests(text)))


async def listen(handle):
    import websockets  # here, so that --dry needs nothing installed

    last_seq, seen, tasks = None, set(), set()
    while True:
        try:
            # the free key works from one address, and only the one with dots stays: the long
            # one (IPv6) of a home connection changes by itself, often every day
            async with websockets.connect(URL, family=socket.AF_INET) as ws:
                hello = {"op": "auth", "key": KEY}
                if last_seq is not None:
                    # after a break the server sends again what came in the last 15 minutes
                    hello["since_seq"] = last_seq
                await ws.send(json.dumps(hello))
                while True:
                    # a heartbeat comes every 5 seconds: 15 without a word, and the line is dead
                    msg = json.loads(await asyncio.wait_for(ws.recv(), 15))
                    if msg["type"] == "error":
                        say(msg["code"], msg["message"])
                        if msg["code"] in FINAL:
                            return
                    elif msg["type"] == "ready":
                        say(f"connected, plan {msg['tier']}, {msg['delay_ms']} ms after Pro")
                        last_seq = msg["head_seq"] if last_seq is None else last_seq
                    elif msg["type"] == "signal":
                        last_seq = max(last_seq or 0, msg["seq"])
                        # 0 is a test of your own, from Settings: it may come as often as you like
                        if (msg["seq"] and msg["seq"] in seen) or not wanted(msg):
                            continue
                        seen.add(msg["seq"])
                        # a slow chat never keeps the next alert waiting
                        task = asyncio.create_task(handle(alert(msg)))
                        tasks.add(task)
                        task.add_done_callback(tasks.discard)
        except (OSError, asyncio.TimeoutError, websockets.WebSocketException) as e:
            say("connection lost, trying again:", type(e).__name__)
        await asyncio.sleep(2)


def example(kind, title, coins):
    assets = [{"symbol": c, "markets": ["KRW", "USDT"] if kind == "listing" else []} for c in coins]
    event = {"kind": kind, "source": "upbit", "title": title, "assets": assets}
    event |= {"update": False, "edited": False}
    timing = {"published_ms": int(time.time() * 1000)}
    return {"seq": 0, "test": False, "replay": False, "event": event, "timing": timing}


def dry():
    print("Three examples, made up; nothing is sent.\n")
    for e in (
        example("listing", "Market Support for Example (XMPL)", ["XMPL"]),
        example("caution", "Example (XMPL) gets a warning", ["XMPL"]),
        example("delisting", "Support for ONE and TWO ends", ["ONE", "TWO"]),
    ):
        print(alert(e), "\n")
    chats = [chat for chat, _, _ in requests("x")]
    print("Chats in your settings:", ", ".join(chats) or "none yet, alerts are printed here")


if __name__ == "__main__":
    if "--dry" in sys.argv[1:]:
        dry()
    elif not KEY:
        raise SystemExit("TICKLISTING_KEY is missing: see the top of this file, or try --dry")
    else:
        try:
            asyncio.run(listen(deliver))
        except KeyboardInterrupt:
            pass
