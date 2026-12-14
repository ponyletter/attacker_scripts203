import json
src=open("hlp_src_raw.json").read(); x=json.loads(src); s=x["SourceCode"]
if s.startswith("{{"): s=s[1:-1]
j=json.loads(s)
for k,v in j["sources"].items(): print(k,len(v["content"]))
