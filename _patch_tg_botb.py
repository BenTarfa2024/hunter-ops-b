import re

p = r"C:\tmp\opencode\work\remote_ci_b\tg_alert.py"
t = open(p, encoding="utf-8").read()
t = t.replace('''    tok = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat = os.environ.get("TELEGRAM_CHAT_ID")''',
'''    # session-B bot first (@sacnogx_bot), never the session-A bot
    tok = os.environ.get("TELEGRAM_BOT_TOKEN_B") or os.environ.get("TELEGRAM_BOT_TOKEN")
    chat = os.environ.get("TELEGRAM_CHAT_ID_B") or os.environ.get("TELEGRAM_CHAT_ID")''')
t = t.replace('''            tok = tok or s.get("TELEGRAM_BOT_TOKEN")
            chat = chat or s.get("TELEGRAM_CHAT_ID")''',
'''            tok = tok or s.get("TELEGRAM_BOT_TOKEN_B") or s.get("TELEGRAM_BOT_TOKEN")
            chat = chat or s.get("TELEGRAM_CHAT_ID_B") or s.get("TELEGRAM_CHAT_ID")''')
open(p, "w", encoding="utf-8").write(t)

p2 = r"C:\tmp\opencode\work\remote_ci_b\cloud_digest.py"
t2 = open(p2, encoding="utf-8").read()
t2 = t2.replace('m1 = re.search(r\'TELEGRAM_BOT_TOKEN=["\\\']?([^\\s"\\\']+)\', t)',
                'm1 = re.search(r\'TELEGRAM_BOT_TOKEN_B=["\\\']?([^\\s"\\\']+)\', t) or re.search(r\'TELEGRAM_BOT_TOKEN=["\\\']?([^\\s"\\\']+)\', t)')
t2 = t2.replace('m2 = re.search(r\'TELEGRAM_CHAT_ID=["\\\']?([^\\s"\\\']*)\', t)',
                'm2 = re.search(r\'TELEGRAM_CHAT_ID_B=["\\\']?([^\\s"\\\']*)\', t) or re.search(r\'TELEGRAM_CHAT_ID=["\\\']?([^\\s"\\\']*)\', t)')
open(p2, "w", encoding="utf-8").write(t2)
print("patched tg_alert.py + cloud_digest.py")
print("B in tg_alert:", "TELEGRAM_BOT_TOKEN_B" in t)
print("B in digest:", "TELEGRAM_BOT_TOKEN_B" in t2)
