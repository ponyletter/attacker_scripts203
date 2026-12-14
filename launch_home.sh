U="4c5f9a2c50b509c8a2ef"; P="ef23b2d0aff0fe26"; S="s89940h"
PROXY="http://${U}__cr.us;sessid-${S}:${P}@gw.dataimpulse.com:823"
PROF=/root/igs_home_$(date +%s); mkdir -p "$PROF"; echo "$PROF" > /root/igs_home_prof.txt
echo "PROXY=$PROXY"
echo "== egress via proxy =="; curl -s --max-time 20 -x "$PROXY" https://api.ipify.org; echo
(Xvfb :177 -screen 0 1366x900x24 -ac -nolisten tcp >/tmp/xvfb177.log 2>&1 &)
sleep 3; export DISPLAY=:177
pgrep -a Xvfb | grep ':177'
echo "== launch chrome =="
(nohup /opt/google/chrome/chrome --no-sandbox --disable-dev-shm-usage --no-first-run --no-default-browser-check --disable-blink-features=AutomationControlled --window-size=1366,900 --lang=en-US --user-data-dir="$PROF" --enable-unsafe-swiftshader --proxy-server="$PROXY" --remote-debugging-port=9232 --remote-debugging-address=127.0.0.1 --remote-allow-origins=* about:blank >/tmp/chrome177.log 2>&1 &)
sleep 10
echo "== listen 9232 =="; ss -ltnp 2>/dev/null | grep 9232
echo "== version =="; curl -s --max-time 8 http://127.0.0.1:9232/json/version | head -c 200; echo
echo "== xvfb log =="; tail -3 /tmp/xvfb177.log
