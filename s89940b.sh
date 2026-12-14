U="4c5f9a2c50b509c8a2ef"; P="ef23b2d0aff0fe26"
echo "=== A: __cr.us;sessid-ABCD ==="
for i in 1 2; do curl -s --max-time 20 -x "http://${U}__cr.us;sessid-ABCD:${P}@gw.dataimpulse.com:823" https://api.ipify.org; echo; done
echo "=== B: _session-ABCD ==="
for i in 1 2; do curl -s --max-time 20 -x "http://${U}_session-ABCD:${P}@gw.dataimpulse.com:823" https://api.ipify.org; echo; done
echo "=== C: __cr.us;sid-ABCD ==="
for i in 1 2; do curl -s --max-time 20 -x "http://${U}__cr.us;sid-ABCD:${P}@gw.dataimpulse.com:823" https://api.ipify.org; echo; done
