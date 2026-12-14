cd /root/i82639/sql
echo "== head demo.sql =="; head -c 600 demo.sql; echo
echo "== tables demo =="; grep -aoiE 'CREATE TABLE [^ (]+' demo.sql | head -60
echo "== tables staging =="; grep -aoiE 'CREATE TABLE [^ (]+' staging.sql | head -60
