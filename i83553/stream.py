import sys; sys.path.insert(0,'/root/i83553')
import aws
b=sys.argv[1]; k=sys.argv[2]; rng=sys.argv[3] if len(sys.argv)>3 else None
r=aws.req('GET',b,k,rng=rng)
st=getattr(r,'status',getattr(r,'code',0))
if st!=200:
    sys.stderr.write('STATUS %s\n'%st)
    try: sys.stderr.write(r.read()[:300].decode('utf-8','replace'))
    except: pass
    sys.exit(1)
tot=0
while True:
    c=r.read(1048576)
    if not c: break
    sys.stdout.buffer.write(c); tot+=len(c)
sys.stderr.write('BYTES %d\n'%tot)
