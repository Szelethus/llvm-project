import subprocess, json, os, time, sys
from concurrent.futures import ThreadPoolExecutor
B='/home/kristof.umann/Documents/codechecker/.agents/tasks/clang-tidy-review-survey'
shard=json.load(open(B+'/shards/shard-1.json'))
def gh(path):
    for a in range(6):
        r=subprocess.run(['gh','api',path,'--paginate','--slurp'],capture_output=True,text=True)
        if r.returncode==0:
            d=json.loads(r.stdout)
            if d and isinstance(d[0],list): d=[x for p in d for x in p]
            return d
        e=r.stderr.lower()
        time.sleep(60 if 'rate limit' in e else 3*(a+1))
    raise RuntimeError(path+r.stderr[:200])
def slim(c):
    return c
def one(s):
    n=s['number']; f=f'{B}/raw/pr-{n}.json'
    try:
        json.load(open(f)); return n,None
    except Exception: pass
    try:
        m=gh(f'repos/llvm/llvm-project/pulls/{n}')
        # gh --slurp on object yields [obj]
        m=m[0] if isinstance(m,list) else m
        state='open' if m['state']=='open' else ('merged' if m.get('merged_at') else 'closed-unmerged')
        pr={'number':n,'title':m['title'],'author':m['user']['login'],'state':state,'html_url':m['html_url'],
            'createdAt':m['created_at'],'mergedAt':m.get('merged_at'),'closedAt':m.get('closed_at'),'labels':[l['name'] for l in m['labels']]}
        out={'pr':pr,'reviews':gh(f'repos/llvm/llvm-project/pulls/{n}/reviews'),
             'review_comments':gh(f'repos/llvm/llvm-project/pulls/{n}/comments'),
             'issue_comments':gh(f'repos/llvm/llvm-project/issues/{n}/comments')}
        json.dump(out,open(f+'.tmp','w')); os.replace(f+'.tmp',f)
        return n,None
    except Exception as e: return n,str(e)
with ThreadPoolExecutor(4) as ex: res=list(ex.map(one,shard))
fails=[(n,e) for n,e in res if e]
man=[];tot=0
for s in shard:
    try: d=json.load(open(f"{B}/raw/pr-{s['number']}.json"))
    except Exception: continue
    p=d['pr'];c=(len(d['reviews']),len(d['review_comments']),len(d['issue_comments']));tot+=sum(c)
    man.append(dict(number=p['number'],title=p['title'],author=p['author'],state=p['state'],url=p['html_url'],reviews_count=c[0],review_comments_count=c[1],issue_comments_count=c[2]))
json.dump(man,open(B+'/parts/manifest-1.json','w'),indent=1)
print('fetched',len(man),'of',len(shard),'fails',fails,'total',tot)
