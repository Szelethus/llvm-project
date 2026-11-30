import subprocess, json, time, os, sys
B='.'
def gh(args):
    for i in range(6):
        r=subprocess.run(['gh']+args,capture_output=True,text=True)
        if r.returncode==0: return r.stdout
        if 'rate limit' in r.stderr.lower() or '403' in r.stderr or '429' in r.stderr: time.sleep(60*(i+1))
        else: time.sleep(3)
    raise RuntimeError(r.stderr[:200])
def pages(path):
    out=gh(['api',path,'--paginate','--slurp'])
    return [x for p in json.loads(out) for x in p]
def valid(p):
    try: json.load(open(p)); return True
    except Exception: return False
def keep(c,extra):
    d={k:c.get(k) for k in ['id','html_url','body','created_at','updated_at','in_reply_to_id','path','line','original_line','start_line','side','commit_id','pull_request_review_id','author_association']+extra if k in c}
    d['user']={'login':(c.get('user') or {}).get('login')}
    return d
shard=json.load(open('shards/shard-5.json'))
manifest=[];fails=[];tot=0
for s in shard:
    n=s['number'];f=f'raw/pr-{n}.json'
    try:
        if not valid(f):
            m=json.loads(gh(['api',f'repos/llvm/llvm-project/pulls/{n}']))
            st='merged' if m.get('merged_at') else ('open' if m['state']=='open' else 'closed-unmerged')
            pr={'number':n,'title':m['title'],'author':m['user']['login'],'state':st,'html_url':m['html_url'],'createdAt':m['created_at'],'mergedAt':m['merged_at'],'closedAt':m['closed_at'],'labels':[l['name'] for l in m['labels']]}
            rv=[keep(c,['state','submitted_at']) for c in pages(f'repos/llvm/llvm-project/pulls/{n}/reviews')]
            rc=[keep(c,[]) for c in pages(f'repos/llvm/llvm-project/pulls/{n}/comments')]
            ic=[keep(c,[]) for c in pages(f'repos/llvm/llvm-project/issues/{n}/comments')]
            json.dump({'pr':pr,'reviews':rv,'review_comments':rc,'issue_comments':ic},open(f,'w'))
        d=json.load(open(f))
        p=d['pr']
        manifest.append({'number':n,'title':p['title'],'author':p['author'],'state':p['state'],'url':p['html_url'],'reviews_count':len(d['reviews']),'review_comments_count':len(d['review_comments']),'issue_comments_count':len(d['issue_comments'])})
        tot+=len(d['reviews'])+len(d['review_comments'])+len(d['issue_comments'])
    except Exception as e:
        fails.append((n,str(e))); print('FAIL',n,e,flush=True)
json.dump(manifest,open('parts/manifest-5.json','w'),indent=1)
print(len(manifest),'fetched',len(fails),'fails',tot,'total',fails)
