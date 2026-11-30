#!/usr/bin/env python3
"""Score severity per cluster. Usage: python3 score.py  (reads clusters.json, ../raw, ../reviewers.json; writes scores.json)"""
import json, re, os, math, statistics, datetime
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H)
W = dict(outcome=0.30, wording=0.30, persistence=0.15, reviewer=0.10, review_state=0.10, frequency=0.05)
TAGS = dict(high=62, medium=45)  # score >= high -> High, >= medium -> Medium, else Low
MECH_PENALTY = 0.6; MECH_ESCAPE = 0.35
# clusters about cheap/mechanical fixes (formatting, ordering, style, hygiene)
MECHANICAL = {"g-12","g-36","g-42","g-43","g-47","g-48","g-49","g-50","g-51","g-52","g-53","g-54","g-56","g-57","g-58","g-59","g-60","g-33","g-35","g-45","g-23"}

STRONG = re.compile(r"\b(must|i'?m against|i am against|not acceptable|unacceptable|blocking|blocker|should not be merged|shouldn'?t be merged|needs? (an )?rfc|requires? (an )?rfc|do(es)? not belong|doesn'?t belong|won'?t (accept|merge)|will not (accept|merge)|reject|unacceptable|never|not allowed|absolutely|no way|wrong|incorrect|breaks?|false positives?|miscompil|crash)", re.I)
MEDIUM = re.compile(r"\b(should|need(s)? to|has to|have to|please|required|why|cannot|can'?t|don'?t|do not|not (a )?good|problem|issue|bug|doesn'?t (compile|work))", re.I)
WEAK = re.compile(r"\b(nit|nitpick|optional|consider|maybe|perhaps|minor|could|might|up to you|if you want|style|prefer|personally|fwiw|just a thought)", re.I)
REJECT = re.compile(r"(close (this|the) (pr|pull)|closing|abandon|stale|not a good fit|better (suited|fit)|belongs? (in|to)|move (it|this|the check) (to|into)|(static analyzer|clang-?sa|clang analyzer|compiler warning|-W[a-z-]+)|rfc|discourse|already (exists?|covered|have)|duplicate|too (noisy|many false)|not (worth|useful)|against (adding|this|having)|don'?t think .{0,40}(clang-tidy|belong|worth)|redesign|rewrite|from scratch|start over)", re.I)

def load():
    clusters = json.load(open(f"{H}/clusters.json"))
    rev = {r["login"]: r for r in json.load(open(f"{R}/reviewers.json"))["reviewers"]}
    raw = {}
    for f in os.listdir(f"{R}/raw"):
        if f.startswith("pr-"):
            d = json.load(open(f"{R}/raw/{f}")); raw[d["pr"]["number"]] = d
    return clusters, rev, raw

def index(raw):
    idx = {}
    for n, d in raw.items():
        rv = {r["id"]: r for r in d["reviews"]}
        for r in d["reviews"]:
            idx[r["html_url"]] = (n, r["body"] or "", r["state"], r["user"]["login"], r["submitted_at"])
        for c in d["review_comments"]:
            st = rv.get(c.get("pull_request_review_id"), {}).get("state", "COMMENTED")
            idx[c["html_url"]] = (n, c["body"] or "", st, c["user"]["login"], c["created_at"])
        for c in d["issue_comments"]:
            idx[c["html_url"]] = (n, c["body"] or "", "COMMENTED", c["user"]["login"], c["created_at"])
    return idx

def wording(body):
    b = re.sub(r"```.*?```", " ", body, flags=re.S)
    if re.match(r"\s*(nit|nitpick)\b", b, re.I): return 0.05
    if STRONG.search(b): return 1.0
    w = bool(WEAK.search(b))
    if MEDIUM.search(b): return 0.4 if w else 0.55
    return 0.15 if w else 0.3

def outcome(prinfo, body):
    st = prinfo["state"]; rej = bool(REJECT.search(body))
    if st == "closed-unmerged": return 1.0 if rej else 0.6
    if st == "open":
        try:
            age = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(prinfo["createdAt"].replace("Z", "+00:00"))).days
        except Exception: age = 0
        stalled = age > 365
        return (0.7 if rej else 0.4) if stalled else (0.3 if rej else 0.0)
    return 0.2 if rej else 0.0  # merged: concern was resolved before landing

def sat(x, k): return 1 - math.exp(-x / k)

def main():
    clusters, rev, raw = load(); idx = index(raw)
    out = []; miss = 0
    for c in clusters:
        rs = []; prs = {}; revs = set(); perpr = {}
        for ref in c["refs"]:
            hit = idx.get(ref["url"])
            if not hit:
                miss += 1; continue
            n, body, state, login, ts = hit
            pi = raw[n]["pr"]
            wd = wording(body); oc = outcome(pi, body)
            reg = 1.0 if rev.get(login, {}).get("regular") else 0.4
            rst = 1.0 if state == "CHANGES_REQUESTED" else (0.5 if state == "APPROVED" else 0.4)
            ref_score = (W["outcome"]*oc + W["wording"]*wd + W["reviewer"]*reg + W["review_state"]*rst) / (W["outcome"]+W["wording"]+W["reviewer"]+W["review_state"])
            rs.append(dict(url=ref["url"], pr=n, reviewer=login, pr_state=pi["state"], review_state=state, wording=wd, outcome=oc, regular=reg == 1.0, score=round(ref_score, 3)))
            prs[n] = pi["state"]; revs.add(login); perpr.setdefault(n, []).append(login)
        if not rs:
            out.append(dict(id=c["id"], title=c["title"], group=c["group"], score=0, tag="Low", signals={})); continue
        sc = sorted((r["score"] for r in rs), reverse=True)
        k = max(3, math.ceil(0.2*len(sc)))
        severity = statistics.mean(sc[:k])  # strength of the strongest evidence, not the average nit
        top = sorted(rs, key=lambda r: -r["score"])
        strong_share = sum(1 for r in rs if r["wording"] >= 1.0 or r["outcome"] >= 1.0) / len(rs)
        n_unm = sum(1 for s in prs.values() if s == "closed-unmerged")
        n_cr = sum(1 for r in rs if r["review_state"] == "CHANGES_REQUESTED")
        repeat_prs = sum(1 for v in perpr.values() if len(v) >= 3)
        persistence = (0.4*sat(len(prs), 20) + 0.3*sat(len(revs), 6) + 0.3*sat(repeat_prs, 8))
        frequency = sat(len(rs), 150)
        reviewer = statistics.mean(r["regular"] for r in rs)
        outc = statistics.mean(r["outcome"] for r in rs[:])
        wd = statistics.mean(r["wording"] for r in rs)
        # final: ref-level severity (outcome, wording, reviewer, state) + cluster-level persistence/frequency
        base = 0.80*severity + 0.15*persistence + 0.05*frequency
        score = base * 100
        mech = c["id"] in MECHANICAL
        penalised = False
        if mech and strong_share < MECH_ESCAPE:
            score *= MECH_PENALTY; penalised = True
        out.append(dict(id=c["id"], title=c["title"], group=c["group"], score=round(score, 1), tag=None,
            mechanical=mech, mechanical_penalty_applied=penalised,
            signals=dict(refs_scored=len(rs), prs=len(prs), reviewers=len(revs), closed_unmerged_prs=n_unm,
                strong_share=round(strong_share, 3), changes_requested_refs=n_cr, regular_share=round(reviewer, 3),
                mean_wording=round(wd, 3), mean_outcome=round(outc, 3), top_ref_severity=round(severity, 3),
                persistence=round(persistence, 3), frequency=round(frequency, 3), repeat_prs_3plus_comments=repeat_prs),
            top_refs=top[:3]))
    for o in out:
        o["tag"] = "High" if o["score"] >= TAGS["high"] else "Medium" if o["score"] >= TAGS["medium"] else "Low"
    groups = {}
    for o in out: groups.setdefault(o["group"], []).append(o)
    gs = []
    for g, items in groups.items():
        s = sorted((i["score"] for i in items), reverse=True)
        gscore = 0.6*s[0] + 0.4*statistics.mean(s)
        gs.append(dict(group=g, score=round(gscore, 1), max_cluster=s[0], mean_cluster=round(statistics.mean(s), 1),
            tag="High" if gscore >= TAGS["high"] else "Medium" if gscore >= TAGS["medium"] else "Low", clusters=len(items)))
    gs.sort(key=lambda x: -x["score"])
    out.sort(key=lambda x: -x["score"])
    method = dict(
        ranking="By how severe reviewers found the issue, not by frequency.",
        ref_level_weights={k: W[k] for k in ("outcome", "wording", "reviewer", "review_state")},
        cluster_level="final = 100*(0.80*top_ref_severity + 0.15*persistence + 0.05*frequency); top_ref_severity = mean of the strongest max(3, 20%) cited comments (normalised ref-level weights above).",
        persistence_weights="0.4*sat(distinct PRs,20)+0.3*sat(distinct reviewers,6)+0.3*sat(PRs with >=3 cited comments,8), sat(x,k)=1-exp(-x/k)",
        frequency="sat(cited comments,150); weight 0.05 (secondary)",
        outcome="closed-unmerged PR 0.6, 1.0 if comment has rejection/redesign/move-tool/duplicate language; open PR older than 1 year 0.4 (0.7 with rejection language), young open 0 (0.3); merged 0 (0.2 with rejection language)",
        wording="strong (must, I'm against, needs RFC, blocking, wrong, false positive...) 1.0; medium (should, please, needs to) 0.55; neutral 0.3; weak (consider, optional, maybe) lowers it; leading 'nit' 0.05. Code blocks are ignored.",
        reviewer="regular clang-tidy reviewer (reviewers.json) 1.0, others 0.4",
        review_state="CHANGES_REQUESTED 1.0 (moderate weight 0.10 only), APPROVED 0.5, COMMENTED/other 0.4 so COMMENTED never reads as 'low severity' by itself",
        mechanical_rule=f"Clusters in `mechanical_clusters` get x{MECH_PENALTY} unless >= {MECH_ESCAPE:.0%} of cited comments show strong wording or rejection outcome.",
        mechanical_clusters=sorted(MECHANICAL), tag_thresholds=TAGS,
        group_score="0.6*max cluster score + 0.4*mean cluster score", unmatched_ref_urls=miss)
    json.dump(dict(method=method, groups=gs, clusters=out), open(f"{H}/scores.json", "w"), indent=1)
    from collections import Counter
    print(Counter(o["tag"] for o in out), "unmatched", miss)
    for o in out: print(o["id"], o["score"], o["tag"], o["title"][:60])
if __name__ == "__main__": main()
