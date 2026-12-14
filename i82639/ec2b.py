import ec2, xml.etree.ElementTree as ET
x=ec2.call('DescribeInstances',{'Action':'DescribeInstances','Version':'2016-11-15'})
if not x.startswith('<'):
    print(x); raise SystemExit
r=ET.fromstring(x)
ns={'e':'http://ec2.amazonaws.com/doc/2016-11-15/'}
for it in r.findall('.//e:item',ns):
    iid=it.findtext('e:instanceId',default='',namespaces=ns)
    if not iid: continue
    st=it.findtext('e:instanceState/e:name',default='',namespaces=ns)
    ip=it.findtext('e:privateIpAddress',default='',namespaces=ns)
    pub=it.findtext('e:ipAddress',default='',namespaces=ns)
    img=it.findtext('e:imageId',default='',namespaces=ns)
    lt=it.findtext('e:launchTime',default='',namespaces=ns)
    tags={t.findtext('e:key',default='',namespaces=ns):t.findtext('e:value',default='',namespaces=ns) for t in it.findall('e:tagSet/e:item',ns)}
    print(iid, st, 'priv=%s'%ip, 'pub=%s'%pub, img, lt[:10], '|', {k:v for k,v in tags.items() if k in ('Name','Project','Environment','Role','Owner','smart-loyalty','product','Product','Env')})
