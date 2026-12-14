cd /root/i83171/lb && echo "== crypto.go"; cat internal/util/crypto.go; echo "== usages"; grep -rIn -E 'util\.(Encrypt|Decrypt)\(' --include='*.go' . | grep -v vendor/ | head -20
