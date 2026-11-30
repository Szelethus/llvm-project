import json,subprocess,time,os,sys
B='/home/kristof.umann/Documents/codechecker/.agents/tasks/clang-tidy-review-survey'
def gh(args):
    for i in range(6):
        r=subprocess.run(['gh']+args,capture_output=True,text=True)
        if r.returncode==0: return r.stdout
        if 'rate limit' in r.stderr.lower() or '403' in r.stderr or '502' in r.stderr or '503' in r.stderr: time.sleep(30*(i+1))
        else: time.sleep(3)
    raise Exception(r.stderr)
def pages(path):
    out=gh(['api',path,'--paginate','--slurp'])
    return [x for p in json.loads(out) for x in (p if isinstance(p,list) else [p])]
def ok(f):
    try: json.load(open(f)); return True
    except Exception: return False
man=[];fails=[];tot=0
for s in json.load(open(f'{B}/shards/shard-2.json')):
    n=s['number'];f=f'{B}/raw/pr-{n}.json'
    try:
        if not ok(f):
            p=json.loads(gh(['api',f'repos/llvm/llvm-project/pulls/{n}']))
            st='merged' if p.get('merged_at') else ('open' if p['state']=='open' else 'closed-unmerged')
            meta=dict(number=n,title=p['title'],author=p['user']['login'],state=st,html_url=p['html_url'],createdAt=p['created_at'],mergedAt=p.get('merged_at'),closedAt=p.get('closed_at'),labels=[l['name'] for l in p['labels']])
            d=dict(pr=meta,reviews=pages(f'repos/llvm/llvm-project/pulls/{n}/reviews'),review_comments=pages(f'repos/llvm/llvm-project/pulls/{n}/comments'),issue_comments=pages(f'repos/llvm/llvm-project/issues/{n}/comments'))
            json.dump(d,open(f,'w'))
        d=json.load(open(f));m=d['pr']
        c=[len(d['reviews']),len(d['review_comments']),len(d['issue_comments'])];tot+=sum(c)
        man.append(dict(number=n,title=m['title'],author=m['author'],state=m['state'],url=m['html_url'],reviews_count=c[0],review_comments_count=c[1],issue_comments_count=c[2]))
    except Exception as e: fails.append((n,str(e)[:200]))
json.dump(man,open(f'{B}/parts/manifest-2.json','w'),indent=1)
print(len(man),'fetched; fails',fails,'total',tot)
