import socket, ssl, sys
def send(ip, host, data, tls=True, sni=None, tmo=8):
    try:
        s=socket.create_connection((ip,443 if tls else 80),timeout=tmo)
        if tls:
            ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
            s=ctx.wrap_socket(s,server_hostname=sni or host)
        s.sendall(data)
        s.settimeout(tmo)
        out=b''
        try:
            while len(out)<4000:
                b=s.recv(4000)
                if not b: break
                out+=b
        except Exception: pass
        s.close()
        return out
    except Exception as e:
        return ('ERR '+repr(e)).encode()
cases={
 'badCL': b"GET / HTTP/1.1\r\nHost: HOST\r\nContent-Length: abc\r\n\r\n",
 'noHost': b"GET / HTTP/1.1\r\n\r\n",
 'badTE': b"GET / HTTP/1.1\r\nHost: HOST\r\nTransfer-Encoding: xyz\r\n\r\n",
 'dupCL': b"POST /version HTTP/1.1\r\nHost: HOST\r\nContent-Length: 0\r\nContent-Length: 5\r\n\r\nabcde",
 'clte': b"POST /version HTTP/1.1\r\nHost: HOST\r\nContent-Length: 6\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\nG",
 'http10': b"GET / HTTP/1.0\r\n\r\n",
 'TEchunkedSpace': b"GET / HTTP/1.1\r\nHost: HOST\r\nTransfer-Encoding: chunked \r\n\r\n",
 'longhdr': b"GET / HTTP/1.1\r\nHost: HOST\r\nX-A: "+b"A"*9000+b"\r\n\r\n",
}
ip=sys.argv[1]; host=sys.argv[2]; tls=sys.argv[3]!='plain'
for k,v in cases.items():
    r=send(ip, host, v.replace(b'HOST',host.encode()), tls=tls, sni=host)
    print('---',k)
    print(r[:500].decode('latin1').replace('\r','\\r'))
