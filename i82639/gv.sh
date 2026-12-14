cd /root/i82639/vol
echo "== mobile list dbs =="
tar tzf mobile_pg.tgz | grep -E 'base/|global/' | head -5
mkdir -p ex && tar xzf mobile_pg.tgz -C ex
echo "== sizes =="; du -sh ex/*
echo "== EOA/Safe =="
for p in 7ab129978091dee65a319c5fc728818d73221999 0e8c0470 5215b4ee 5fdd50b7 72106db8 4c4910dc 11a69161 bc954fb5 155d0b27 e913cc7a 32a08f74; do c=$(grep -aio "$p" ex -r 2>/dev/null | wc -l); [ "$c" != "0" ] && echo "$p=$c"; done
echo "== keywords =="
for pat in mnemonic keystore 'PRIVATE KEY' 'private_key' 'UTC--'; do c=$(grep -aior "$pat" ex 2>/dev/null | wc -l); echo "$pat=$c"; done
