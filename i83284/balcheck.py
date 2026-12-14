#!/usr/bin/env python3
"""Batch native-balance check for a list of addresses against multiple EVM chains.
Usage: balcheck.py addrs.txt out.json [chain ...]
Writes nonzero balances + per-chain counts. Low concurrency, batch 50."""
import json, sys, time, urllib.request

RPCS = {
    "avax":  "https://avax-mainnet.g.alchemy.com/v2/KV-1qzNClgdmikQ1q25lL",
    "eth":   "https://ethereum-rpc.publicnode.com",
    "arb":   "https://arb1.arbitrum.io/rpc",
    "base":  "https://mainnet.base.org",
    "op":    "https://mainnet.optimism.io",
    "bsc":   "https://bsc-dataseed.binance.org",
    "poly":  "https://polygon-bor-rpc.publicnode.com",
    "hype":  "https://rpc.hyperliquid.xyz/evm",
}

def rpc_batch(url, calls, tries=2):
    body = json.dumps(calls).encode()
    for t in range(tries):
        try:
            req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.loads(r.read())
        except Exception as e:
            if t == tries-1:
                return {"error": str(e)}
            time.sleep(2)

def main():
    addrs = [l.strip() for l in open(sys.argv[1]) if l.strip()]
    out = {}
    chains = sys.argv[3:] or list(RPCS)
    B = 50
    for ch in chains:
        url = RPCS[ch]
        nonzero = []
        err = 0
        for i in range(0, len(addrs), B):
            chunk = addrs[i:i+B]
            calls = [{"jsonrpc":"2.0","id":j,"method":"eth_getBalance","params":[a,"latest"]} for j,a in enumerate(chunk)]
            res = rpc_batch(url, calls)
            if "result" in res and isinstance(res.get("result"), list):
                for item in res["result"]:
                    j = item.get("id")
                    try:
                        val = int(item.get("result","0x0"),16)
                    except Exception:
                        continue
                    if val > 0:
                        nonzero.append([chunk[j], val, hex(val)])
            elif isinstance(res, list):
                for item in res:
                    j = item.get("id")
                    try:
                        val = int(item.get("result","0x0"),16)
                    except Exception:
                        continue
                    if val > 0:
                        nonzero.append([chunk[j], val, hex(val)])
            else:
                err += 1
            if (i//B) % 20 == 0: print(f"  {ch} batch {i//B}/{len(addrs)//B+1}", flush=True)
        time.sleep(0.1)
        out[ch] = {"checked": len(addrs), "nonzero": nonzero, "errors": err}
        print(f"{ch}: nonzero={len(nonzero)} errors={err}", flush=True)
        json.dump(out, open(sys.argv[2], "w"), indent=1)

if __name__ == "__main__":
    main()
