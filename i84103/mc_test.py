import json,urllib.request
U="https://api.avax.network/ext/bc/C/rpc"
try:
    from Crypto.Hash import keccak
    def kk(b):
        h=keccak.new(digest_bits=256); h.update(b); return h.digest()
    print("agg3",kk(b"aggregate3((address,bool,bytes)[])")[:4].hex())
    print("getEth",kk(b"getEthBalance(address)")[:4].hex())
except Exception as e: print("nokeccak",e)
