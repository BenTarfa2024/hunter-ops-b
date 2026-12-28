import psutil

k = []
for p in psutil.process_iter(["pid", "cmdline"]):
    try:
        cl = " ".join(p.info.get("cmdline") or [])
        if "remote_ci_b" in cl and "cloud_trigger_b" in cl:
            p.kill()
            k.append(p.info["pid"])
    except Exception:
        pass
print("killed", k)
