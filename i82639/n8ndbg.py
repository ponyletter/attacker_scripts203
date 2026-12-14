import sys,json
sys.path.insert(0,'/root/i82639')
import importlib.util
spec=importlib.util.spec_from_file_location('nr','/root/i82639/n8nrun.py')
nr=importlib.util.module_from_spec(spec)
# avoid running main
src=open('/root/i82639/n8nrun.py').read().split("if __name__")[0]
exec(src, nr.__dict__)
print('--- workflows')
print(nr.req('GET','/workflows?limit=5')[1][:800])
print('--- executions')
print(nr.req('GET','/executions?limit=2&includeData=true')[1][:2500])
