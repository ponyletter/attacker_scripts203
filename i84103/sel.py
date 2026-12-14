from Crypto.Hash import keccak
def k(b):
    h=keccak.new(digest_bits=256);h.update(b);return h.hexdigest()
for s in [b"aggregate3((address,bool,bytes)[])",b"getEthBalance(address)",b"balanceOf(address)",b"aggregate((address,bytes)[])",b"tryAggregate(bool,(address,bytes)[])"]:
    print(s.decode(),k(s)[:8])
