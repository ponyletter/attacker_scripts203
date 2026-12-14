exec(open('/root/i83171/desc2.py').read().split('regs=')[0])
import xml.etree.ElementTree as ET
sc,t=call('DescribeRegions','ec2.ap-southeast-1.amazonaws.com','2016-11-15','ec2','ap-southeast-1')
print('DescribeRegions',sc)
regions=re.findall(r'<regionName>([^<]+)</regionName>',t)
print('regions',len(regions))
ns='{http://ec2.amazonaws.com/doc/2016-11-15/}'
for reg in regions:
    sc,t=call('DescribeInstances','ec2.%s.amazonaws.com'%reg,'2016-11-15','ec2',reg)
    if sc!=200:
        print('ERR',reg,sc,t[:80].replace('\n',' ')); continue
    root=ET.fromstring(t); n=0
    for res in root.findall(ns+'reservationSet/'+ns+'item'):
        for ins in res.findall(ns+'instancesSet/'+ns+'item'):
            def g(tag):
                e=ins.find(ns+tag); return e.text if e is not None and e.text else ''
            stt=ins.find(ns+'instanceState'); stn=stt.find(ns+'name').text if stt is not None else '?'
            tags=[]
            for tg in ins.findall(ns+'tagSet/'+ns+'item'):
                k=tg.find(ns+'key'); v=tg.find(ns+'value')
                if k is not None: tags.append('%s=%s'%(k.text,v.text if v is not None else ''))
            print('INST',reg,g('instanceId'),stn,'priv='+g('privateIpAddress'),'pub='+g('ipAddress'),'key='+g('keyName'),'img='+g('imageId'),'tags=[%s]'%';'.join(tags))
            n+=1
    if n==0: print('none',reg)
