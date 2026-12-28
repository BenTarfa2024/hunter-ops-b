import os, re, shutil

D = r"C:\tmp\opencode\work\remote_ci_b"
WF = os.path.join(D, ".github", "workflows")

# 1) copy tg_alert.py template into repo
shutil.copyfile(r"C:\tmp\opencode\work\skimscan\tg_alert.py", os.path.join(D, "tg_alert.py"))
print("copied tg_alert.py")

# 2) strip telegram env from workflows and pipe output to GITHUB_STEP_SUMMARY
for fn in sorted(os.listdir(WF)):
    if not fn.endswith(".yml"):
        continue
    p = os.path.join(WF, fn)
    t = open(p, encoding="utf-8").read()
    t2 = re.sub(r"\n\s+env:\n\s+TELEGRAM_BOT_TOKEN:.*\n\s+TELEGRAM_CHAT_ID:.*", "", t)
    n = 0
    def add_tee(m):
        global n
        n += 1
        return m.group(1) + ' | tee -a "$GITHUB_STEP_SUMMARY"'
    t2 = re.sub(r"(      - run: python [^\n]+)", add_tee, t2)
    open(p, "w", encoding="utf-8", newline="").write(t2)
    print(fn, "env_removed:", (t2 != t), "tee_added:", n, "telegram_left:", "TELEGRAM" in t2)

# 3) disable telegram sending in cloud_digest.py
p = os.path.join(D, "cloud_digest.py")
t = open(p, encoding="utf-8").read()
t = t.replace('''    try:
        send_telegram(outp)
    except Exception as e:
        print("tg err", str(e)[:120])''',
'''    # Telegram disabled: only real vulnerabilities go to Telegram (see tg_alert.py)
    # try:
    #     send_telegram(outp)
    # except Exception as e:
    #     print("tg err", str(e)[:120])''')
open(p, "w", encoding="utf-8").write(t)
print("cloud_digest telegram disabled:", "send_telegram(outp)" not in t.split("# try:")[0])
