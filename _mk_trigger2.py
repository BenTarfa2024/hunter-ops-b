import os, subprocess, time, psutil

D = r"C:\tmp\opencode\work\remote_ci_b"
PYW = r"C:\Users\FUJITSU\.config\opencode\skills\crypto-knowledge\tools\venv\Scripts\pythonw.exe"
src = os.path.join(D, "cloud_trigger.py")
dst = os.path.join(D, "cloud_trigger_b.py")

# 1) rename
t = open(src, encoding="utf-8").read()
t = t.replace('LOG = os.path.join(BASE, "cloud_trigger.log")', 'LOG = os.path.join(BASE, "cloud_trigger_b.log")')
t = t.replace('STATE = os.path.join(BASE, "cloud_trigger_state.json")', 'STATE = os.path.join(BASE, "cloud_trigger_b_state.json")')
open(dst, "w", encoding="utf-8").write(t)
os.remove(src)
print("renamed ->", dst)

# 2) kill old instance
killed = []
for p in psutil.process_iter(["pid", "cmdline"]):
    try:
        cl = " ".join(p.info.get("cmdline") or [])
        if "remote_ci_b" in cl and "cloud_trigger" in cl:
            p.kill(); killed.append(p.info["pid"])
    except Exception:
        pass
print("killed", killed)
time.sleep(1)

# 3) respawn
outp = os.path.join(D, "cloud_trigger_b.out")
f = open(outp, "a", encoding="utf-8")
p = subprocess.Popen([PYW, dst], stdout=f, stderr=subprocess.STDOUT,
                     creationflags=0x00000008 | 0x08000000 | 0x00000200, close_fds=True)
print("spawned", p.pid)

# 4) add to bot_supervisor BOTS if missing
sup = r"C:\tmp\opencode\work\skimscan\bot_supervisor.py"
s = open(sup, encoding="utf-8").read()
line = '    r"C:\\tmp\\opencode\\work\\remote_ci_b\\cloud_trigger_b.py",  # B-session dispatcher'
if "cloud_trigger_b.py" not in s:
    anchor = '    r"C:\\tmp\\opencode\\work\\remote_ci\\cloud_trigger.py",'
    if anchor in s:
        # find the end of that line
        i = s.index(anchor); j = s.index("\n", i)
        s = s[:j+1] + line + "\n" + s[j+1:]
        open(sup, "w", encoding="utf-8").write(s)
        print("added to bot_supervisor BOTS")
    else:
        print("anchor not found")
else:
    print("already in BOTS")
