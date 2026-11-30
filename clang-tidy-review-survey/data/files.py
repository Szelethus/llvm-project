import json, subprocess, re
from concurrent.futures import ThreadPoolExecutor
ps=json.load(open('raw/all.json'))
def chk(p):
    r=subprocess.run(['gh','api',f"repos/llvm/llvm-project/pulls/{p['number']}/files",'--paginate','--jq','.[]|[.status,.filename]|@tsv'],capture_output=True,text=True)
    if r.returncode: return p['number'],None
    new=[l.split('\t')[1] for l in r.stdout.splitlines() if l.startswith('added\t') and re.match(r'clang-tools-extra/docs/clang-tidy/checks/[\w-]+/[\w-]+\.rst$',l.split('\t')[1])]
    return p['number'],new
with ThreadPoolExecutor(8) as ex: res=dict(ex.map(chk,ps))
json.dump(res,open('raw/files.json','w'))
print(sum(1 for v in res.values() if v), sum(1 for v in res.values() if v is None))
