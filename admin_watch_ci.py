#!/usr/bin/env python3
"""admin_watch_ci.py — admin/role/pause event watcher via eth_getLogs (GitHub Actions).

Watches: OwnershipTransferred, RoleGranted, RoleRevoked, Paused, Unpaused
Usage: python admin_watch_ci.py --chain ethereum --blocks 300 --chunk 100
"""
import argparse
import json
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))

T_OWN = "0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0"   # OwnershipTransferred(address,address)
T_GRANT = "0x2f8788117e7eff1d82e926ec794901d17c78024a50270940304540a733656f0d"  # RoleGranted(bytes32,address,address)
T_REVOKE = "0xf6391f5c32d9c69d2a47ea670b442974b53935d1edc7fd64eb21e047a839171b"  # RoleRevoked(bytes32,address,address)
T_PAUSED = "0x62e78cea01bee320cd4e420270b5ea74000d11b0c9f74754ebdbfc544b05a258"  # Paused(address)
T_UNPAUSED = "0x5db9ee0a495bf2e6ff9c91a7834c1ba4fdd244a5e8aa4e537bd38aeae4b073aa"  # Unpaused(address)
TOPICS = [T_OWN, T_GRANT, T_REVOKE, T_PAUSED, T_UNPAUSED]

RPCS = {
    "ethereum": ["https://ethereum.publicnode.com", "https://eth.drpc.org"],
    "base": ["https://base.publicnode.com", "https://base.drpc.org"],
    "arbitrum": ["https://arbitrum.publicnode.com", "https://arbitrum.drpc.org"],
    "optimism": ["https://optimism.publicnode.com", "https://optimism.drpc.org"],
    "polygon": ["https://polygon-bor-rpc.publicnode.com", "https://polygon.drpc.org"],
    "bsc": ["https://bsc-rpc.publicnode.com", "https://bsc.drpc.org"],
    "avalanche": ["https://avalanche-c-chain-rpc.publicnode.com", "https://avalanche.drpc.org"],
}


def rpc(url, method, params, timeout=45):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        j = json.load(r)
    if j.get("error"):
        raise RuntimeError(str(j["error"])[:160])
    return j.get("result")


def rpc_multi(urls, method, params, tries=2):
    last = None
    for u in urls:
        for _ in range(tries):
            try:
                return rpc(u, method, params)
            except Exception as e:
                last = e
                time.sleep(0.6)
    raise last if last else RuntimeError("rpc failed")


def fmt(log):
    t = log.get("topics") or []
    t0 = t[0].lower() if t else ""
    a = "0x" + log.get("address", "")[2:].lower()
    if t0 == T_OWN and len(t) >= 3:
        return "Ownership", "0x%s -> 0x%s" % (t[1][-40:], t[2][-40:])
    if t0 == T_GRANT and len(t) >= 4:
        return "RoleGranted", "role=%s acct=0x%s" % (t[1][:18], t[2][-40:])
    if t0 == T_REVOKE and len(t) >= 4:
        return "RoleRevoked", "role=%s acct=0x%s" % (t[1][:18], t[2][-40:])
    if t0 == T_PAUSED:
        return "Paused", ("0x" + t[1][-40:]) if len(t) > 1 else ""
    if t0 == T_UNPAUSED:
        return "Unpaused", ("0x" + t[1][-40:]) if len(t) > 1 else ""
    return "Other", ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chain", required=True, choices=list(RPCS))
    ap.add_argument("--blocks", type=int, default=300)
    ap.add_argument("--chunk", type=int, default=100)
    a = ap.parse_args()

    urls = RPCS[a.chain]
    try:
        tg = json.load(open(os.path.join(HERE, "upgrade_targets_ci.json"), encoding="utf-8"))
        watch = tg.get(a.chain) or []
    except Exception:
        watch = []

    latest = int(rpc_multi(urls, "eth_blockNumber", []), 16)
    start = max(0, latest - a.blocks)
    rows = []
    lo = start
    filtered = False
    while lo <= latest:
        hi = min(latest, lo + a.chunk - 1)
        flt = {"fromBlock": hex(lo), "toBlock": hex(hi), "topics": [TOPICS]}
        logs = None
        if not filtered:
            try:
                logs = rpc_multi(urls, "eth_getLogs", [flt])
            except Exception:
                logs = None
        if logs is None and watch:
            filtered = True
            acc = []
            ok = True
            for i in range(0, len(watch), 5):
                try:
                    got = rpc_multi(urls, "eth_getLogs", [dict(flt, address=watch[i:i + 5])])
                    acc.extend(got or [])
                except Exception:
                    ok = False
                    break
            if ok:
                logs = acc
        for lg in (logs or []):
            try:
                kind, det = fmt(lg)
                rows.append((int(lg.get("blockNumber", "0x0"), 16), kind, lg.get("address", ""), det,
                             lg.get("transactionHash", "")))
            except Exception:
                continue
        lo = hi + 1
    rows.sort()
    print("## admin_watch %s: %d events in blocks %d..%d%s" % (a.chain, len(rows), start, latest,
          " (filtered mode)" if filtered else ""))
    print("| block | kind | contract | detail | tx |")
    print("|---:|---|---|---|---|")
    for (b, k, c, d, tx) in rows[-60:]:
        print("| %d | %s | `%s` | %s | `%s` |" % (b, k, c, d, tx))
    return 0


if __name__ == "__main__":
    sys.exit(main())
