cd /root/i82639/vol
mkdir -p exl && tar xzf legacy_pg.tgz -C exl
LC_ALL=C strings -n 6 exl 2>/dev/null > leg_str.txt
echo "sizes:"; wc -c leg_str.txt; du -sh exl
for p in 7ab129978091dee65a319c5fc728818d73221999 0e8c0470 5215b4ee 5fdd50b7 72106db8 4c4910dc 11a69161 bc954fb5 155d0b27 e913cc7a 32a08f74; do c=$(grep -aoi "$p" leg_str.txt | wc -l); [ "$c" != "0" ] && echo "HIT $p=$c"; done
echo "gethFilename=$(grep -ac gethFilename leg_str.txt) passcode=$(grep -ac passcode_hash leg_str.txt) mnemonic=$(grep -aci mnemonic leg_str.txt) privkey=$(grep -aci 'PRIVATE KEY' leg_str.txt)"
