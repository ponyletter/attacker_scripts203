#!/bin/bash
mkdir -p /root/osint/peek && cd /root/osint/peek
UA='Mozilla/5.0 (X11; Linux x86_64) Chrome/126.0 Safari/537.36'
dl(){ url="$1"; out="$2"; curl -sSL -m 30 -A "$UA" "$url" -o "$out" -w "%{http_code} %{size_download} $url\n"; }
dl https://raw.githubusercontent.com/pyth-network/pyth-crosschain/main/lazer/contracts/evm/test/PythLazerApi.t.sol pyth_test.sol
dl https://raw.githubusercontent.com/ProvableHQ/compliant-stablecoin/main/bridge_program/src/main.leo provable_main.leo
dl https://raw.githubusercontent.com/curvefi/pyth-report-bank/main/pyth.py curvefi_pyth.py
dl https://raw.githubusercontent.com/cybasecurity/clarity-skills/main/skills/clarity-oracles/SKILL.md clarity_skill.md
dl https://raw.githubusercontent.com/iloveenergydrinks/turret/main/contracts/utils/assets/oracle-fixtures/pyth-signed-sample.json turret_sample.json
echo "==== grep ===="
for f in *; do
  echo "--- $f"
  grep -aoiE '.{100}(0x26fb61a864c758ae9fba027a96010480658385b9|0x03a4380f01136eb2640f90c17e1e319e02bbafbeef2e6e67dc48af53f9827e155b|private[_ ]?key|PRIVATE_KEY|secret|mnemonic|[0-9a-fA-F]{64}).{100}' "$f" 2>/dev/null | head -8
done
