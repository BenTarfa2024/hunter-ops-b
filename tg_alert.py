# -*- coding: utf-8 -*-
"""tg_alert.py — tiny Telegram alerter for local bots (Arabic-friendly, with dedupe)."""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
DEDUPE = os.path.join(BASE, "tg_alert_dedupe.json")

# Telegram is ONLY for CONFIRMED vulnerabilities (manual use).
# Leave False; set True (or env TG_ENABLED=1) only when sending a confirmed finding.
TG_ENABLED = False


def _load():
    try:
        return json.load(open(DEDUPE, encoding="utf-8"))
    except Exception:
        return {}


def _save(d):
    try:
        json.dump(d, open(DEDUPE, "w", encoding="utf-8"))
    except Exception:
        pass


EXPLORERS = {
    "ethereum": "https://etherscan.io", "eth": "https://etherscan.io",
    "base": "https://basescan.org", "arbitrum": "https://arbiscan.io",
    "optimism": "https://optimistic.etherscan.io", "polygon": "https://polygonscan.com",
    "polygon_pos": "https://polygonscan.com", "bsc": "https://bscscan.com",
    "avalanche": "https://snowtrace.io", "avax": "https://snowtrace.io",
}


def url(chain, addr=None, tx=None):
    b = EXPLORERS.get((chain or "").lower(), "")
    if not b:
        return ""
    if tx:
        return b + "/tx/" + str(tx)
    if addr:
        return b + "/address/" + str(addr)
    return b


def card(title, fields):
    """Build a professional alert card.
    fields: list of (label, value). Returns multiline text."""
    lines = ["🔥 " + title, "━━━━━━━━━━━━━━"]
    for k, v in fields:
        lines.append("%s: %s" % (k, v))
    lines.append("🕒 " + time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()))
    return "\n".join(lines)


def send(text, key=None, cooldown=1800):
    """Send text to Telegram (silently ignores if not configured). Returns True if sent."""
    # session-B bot first (@sacnogx_bot), never the session-A bot
    tok = os.environ.get("TELEGRAM_BOT_TOKEN_B") or os.environ.get("TELEGRAM_BOT_TOKEN")
    chat = os.environ.get("TELEGRAM_CHAT_ID_B") or os.environ.get("TELEGRAM_CHAT_ID")
    if not tok or not chat:
        try:
            sys.path.insert(0, BASE)
            from secrets_util import load
            s = load()
            tok = tok or s.get("TELEGRAM_BOT_TOKEN_B") or s.get("TELEGRAM_BOT_TOKEN")
            chat = chat or s.get("TELEGRAM_CHAT_ID_B") or s.get("TELEGRAM_CHAT_ID")
        except Exception:
            pass
    if not tok or not chat:
        return False
    if not (TG_ENABLED or os.environ.get("TG_ENABLED") == "1"):
        return False
    k = str(key) if key else str(hash(text))
    d = _load()
    now = time.time()
    if d.get(k) and (now - d[k]) < cooldown:
        return False
    d[k] = now
    if len(d) > 800:
        d = {kk: vv for kk, vv in d.items() if (now - vv) < 86400}
    _save(d)
    try:
        data = urllib.parse.urlencode({"chat_id": chat, "text": text[:3900]}).encode()
        urllib.request.urlopen(urllib.request.Request("https://api.telegram.org/bot%s/sendMessage" % tok, data=data), timeout=15).read()
        return True
    except Exception:
        return False
