import io, os, subprocess, sys, time

SRC = r"C:\tmp\opencode\work\remote_ci\cloud_trigger.py"
DST = r"C:\tmp\opencode\work\remote_ci_b\cloud_trigger.py"
PYW = r"C:\Users\FUJITSU\.config\opencode\skills\crypto-knowledge\tools\venv\Scripts\pythonw.exe"

t = open(SRC, encoding="utf-8").read()
t = t.replace('REPO = "BenTarfa2024/pulse-hunter"', 'REPO = "BenTarfa2024/hunter-ops-b"')
old = 'SCHED = {"pulse.yml": 5, "newpools.yml": 5, "arb.yml": 5, "watch.yml": 5, "hacks.yml": 10}'
new = ('SCHED = {"approvals.yml": 5, "liquidation_scan.yml": 5, "sourcify_new.yml": 5, "tvl_drop.yml": 5, '
       '"upgrade_watch.yml": 5, "whale_flows.yml": 5, "yields_anomaly.yml": 5}')
assert old in t
t = t.replace(old, new)
open(DST, "w", encoding="utf-8").write(t)
print("wrote", DST, len(t))

# spawn detached
outp = os.path.join(r"C:\tmp\opencode\work\remote_ci_b", "cloud_trigger.out")
f = open(outp, "a", encoding="utf-8")
p = subprocess.Popen([PYW, DST], stdout=f, stderr=subprocess.STDOUT,
                     creationflags=0x00000008 | 0x08000000 | 0x00000200, close_fds=True)
print("spawned", p.pid)
