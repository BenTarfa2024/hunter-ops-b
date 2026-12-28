import os, subprocess, time

D = r"C:\tmp\opencode\work\remote_ci_b"
PYW = r"C:\Users\FUJITSU\.config\opencode\skills\crypto-knowledge\tools\venv\Scripts\pythonw.exe"
dst = os.path.join(D, "cloud_trigger_b.py")

outp = os.path.join(D, "cloud_trigger_b.out")
f = open(outp, "a", encoding="utf-8")
p = subprocess.Popen([PYW, dst], stdout=f, stderr=subprocess.STDOUT,
                     creationflags=0x00000008 | 0x08000000 | 0x00000200, close_fds=True)
print("spawned", p.pid)

sup = r"C:\tmp\opencode\work\skimscan\bot_supervisor.py"
s = open(sup, encoding="utf-8").read()
if "cloud_trigger_b.py" not in s:
    anchor = '    r"C:\\tmp\\opencode\\work\\remote_ci\\cloud_trigger.py",'
    i = s.index(anchor); j = s.index("\n", i)
    line = '    r"C:\\tmp\\opencode\\work\\remote_ci_b\\cloud_trigger_b.py",  # B-session dispatcher'
    s = s[:j+1] + line + "\n" + s[j+1:]
    open(sup, "w", encoding="utf-8").write(s)
    print("added to bot_supervisor BOTS")
else:
    print("already in BOTS")
