p = r"C:\tmp\opencode\work\remote_ci_b\cloud_trigger_b.py"
t = open(p, encoding="utf-8").read()
old = 'SCHED = {"approvals.yml": 5, "liquidation_scan.yml": 5, "sourcify_new.yml": 5, "tvl_drop.yml": 5, "upgrade_watch.yml": 5, "whale_flows.yml": 5, "yields_anomaly.yml": 5}'
new = ('SCHED = {"approvals.yml": 5, "liquidation_scan.yml": 5, "sourcify_new.yml": 5, "tvl_drop.yml": 5, '
       '"upgrade_watch.yml": 5, "whale_flows.yml": 5, "yields_anomaly.yml": 5, '
       '"auto_triage.yml": 15, "admin_watch.yml": 10}')
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8").write(t)
    print("SCHED updated")
else:
    print("old SCHED not found")
