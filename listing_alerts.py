"""An alert in Telegram, Discord or Slack when Upbit, Binance or another exchange lists a new coin.

    python listing_alerts.py --dry      shows three alerts as they would look; no key, no network
    python listing_alerts.py            listens and sends; without a chat it prints here

Put your settings into a file called .env beside this one, a line each:
    TICKLISTING_KEY=...                 the free key from ticklisting.com, your account, API keys
    TELEGRAM_TOKEN=... and TELEGRAM_CHAT=...    your own bot from @BotFather, and the chat's number
    DISCORD_WEBHOOK=https://...         Discord: channel, Integrations, Webhooks
    SLACK_WEBHOOK=https://...           Slack: an app with "Incoming Webhooks"
    EXCHANGES=upbit,binance             leave it out for all of them
    KINDS=listing,delisting             leave it out for new listings only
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


URL = os.environ.get("TICKLISTING_URL", "wss://gw.ticklisting.com/v1/stream")
KEY = os.environ.get("TICKLISTING_KEY", "")
VERSION = "0.2.0"
FINAL = {"AUTH_FAILED", "TOKEN_EXPIRED", "PLAN_REQUIRED", "IP_NOT_ALLOWED"}
FINAL |= {"PROTOCOL_UNSUPPORTED", "BAD_FRAME"}
KINDS, EXCHANGES = words("KINDS", "listing"), words("EXCHANGES")
HEAD = {"listing": "New listing", "delisting": "Delisting", "monitoring_tag_add": "Monitoring tag"}
TRIES = 4


def say(*what):
    print(datetime.now(timezone.utc).strftime("%H:%M:%S"), *what, flush=True)


def wanted(signal):
    event = signal["event"]
    if signal["test"] and os.environ.get("TESTS") != "1":
        return False
    return event["kind"] in KINDS and (not EXCHANGES or event["venue"] in EXCHANGES)


def alert(signal, late=False):
    """The message: what, where, which coins, the exchange's own headline and its post."""
    event = signal["event"]
    kind = event["kind"]
    coins = [a["symbol"] or a["name"] for a in event["assets"]]
    head = HEAD.get(kind, kind.replace("_", " ").capitalize())
    head += f" on {event['venue'].replace('_', ' ').title()}"
    head += " futures" if event.get("market") == "perp" and event["venue"] == "binance" else ""
    head += f": {', '.join(c for c in coins if c)}" if any(coins) else ""
    if signal["test"]:
        head = f"TEST, not real. {head}"
    if late:  # it was sent while the connection was gone
        minutes = round((time.time() * 1000 - signal["timing"]["detectedAtMs"]) / 60_000)
        head += f" ({minutes} min ago)"
    seen = datetime.fromtimestamp(signal["timing"]["detectedAtMs"] / 1000, timezone.utc)
    lines = [head, event["title"], f"Seen {seen:%H:%M:%S} UTC", event["url"]]
    if event["unconfirmed"]:
        lines.insert(1, "Unconfirmed: look at the exchange's post first.")
    return "\n".join(line for line in lines if line)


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
                hello = {"contractVersion": VERSION, "type": "auth", "seq": 1, "token": KEY}
                hello |= {"ts": int(time.time() * 1000), "supportedVersions": [VERSION]}
                # after a break the server sends again what came in the last 15 minutes
                await ws.send(json.dumps({**hello, "sinceSignalSeq": last_seq}))
                async for raw in ws:
                    msg = json.loads(raw)
                    if msg["type"] == "error":
                        say(msg["code"], msg["message"])
                        if msg["code"] in FINAL:
                            return
                    elif msg["type"] == "ready":
                        say(f"connected, plan {msg['tier']}, {msg['delayMs']} ms after Pro")
                        last_seq = msg["headSignalSeq"] if last_seq is None else last_seq
                    elif msg["type"] == "signal":
                        signal = msg["signal"]
                        last_seq = signal["signalSeq"]
                        if signal["id"] in seen or not wanted(signal):
                            continue
                        seen.add(signal["id"])
                        # a slow chat never keeps the next alert waiting
                        task = asyncio.create_task(handle(alert(signal, msg["delivery"]["replay"])))
                        tasks.add(task)
                        task.add_done_callback(tasks.discard)
        except (OSError, websockets.WebSocketException) as e:
            say("connection lost, trying again:", type(e).__name__)
        await asyncio.sleep(2)


def example(kind, venue, title, coins, url):
    assets = [{"symbol": c, "name": None} for c in coins]
    event = {"kind": kind, "venue": venue, "title": title, "url": url, "assets": assets}
    timing = {"detectedAtMs": int(time.time() * 1000)}
    return {"test": False, "event": {**event, "unconfirmed": False}, "timing": timing}


def dry():
    print("Three examples, made up; nothing is sent.\n")
    base = "https://ticklisting.com/listings/"
    for e in (
        example("listing", "upbit", "Market Support for Example (XMPL)", ["XMPL"], base),
        example("listing", "binance", "Binance Will List Example (XMPL)", ["XMPL"], base),
        example("delisting", "binance", "Binance Will Delist ONE, TWO", ["ONE", "TWO"], base),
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
