import subprocess, json, datetime, sys
Q='''query($q:String!,$c:String){search(query:$q,type:ISSUE,first:100,after:$c){issueCount pageInfo{hasNextPage endCursor}
nodes{... on PullRequest{number title url createdAt state merged author{login} comments{totalCount} reviews{totalCount} reviewThreads{totalCount}}}}}'''
def run(q):
    out=[];c=None
    while True:
        args=['gh','api','graphql','-f','query='+Q,'-f','q='+q]
        if c: args+=['-f','c='+c]
        r=subprocess.run(args,capture_output=True,text=True)
        if r.returncode: print(r.stderr,file=sys.stderr); break
        s=json.loads(r.stdout)['data']['search']
        out+=[n for n in s['nodes'] if n]
        if not s['pageInfo']['hasNextPage']: break
        c=s['pageInfo']['endCursor']
    return out
allp={}
d=datetime.date(2018,1,1)
end=datetime.date(2026,12,31)
while d<end:
    n=(d.replace(day=1)+datetime.timedelta(days=32)).replace(day=1)
    rng=f"{d}..{n-datetime.timedelta(days=1)}"
    for q in [f"repo:llvm/llvm-project is:pr label:clang-tidy created:{rng}",
              f"repo:llvm/llvm-project is:pr in:title clang-tidy created:{rng}"]:
        for p in run(q): allp[p['number']]=p
    print(rng,len(allp),flush=True)
    d=n
json.dump(list(allp.values()),open('raw/all.json','w'))
