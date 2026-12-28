p = r"C:\tmp\opencode\work\remote_ci_b\tg_alert.py"
t = open(p, encoding="utf-8").read()
if "TG_ENABLED = False" not in t:
    t = t.replace('DEDUPE = os.path.join(BASE, "tg_alert_dedupe.json")',
                  'DEDUPE = os.path.join(BASE, "tg_alert_dedupe.json")\n\n'
                  '# Telegram is ONLY for CONFIRMED vulnerabilities (manual use).\n'
                  '# Leave False; set True (or env TG_ENABLED=1) only when sending a confirmed finding.\n'
                  'TG_ENABLED = False')
    t = t.replace('''    if not tok or not chat:
        return False
    k = str(key) if key else str(hash(text))''',
'''    if not tok or not chat:
        return False
    if not (TG_ENABLED or os.environ.get("TG_ENABLED") == "1"):
        return False
    k = str(key) if key else str(hash(text))''')
    open(p, "w", encoding="utf-8").write(t)
    print("tg_alert gated")
else:
    print("tg_alert already gated")

p2 = r"C:\tmp\opencode\work\remote_ci_b\cloud_digest.py"
t2 = open(p2, encoding="utf-8").read()
if "return None  # DISABLED" not in t2:
    t2 = t2.replace('def send_telegram(sections):\n    """Send ONLY high-probability-of-vulnerability items to Telegram.',
                    'def send_telegram(sections):\n    return None  # DISABLED: routine Telegram off (confirmed-vuln alerts only, via tg_alert.py)\n    """Send ONLY high-probability-of-vulnerability items to Telegram.')
    open(p2, "w", encoding="utf-8").write(t2)
    print("cloud_digest send_telegram disabled")
else:
    print("cloud_digest already disabled")
