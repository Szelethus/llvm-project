import json,subprocess,time,os
def gh(path):
    for i in range(6):
        r=subprocess.run(["gh","api",path,"--paginate","--slurp"],capture_output=True,text=True)
        if r.returncode==0:
            d=json.loads(r.stdout)
            if path.endswith(tuple("0123456789")) : return d[0]
            return [x for p in d for x in (p if isinstance(p,list) else [p])]
        time.sleep(15*(i+1))
    raise RuntimeError(path+r.stderr)
def valid(f):
    try: json.load(open(f));return True
    except Exception: return False
man=[];fail=[]
for e in json.load(open("shards/shard-3.json")):
    n=e["number"];f=f"raw/pr-{n}.json"
    try:
        if not valid(f):
            p=gh(f"repos/llvm/llvm-project/pulls/{n}")
            st="open" if p["state"]=="open" else ("merged" if p.get("merged_at") else "closed-unmerged")
            d={"pr":{"number":n,"title":p["title"],"author":p["user"]["login"],"state":st,"html_url":p["html_url"],"createdAt":p["created_at"],"mergedAt":p.get("merged_at"),"closedAt":p.get("closed_at"),"labels":[l["name"] for l in p["labels"]]},
             "reviews":gh(f"repos/llvm/llvm-project/pulls/{n}/reviews"),
             "review_comments":gh(f"repos/llvm/llvm-project/pulls/{n}/comments"),
             "issue_comments":gh(f"repos/llvm/llvm-project/issues/{n}/comments")}
            json.dump(d,open(f,"w"))
        d=json.load(open(f))
        man.append({"number":n,"title":d["pr"]["title"],"author":d["pr"]["author"],"state":d["pr"]["state"],"url":d["pr"]["html_url"],"reviews_count":len(d["reviews"]),"review_comments_count":len(d["review_comments"]),"issue_comments_count":len(d["issue_comments"])})
    except Exception as x: fail.append((n,str(x)[:200]))
json.dump(man,open("parts/manifest-3.json","w"),indent=1)
print(len(man),"ok; failures:",fail,"; comments:",sum(m["reviews_count"]+m["review_comments_count"]+m["issue_comments_count"] for m in man))
