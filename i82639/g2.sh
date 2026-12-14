cd /root/i82639/sql
for p in 7ab129978091dee65a319c5fc728818d73221999 0e8c04708 5215b4ee 5fdd50b7 72106db8 4c4910dc 11a69161 bc954fb5 155d0b27 e913cc7a 32a08f74; do
 c=$(grep -aio "$p" demo.sql staging.sql blog.sql golang.dump 2>/dev/null | wc -l); echo "$p=$c";
done
echo "-- patterns --"
for pat in 'mnemonic' 'keystore' 'PRIVATE KEY' 'private_key' 'UTC--' 'seed phrase'; do
 c=$(grep -aio "$pat" demo.sql staging.sql blog.sql 2>/dev/null | wc -l); echo "$pat=$c";
done
