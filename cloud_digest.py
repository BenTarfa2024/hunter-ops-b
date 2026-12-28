#!/usr/bin/env python3
"""cloud_digest.py — pull latest hunter-ops-b workflow outputs into one compact file.

Usage: python cloud_digest.py
Writes cloud_digest.md next to this script (summary lines + first table rows per workflow).
All gh calls go through ghq.py (CREATE_NO_WINDOW).
"""
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
GHQ = os.path.join(HERE, "ghq.py")
REPO = "BenTarfa2024/hunter-ops-b"
OUT = os.path.join(HERE, "cloud_digest.md")
WFS = ["sourcify_new.yml", "tvl_drop.yml", "yields_anomaly.yml", "whale_flows.yml",
       "liquidation_scan.yml", "upgrade_watch.yml", "approvals.yml"]


def ghq(args, timeout=90):
    try:
        r = subprocess.run([sys.executable, GHQ] + args, capture_output=True, text=True,
                           encoding="utf-8", errors="ignore", timeout=timeout)
        return r.stdout or ""
    except Exception as e:
        return "ERR " + str(e)[:100]


def strip_ts(line):
    # log line: "job\t2026-...Z rest" or "2026-...Z rest"
    part = line.split("\t")[-1]
    m = re.match(r"^\d{4}-\d\d-\d\dT[0-9:.]+Z\s?(.*)$", part)
    return m.group(1) if m else part


def main():
    outp = ["# hunter-ops-b cloud digest — %s UTC\n" % datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")]
    for wf in WFS:
        j = ghq(["run", "list", "-R", REPO, "--workflow", wf, "--limit", "1",
                 "--json", "databaseId,status,conclusion,createdAt"])
        row = {}
        try:
            lst = json.loads(j or "[]")
            row = lst[0] if lst else {}
        except Exception:
            pass
        if not row:
            outp.append("## %s: no runs\n" % wf)
            continue
        rid = row.get("databaseId"); st = row.get("status"); cc = row.get("conclusion")
        head = "## %s  run=%s %s/%s %s\n" % (wf, rid, st, cc, row.get("createdAt", ""))
        lines = []
        if st == "completed":
            log = ghq(["run", "view", str(rid), "-R", REPO, "--log"], timeout=120)
            for l in log.splitlines():
                if "\t" not in l and " " not in l:
                    continue
                s = strip_ts(l)
                if s.startswith("## ") or (s.startswith("|") and "---" not in s):
                    lines.append(s[:220])
        out = [head]
        # keep summary "##" lines and at most 12 table/data rows
        nrow = 0
        for s in lines:
            if s.startswith("## "):
                out.append(s + "\n")
            elif nrow < 12:
                out.append("  " + s + "\n"); nrow += 1
        outp.append("".join(out))
    open(OUT, "w", encoding="utf-8").write("\n".join(outp))
    print("wrote", OUT, os.path.getsize(OUT))
    # Telegram disabled: only real vulnerabilities go to Telegram (see tg_alert.py)
    # try:
    #     send_telegram(outp)
    # except Exception as e:
    #     print("tg err", str(e)[:120])


def _tg_conf():
    p = r"C:\Users\FUJITSU\.config\opencode\.secrets\crypto-secrets.sh"
    t = open(p, encoding="utf-8", errors="ignore").read()
    m1 = re.search(r'TELEGRAM_BOT_TOKEN_B=["\']?([^\s"\']+)', t) or re.search(r'TELEGRAM_BOT_TOKEN=["\']?([^\s"\']+)', t)
    m2 = re.search(r'TELEGRAM_CHAT_ID_B=["\']?([^\s"\']*)', t) or re.search(r'TELEGRAM_CHAT_ID=["\']?([^\s"\']*)', t)
    return (m1.group(1) if m1 else None), (m2.group(1) if m2 else None)


def send_telegram(sections):
    return None  # DISABLED: routine Telegram off (confirmed-vuln alerts only, via tg_alert.py)
    """Send ONLY high-probability-of-vulnerability items to Telegram.

    Criteria (high signal only):
      - tvl_drop h1 > 0  (acute, 1h drop >=25%)
      - tvl_drop d1 worst <= -40%
      - whale_flows > 0
    """
    import urllib.request
    tok, chat = _tg_conf()
    if not tok or not chat:
        print("tg skip (no token/chat)")
        return
    important = []
    for s in sections:
        lines = s.splitlines()
        for i, ln in enumerate(lines):
            mm = re.search(r"## tvl_drop (\w+): (\d+) protocols", ln)
            if mm and int(mm.group(2)) > 0:
                rows = [x for x in lines[i + 1:i + 6]
                        if "|" in x and "---" not in x and "protocol |" not in x]
                vals = []
                for x in rows:
                    m2 = re.search(r"\|\s*(-?\d+(?:\.\d+)?)\s*\|\s*$", x)
                    if m2:
                        vals.append(float(m2.group(1)))
                if mm.group(1) == "h1" or (vals and min(vals) <= -40):
                    important.append("\U0001F525\U0001F4C9 \u0647\u0628\u0648\u0637 TVL (\u0627\u062d\u062a\u0645\u0627\u0644 \u062b\u063a\u0631\u0629) \u062e\u0644\u0627\u0644 %s:" % mm.group(1))
                    for x in rows:
                        important.append("   " + x.strip())
            mw = re.search(r"## whale_flows (\w+): (\d+) large transfers", ln)
            if mw and int(mw.group(2)) > 0:
                important.append("\U0001F525\U0001F40B whale_flows %s \u2014 %s \u0646\u0642\u0644\u0629 \u0643\u0628\u064a\u0631\u0629:" % (mw.group(1), mw.group(2)))
                for x in lines[i + 1:i + 6]:
                    if "|" in x and "---" not in x and "block |" not in x:
                        important.append("   " + x.strip())
    if not important:
        print("tg: nothing high-signal")
        return
    text = "\U0001F525 hunter-ops-b \u2014 \u0627\u062d\u062a\u0645\u0627\u0644 \u062b\u063a\u0631\u0629 \u0639\u0627\u0644\u064a\n" + "\n".join(important)[:3800]
    data = json.dumps({"chat_id": chat, "text": text}).encode()
    req = urllib.request.Request("https://api.telegram.org/bot%s/sendMessage" % tok, data=data,
                                 headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=20)
    print("tg sent high-signal", len(text))


if __name__ == "__main__":
    main()
