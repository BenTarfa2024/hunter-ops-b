p = r'C:\tmp\opencode\work\remote_ci_b\cloud_digest.py'
t = open(p, encoding='utf-8').read()
i = t.index('def send_telegram(')
j = t.index('if __name__')

new_fn = '''def send_telegram(sections):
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
            mm = re.search(r"## tvl_drop (\\w+): (\\d+) protocols", ln)
            if mm and int(mm.group(2)) > 0:
                rows = [x for x in lines[i + 1:i + 6]
                        if "|" in x and "---" not in x and "protocol |" not in x]
                vals = []
                for x in rows:
                    m2 = re.search(r"\\|\\s*(-?\\d+(?:\\.\\d+)?)\\s*\\|\\s*$", x)
                    if m2:
                        vals.append(float(m2.group(1)))
                if mm.group(1) == "h1" or (vals and min(vals) <= -40):
                    important.append("\\U0001F525\\U0001F4C9 \\u0647\\u0628\\u0648\\u0637 TVL (\\u0627\\u062d\\u062a\\u0645\\u0627\\u0644 \\u062b\\u063a\\u0631\\u0629) \\u062e\\u0644\\u0627\\u0644 %s:" % mm.group(1))
                    for x in rows:
                        important.append("   " + x.strip())
            mw = re.search(r"## whale_flows (\\w+): (\\d+) large transfers", ln)
            if mw and int(mw.group(2)) > 0:
                important.append("\\U0001F525\\U0001F40B whale_flows %s \\u2014 %s \\u0646\\u0642\\u0644\\u0629 \\u0643\\u0628\\u064a\\u0631\\u0629:" % (mw.group(1), mw.group(2)))
                for x in lines[i + 1:i + 6]:
                    if "|" in x and "---" not in x and "block |" not in x:
                        important.append("   " + x.strip())
    if not important:
        print("tg: nothing high-signal")
        return
    text = "\\U0001F525 hunter-ops-b \\u2014 \\u0627\\u062d\\u062a\\u0645\\u0627\\u0644 \\u062b\\u063a\\u0631\\u0629 \\u0639\\u0627\\u0644\\u064a\\n" + "\\n".join(important)[:3800]
    data = json.dumps({"chat_id": chat, "text": text}).encode()
    req = urllib.request.Request("https://api.telegram.org/bot%s/sendMessage" % tok, data=data,
                                 headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=20)
    print("tg sent high-signal", len(text))


'''
t = t[:i] + new_fn + t[j:]
open(p, 'w', encoding='utf-8').write(t)
print('rewrote send_telegram')
import py_compile
py_compile.compile(p, doraise=True)
print('compiles ok')
