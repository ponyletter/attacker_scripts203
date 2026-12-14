echo "== eg"
curl -s -m 12 https://ifconfig.me; echo
echo "== keys"
ls -la /root/.ssh 2>/dev/null | head
echo "== tcp"
timeout 6 bash -c 'echo > /dev/tcp/172.30.1.12/22' && echo GIT_22_OK || echo GIT_22_NO
echo "== s3test"
cd /root && python3 /root/ls3.py 2>&1 | head -4
