#!/bin/bash
set -e
REPO=/root/k77483/krepo2
docker rm -f k77483 2>/dev/null || true
mkdir -p "$REPO"
chown -R 1000:1000 "$REPO"
if [ ! -f "$REPO/config" ]; then
  docker run --rm -v "$REPO":/data/ipfs ipfs/kubo:v0.43.0 init > /root/k77483/init2.log 2>&1 || { tail -20 /root/k77483/init2.log; exit 1; }
fi
ls -la "$REPO" | head
python3 - <<'PY'
import json
p='/root/k77483/krepo2/config'
d=json.load(open(p))
d['Addresses']['Swarm']=['/ip4/0.0.0.0/tcp/5004']
d['Addresses']['API']='/ip4/127.0.0.1/tcp/5002'
d['Addresses']['Gateway']='/ip4/127.0.0.1/tcp/8082'
d['Addresses']['NoAnnounce']=[]
d['Swarm']['Transports']['Network']={'TCP':True,'Websocket':False,'QUIC':False,'WebTransport':False,'Relay':False}
d['Experimental']['Libp2pStreamMounting']=True
d['Experimental']['P2pHttpProxy']=True
d['Bootstrap']=[]
try: d['Peering']['Peers']=[]
except Exception: pass
d['Routing']['Type']='none'
try: d['Discovery']['MDNS']['Enabled']=False
except Exception: pass
try: d['AutoNAT']['ServiceMode']='disabled'
except Exception: pass
try: d['Swarm']['EnableRelayHop']=False
except Exception: pass
if 'AutoTLS' in d: d['AutoTLS']['Enabled']=False
json.dump(d,open(p,'w'),indent=2)
print('configured ok')
PY
chown -R 1000:1000 "$REPO"
docker run -d --name k77483 --network host -v "$REPO":/data/ipfs ipfs/kubo:v0.43.0 daemon --routing=none --migrate=true > /root/k77483/run.log 2>&1
sleep 6
echo "=== LOG ==="
docker logs k77483 2>&1 | tail -25
echo "=== ID ==="
docker exec k77483 ipfs id -f '<id>' 2>&1
echo "=== LISTEN ==="
ss -lnt | grep -E ':(5004|5002) ' || echo none
