import os, subprocess, time, psutil

D = r"C:\tmp\opencode\work\remote_ci_b"
PYW = r"C:\Users\FUJITSU\.config\opencode\skills\crypto-knowledge\tools\venv\Scripts\pythonw.exe"
dst = os.path.join(D, "cloud_trigger_b.py")

killed = []
me = os.getpid()
for p in psutil.process_iter(["pid", "cmdline"]):
    try:
        if p.info["pid"] == me:
            continue
        cl = " ".join(p.info.get("cmdline") or [])
        if "remote_ci_b" in cl and "trigger" in cl and "python" in cl.lower():
            p.kill(); killed.append(p.info["pid"])
    except Exception:
        pass
print("killed", killed)
time.sleep(1.5)

outp = os.path.join(D, "cloud_trigger_b.out")
f = open(outp, "a", encoding="utf-8")
p = subprocess.Popen([PYW, dst], stdout=f, stderr=subprocess.STDOUT,
                     creationflags=0x00000008 | 0x08000000 | 0x00000200, close_fds=True)
print("respawned", p.pid)
time.sleep(6)
try:
    print(open(os.path.join(D, "cloud_trigger_b.log"), encoding="utf-8").read().splitlines()[-1])
except Exception as e:
    print("log err", e)
