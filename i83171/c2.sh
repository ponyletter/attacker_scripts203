echo "== ssh git02"
timeout 20 ssh -i /root/.ssh/id_rsa -o BatchMode=yes -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@172.30.1.12 'hostname; id' 2>&1 | tail -3
echo "== find repo"
timeout 25 ssh -i /root/.ssh/id_rsa -o BatchMode=yes -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@172.30.1.12 'ls -d /var/opt/gitlab/git-data/repositories/@hashed/*/*/*smart* 2>/dev/null | head; find /var/opt/gitlab/git-data/repositories -maxdepth 6 -type d -name "loyalty-be.git" 2>/dev/null | head' 2>&1 | tail -6
