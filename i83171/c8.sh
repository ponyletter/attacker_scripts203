cat > /root/i83171/dl.py <<'PY'
import sys; sys.path.insert(0,'/root/i83171')
import aws
aws.get('smartloyalty-backup','loyalty-sandbox-be-20260608/source/loyalty-be.bundle','/root/i83171/loyalty-be.bundle')
PY
cd /root/i83171 && nohup python3 dl.py > dl.log 2>&1 &
sleep 2; echo started; cat /root/i83171/dl.log
