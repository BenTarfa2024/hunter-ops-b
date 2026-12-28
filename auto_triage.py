#!/usr/bin/env python3
"""auto_triage.py — newest Sourcify-verified contracts -> native balance check -> audit_queue.jsonl (stateful).

State:
  state/seen_verified.json   addresses already evaluated
  audit_queue.jsonl          appended candidates: {ts, chain, address, verifiedAt, match, balance}
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
QUEUE = os.path.join(HERE, "audit_queue.jsonl")
SDIR = os.path.join(HERE, "state")
SEEN = os.path.join(SDIR, "seen_verified.json")

CH = {
    "ethereum": (1, "https://ethereum.publicnode.com"),
    "base": (8453, "https://base.publicnode.com"),
    "arbitrum": (42161, "https://arbitrum.publicnode.com"),
    "optimism": (10, "https://optimism.publicnode.com"),
    "polygon": (137, "https://polygon-bor-rpc.publicnode.com"),
    "bsc": (56, "https://bsc-rpc.publicnode.com"),
    "avalanche": (43114, "https://avalanche-c-chain-rpc.publicnode.com"),
}
UA = "pulse-hunter-autotriage/1.0"


def getj(url, timeout=45):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    return json.load(urllib.request.urlopen(req, timeout=timeout))


def rpc_batch(url, addrs, timeout=45):
    payload = [{"jsonrpc": "2.0", "id": i, "method": "eth_getBalance", "params": [a, "latest"]} for i, a in enumerate(addrs)]
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    out = json.load(urllib.request.urlopen(req, timeout=timeout))
    res = {}
    for it in out:
        if "id" in it and it.get("result"):
            res[addrs[it["id"]].lower()] = int(it["result"], 16)
    return res


def main():
    os.makedirs(SDIR, exist_ok=True)
    try:
        seen = json.load(open(SEEN, encoding="utf-8"))
    except Exception:
        seen = {}
    new_rows = []
    for chain, (cid, rpc) in CH.items():
        try:
            d = getj("https://sourcify.dev/server/v2/contracts/%d?limit=40&sort=desc" % cid)
            items = d.get("results") or []
        except Exception as e:
            print("sourcify err", chain, str(e)[:80])
            continue
        addrs = [it["address"] for it in items if it.get("address")]
        cand = [a for a in addrs if a.lower() not in seen]
        if not cand:
            continue
        try:
            bals = rpc_batch(rpc, cand)
        except Exception as e:
            print("rpc err", chain, str(e)[:80])
            continue
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        for it in items:
            a = it.get("address")
            if not a:
                continue
            al = a.lower()
            if al in seen:
                continue
            seen[al] = now
            b = bals.get(al, 0)
            if b > 0:
                new_rows.append({"ts": now, "chain": chain, "address": a, "verifiedAt": it.get("verifiedAt"),
                                 "match": it.get("match"), "balance": b / 1e18})
    if new_rows:
        with open(QUEUE, "a", encoding="utf-8") as f:
            for r in new_rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    json.dump(seen, open(SEEN, "w", encoding="utf-8"))
    print("## auto_triage: %d new funded contracts (seen=%d)" % (len(new_rows), len(seen)))
    print("| chain | address | balance | verifiedAt | match |")
    print("|---|---|---:|---|---|")
    for r in new_rows:
        print("| %s | `%s` | %.6f | %s | %s |" % (r["chain"], r["address"], r["balance"], r["verifiedAt"], r["match"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
