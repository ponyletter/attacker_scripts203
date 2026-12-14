import json
x=json.loads(open("hlp_src_raw.json").read()); s=x["SourceCode"]
if s.startswith("{{"): s=s[1:-1]
j=json.loads(s)
print(j["sources"]["contracts/loyalty/erc20-loyalty/LoyaltyPointSimple.sol"]["content"])
print("=====IERC20Loyalty")
print(j["sources"]["contracts/loyalty/interface/IERC20Loyalty.sol"]["content"])
