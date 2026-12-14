U="4c5f9a2c50b509c8a2ef"; P="ef23b2d0aff0fe26"; S="s89940a"
PX="http://${U}__cr.us;sessid-${S}:${P}@gw.dataimpulse.com:823"
echo "== session egress ip =="; curl -s --max-time 20 -x "$PX" https://api.ipify.org; echo
echo "== login page code =="; curl -s -o /root/gc_login.html -w '%{http_code} size=%{size_download}\n' --max-time 30 -x "$PX" https://greencloudvps.com/billing/login
echo "== title/body marker =="; grep -o '<title>[^<]*</title>' /root/gc_login.html; grep -c "error code: 1005" /root/gc_login.html; grep -oi "just a moment\|challenge\|hcaptcha\|login" /root/gc_login.html | sort | uniq -c | head
echo "== reset page code =="; curl -s -o /root/gc_reset.html -w '%{http_code} size=%{size_download}\n' --max-time 30 -x "$PX" https://greencloudvps.com/billing/password/reset
echo "== reset title =="; grep -o '<title>[^<]*</title>' /root/gc_reset.html
