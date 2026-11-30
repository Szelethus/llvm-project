#!/usr/bin/env python3
"""Builds docs/clang-tidy-pre-submission-checklist.md from outline.md + clusters.json + scores.json."""
import json, re, os
H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(H, "..", "..", "..", ".."))
clusters = {c["id"]: c for c in json.load(open(f"{H}/clusters.json"))}
scores = json.load(open(f"{H}/scores.json"))
cscore = {c["id"]: c["score"] for c in scores["clusters"]}
TH = scores["method"]["tag_thresholds"]
byurl = {}
for c in clusters.values():
    for r in c["refs"]:
        byurl.setdefault(r["url"], r)

# parse outline for item -> cluster ids, urls
items = []; group = None; cur = None
for line in open(f"{H}/outline.md"):
    m = re.match(r"## Group (\d+): (.*?)\s+\(items", line)
    if m: group = m.group(2); continue
    m = re.match(r"### (\d+)\. (.*?)\s+\[([\d.]+); clusters ([^\]]*)\]", line)
    if m:
        cur = dict(group=group, outline_title=m.group(2), cl=[x.strip() for x in m.group(4).split(",")], urls=[]); items.append(cur); continue
    m = re.match(r"- (https://\S+)", line)
    if m and cur is not None: cur["urls"].append(m.group(1))

# hand-written text: (imperative, why)
T = {
1: ("Confirm clang-tidy is the right tool: not a Static Analyzer check, a compiler warning, a sanitizer or clang-format territory.",
    "Matchers cannot cheaply do path-sensitive analysis, and reviewers redirect patterns that a compiler warning, sanitizer or the analyzer already handles. If you port an analyzer idea, say why tidy is the better home."),
2: ("Search issues, open and closed PRs and Discourse for earlier attempts, and address why they stalled.",
    "Maintainers remember earlier attempts and expect you to have read their objections. Reviewers point to a previous attempt or an in-flight PR on the same idea, and ask you to cover its test cases. Repeating a closed idea without answering them costs reviewers time for the same outcome."),
3: ("Justify the check with a real bug, a style-guide rule or a measured benefit, and own its maintenance cost.",
    "Reviewers ask who needs the check. Taste-only rules, noisy declaration-level heuristics and 'no use case' checks get redirected to another module or closed. Checks that cite MISRA or AUTOSAR rules directly are not accepted."),
4: ("Verify that no existing check, option or in-flight PR already covers the pattern.",
    "Reviewers point to existing checks or options within the first comments. Extend the existing check or add an option when behavior differs only slightly."),
5: ("Keep checks generic: do not add checks specific to one third-party library or framework.",
    "Maintainers keep clang-tidy focused on the language and the standard library. In the survey, a library-specific check was closed with the advice that the library should ship its own migration tooling or a plugin."),
6: ("Keep the check to one concern with a tight scope; move extra ideas into follow-up checks.",
    "Reviewers want a clear subset implemented well, with extension ideas split off. Broad scope multiplies false-positive cases that you then have to defend."),
7: ("Run the check on large real codebases (at least LLVM) and post counts and examples in the PR.",
    "Reviewers want evidence of the false-positive rate before reading code. PRs that skipped this had false positives found by reviewers who ran the check themselves."),
8: ("Do not warn or rewrite where semantics differ; walk through tricky language cases and legitimate idioms.",
    "Promotion, narrowing, side effects, overloaded operators and idioms such as buffer-pointer increments change meaning. Reviewers treat a wrong diagnostic as a bug in the check."),
9: ("Prefer false negatives to false positives, avoid noisy heuristics and document the limits.",
    "A quiet check is accepted and extended later; a noisy one is rejected. Write unsupported cases into the docs and tests instead of guessing."),
10: ("Handle unusual layouts, typedefs, aliases, canonical types and inheritance of the target type.",
    "Real code reaches the matched type through aliases, derived classes, unity builds and platform-specific headers. Reviewers probe these cases quickly."),
11: ("Make every fix-it compile and preserve behavior; if you cannot guarantee it, demote it to a note.",
    "Wrong fixes are the most common reason for a request to postpone or drop a check. A conservative first version without fixes is acceptable."),
12: ("Build fix-its from source ranges and lexer utilities, keep edits minimal and handle include insertion with IncludeInserter.",
    "Reviewers reject text reassembly and whole-type rewrites. Multiple small replacements and insertions keep user formatting and survive macros."),
13: ("Decide on purpose whether the check offers a fix-it; if the fix is ambiguous, offer none.",
    "When two valid rewrites exist, clang-tidy cannot guess and users should decide. Keep list.rst and docs consistent with the choice."),
14: ("Strip AI artifacts (generated comments, boilerplate, bot noise) and review all generated output yourself.",
    "Reviewers spot generated code quickly and decline to review it. LLVM policy bans automated review bots that publish without a human in the loop."),
15: ("Disclose AI assistance in the PR description or commit message, including how much was generated.",
    "The LLVM AI tool policy requires labeling substantial tool-generated content. Reviewers ask when they suspect it, and a suspected undisclosed use ended in a closed PR."),
16: ("Be able to explain every line, write the PR description yourself, and keep the patch worth more than its review time.",
    "Reviewers treat unreviewed or fragile prototypes as extractive. Start small and answer questions about the code yourself."),
17: ("Put predicates in matchers, reuse existing matchers and utilities, and never parse source text by hand.",
    "Reviewers point to existing helpers, Transformer rules and AST accessors for what you hand-rolled. String searches for operators or ranges are rejected as brittle."),
18: ("Choose the traversal kind and language guards deliberately, and support C where it applies.",
    "Reviewers ask what the traversal kind changes and why a check is C++-only or limited to a standard. Override isLanguageVersionSupported to match."),
19: ("Handle macros, templates, system headers and implicit code explicitly, and test each.",
    "Template instantiations, macro expansions and implicit nodes are where real code differs from your test file. Use the matchers and traversal that exclude what you do not support."),
20: ("Keep matchers and check() cheap: narrow matchers first, early returns, no redundant conditions.",
    "Checks run on every translation unit. Reviewers flag redundant comparisons, unreachable branches and expensive matchers placed before cheap ones."),
21: ("Cover all relevant AST node kinds and know matcher limits such as else-if nesting and spelled form.",
    "Matchers silently miss some shapes, such as brace-less if or nested else-if. Dropping coverage to avoid a false positive is fine if documented."),
22: ("Follow dataflow framework idioms: match only visited nodes and avoid expensive solver calls.",
    "Dataflow checks have their own conventions for values, origins and flow conditions. Reviewers expert in the framework correct misuse."),
23: ("Place the check in the module that matches its purpose; new modules need an RFC.",
    "Reviewers debate readability vs misc vs modernize and weigh how widely the module is enabled. The policy requires an RFC for new modules, and new llvm-* checks affect the LLVM tree."),
24: ("Name the check precisely after the problem it detects, neither vague nor too narrow.",
    "Names are hard to change later. Reviewers ask for names covering the whole scope, such as ends_with next to starts_with."),
25: ("Create renames and moves with rename_check.py so history, links and old-name aliases stay correct.",
    "Hand-edited renames leave broken doc links and misplaced release-note entries, so reviewers ask for the script and for consensus on the new name first."),
26: ("Add and document aliases (CERT, CppCoreGuidelines, renames) in the right place and direction.",
    "Reviewers expect aliases to be listed in the alias section and in the release notes under the proper heading. Mention the standard rule in the docs."),
27: ("Scaffold with add_new_check.py and verify registrations, CMake and list.rst are consistent and alphabetical.",
    "Hand-written registration produces wrong list.rst entries and unsorted entries, and reviewers infer the script was not used."),
28: ("Add options only when justified, and keep them minimal.",
    "Reviewers resist options for constants or speculative customization. If the difference is small, extend an existing check's option instead."),
29: ("Implement options correctly: read in the constructor, write in storeOptions, initialize every field.",
    "Missing storeOptions entries and uninitialized option fields are common review comments. Reuse the shared option helpers where they exist."),
30: ("Name options clearly with unambiguous boolean semantics and document each with type and default.",
    "Defaults should be the setting with 100% correct results. Reviewers check that docs and code agree and that the :option: roles are used."),
31: ("Test every documented behavior, edge case and variant, including cases that must not warn.",
    "Reviewers read the docs, then look for a test per claim. Missing variants (capture forms, ternaries, macros) are requested again and again."),
32: ("Write RUN lines correctly and test every language standard the check supports.",
    "Windows bots and language modes break tests that rely on defaults. A check that emits fixes needs CHECK-FIXES lines."),
33: ("Add negative tests and mark known gaps with TODO or FIXME comments.",
    "Near-miss code shows the check stays quiet where it should. Documented gaps tell reviewers that the omission is deliberate."),
34: ("Follow lit conventions, reuse shared test headers, and ship tests and docs in the same PR.",
    "Reviewers ask for precise CHECK lines, fix placement and minimal stubs. A single happy-path test does not meet the policy."),
35: ("Write docs that explain the rationale, with accurate formatted examples and limits.",
    "Docs are what users read first. Reviewers ask for the why, correct before/after snippets, a list of the options, and links between complementary checks."),
36: ("Make diagnostics say what is wrong, why and how to fix it.",
    "Third-party tools often show only the warning text. Merge notes into the message where possible so it stands alone."),
37: ("Anchor diagnostics at the right source range and use notes, ranges and entities.",
    "Reviewers ask for the diagnostic at the construct that needs changing, with ranges underlined and notes for context."),
38: ("Add a correctly formatted, alphabetical release note under the right heading.",
    "Duplicates and wrong sections come from bad rebases. Keep the entry to one sentence with no marketing."),
39: ("Follow RST formatting and build the docs locally.",
    "Double backticks, directives and examples are checked by reviewers. Build the docs to catch errors."),
40: ("Use the same first sentence in the docs, release note and header comment.",
    "Reviewers compare the three and ask for them to match."),
41: ("Write short, lowercase diagnostics without a trailing period, consistent with sibling checks.",
    "Reviewers compare with existing diagnostics. Use %select for variants and quote constructs with single quotes."),
42: ("Add the check to list.rst correctly: alphabetical, with the fix-it marker only if fixes exist.",
    "The marker must match the implementation, and a bad rebase often breaks the file. Regenerate it with the script."),
43: ("Keep the PR to one change and split follow-ups into separate PRs.",
    "LLVM policy requires incremental development. Reviewers ask for splits and for extra features after the first merge."),
44: ("Respond to every review comment, re-request review and ping politely.",
    "The CodeReview policy says all comments must be acknowledged, and you press Re-request review after responding. Pick 2-3 reviewers from clang-tools-extra/Maintainers.md; they are volunteers, so ping once a week at most. After a quick approval on a non-trivial patch, expect to wait about 24 hours before landing. Reviewer scoring ranks this Low because reviewers rarely argue about it, but it is an LLVM policy requirement: do it regardless of the tag."),
45: ("Run clang-format and keep includes, comments and formatting clean.",
    "Format and include-order comments are cheap to avoid and cost a review round each. Run git clang-format and clang-tidy-diff.py before pushing, and keep to 80 columns."),
46: ("Follow LLVM style: auto, const, braces, naming, ADT types and simple code.",
    "Reviewers cite the Coding Standards for auto, braces and naming. Prefer LLVM ADT, avoid dead null checks and duplicate casts, build without warnings and keep contributor names out of source files."),
47: ("Rebase cleanly, get CI green and write an accurate PR title and description.",
    "Bad rebases corrupt list.rst and release notes. Title and description become the squashed commit message, so update them to match the final change, and leave out @user tags. Push fix-up commits instead of force-pushing during review, use a public email on GitHub (reviewers noticed a noreply merge address), and never force-merge with failing CI."),
48: ("Self-review the diff and remove unrelated changes and leftovers before requesting review.",
    "Reviewers ask authors to drop unrelated edits, leftovers and unneeded code before they continue. Read your own diff first."),
}
OVR = {
 14: ['https://github.com/llvm/llvm-project/pull/203474#issuecomment-4688940740', 'https://github.com/llvm/llvm-project/pull/174288#pullrequestreview-3648576043', 'https://github.com/llvm/llvm-project/pull/160150#issuecomment-3608829854'],
 30: ['https://github.com/llvm/llvm-project/pull/85572#discussion_r1575265174', 'https://github.com/llvm/llvm-project/pull/139525#discussion_r2351494106', 'https://github.com/llvm/llvm-project/pull/121291#discussion_r1966847946'],
 33: ['https://github.com/llvm/llvm-project/pull/185435#discussion_r2909880568', 'https://github.com/llvm/llvm-project/pull/106061#issuecomment-2314719701', 'https://github.com/llvm/llvm-project/pull/156763#discussion_r2326708501'],
 43: ['https://github.com/llvm/llvm-project/pull/146553#pullrequestreview-3030402445', 'https://github.com/llvm/llvm-project/pull/186946#discussion_r3007569903', 'https://github.com/llvm/llvm-project/pull/72385#pullrequestreview-1759713327'],
 2: ['https://github.com/llvm/llvm-project/pull/139525#pullrequestreview-2858106146', 'https://github.com/llvm/llvm-project/pull/182015#issuecomment-3920751115', 'https://github.com/llvm/llvm-project/pull/172611#issuecomment-3664430022'],
 5: ['https://github.com/llvm/llvm-project/pull/126425#issuecomment-2647126655', 'https://github.com/llvm/llvm-project/pull/126425#issuecomment-2647890683', 'https://github.com/llvm/llvm-project/pull/145307#issuecomment-2996793184'],
 15: ['https://github.com/llvm/llvm-project/pull/181558#issuecomment-3943864960', 'https://github.com/llvm/llvm-project/pull/203474#discussion_r3499975163', 'https://github.com/llvm/llvm-project/pull/164566#issuecomment-3430963393'],
 25: ['https://github.com/llvm/llvm-project/pull/154746#issuecomment-3225443493', 'https://github.com/llvm/llvm-project/pull/154746#discussion_r2309268158', 'https://github.com/llvm/llvm-project/pull/164061#discussion_r2442510007'],
 29: ['https://github.com/llvm/llvm-project/pull/73119#discussion_r1417567127', 'https://github.com/llvm/llvm-project/pull/74663#discussion_r1421366029', 'https://github.com/llvm/llvm-project/pull/146553#discussion_r2213942397', 'https://github.com/llvm/llvm-project/pull/89925#discussion_r1701799422'],
 35: ['https://github.com/llvm/llvm-project/pull/82403#discussion_r1501118908', 'https://github.com/llvm/llvm-project/pull/176430#discussion_r2705272590', 'https://github.com/llvm/llvm-project/pull/176430#discussion_r2705483400', 'https://github.com/llvm/llvm-project/pull/97764#discussion_r1666441025'],
 41: ['https://github.com/llvm/llvm-project/pull/142324#discussion_r2120889092', 'https://github.com/llvm/llvm-project/pull/77816#discussion_r1449278667', 'https://github.com/llvm/llvm-project/pull/130297#discussion_r1987864291'],
 44: ['https://github.com/llvm/llvm-project/pull/190580#issuecomment-4207872070', 'https://github.com/llvm/llvm-project/pull/84166#issuecomment-2133262041', 'https://github.com/llvm/llvm-project/pull/74663#pullrequestreview-1773628211'],
 45: ['https://github.com/llvm/llvm-project/pull/180868#discussion_r2793467139', 'https://github.com/llvm/llvm-project/pull/146553#discussion_r2213903866', 'https://github.com/llvm/llvm-project/pull/142324#issuecomment-2947448942', 'https://github.com/llvm/llvm-project/pull/89925#discussion_r1685594625'],
 47: ['https://github.com/llvm/llvm-project/pull/67467#discussion_r1446474565', 'https://github.com/llvm/llvm-project/pull/76101#pullrequestreview-1795751279', 'https://github.com/llvm/llvm-project/pull/147478#issuecomment-3161195092', 'https://github.com/llvm/llvm-project/pull/157285#issuecomment-3262614257'],
 48: ['https://github.com/llvm/llvm-project/pull/167158#issuecomment-3508834023', 'https://github.com/llvm/llvm-project/pull/173484#discussion_r2645613596', 'https://github.com/llvm/llvm-project/pull/147478#discussion_r2249638405', 'https://github.com/llvm/llvm-project/pull/118120#discussion_r2140927340'],
}
QO = {
 (33, "https://github.com/llvm/llvm-project/pull/106061#issuecomment-2314719701"): "added deliberately failing tests for missed patterns",
 (14, "https://github.com/llvm/llvm-project/pull/174288#pullrequestreview-3648576043"): "would personally remove most comments; they make code less readable",
 (15, "https://github.com/llvm/llvm-project/pull/203474#discussion_r3499975163"): "test style out of sync means no human check; violates the AI policy",
 (25, "https://github.com/llvm/llvm-project/pull/164061#discussion_r2442510007"): "check the script output: stray duplicated line left behind; was it rename_check.py?",
 (44, "https://github.com/llvm/llvm-project/pull/190580#issuecomment-4207872070"): "review shortage; ping once a week",
 (44, "https://github.com/llvm/llvm-project/pull/74663#pullrequestreview-1773628211"): "changes requested: missing tests and many issues, plus naming advice",
 (48, "https://github.com/llvm/llvm-project/pull/167158#issuecomment-3508834023"): "remove unrelated changes and comments to proceed",
 (41, "https://github.com/llvm/llvm-project/pull/77816#discussion_r1449278667"): "message format: use `std::max` instead of `<`",
}
assert len(T) == len(items), (len(T), len(items))

def tag(s): return "High" if s >= TH["high"] else "Medium" if s >= TH["medium"] else "Low"
used = set()
def fmt(r):
    q = r["quote_or_paraphrase"].strip().rstrip(".")
    w = q.split()
    if len(w) > 24: q = " ".join(w[:24]) + "…"
    h = r["reviewer"]; h = h if h.startswith("@") else "@" + h
    return f"  - [{h}, PR #{r['pr']} ({r['state']})]({r['url']}): {q}"
def pick(it):
    if it['old'] in OVR:
        rs = [dict(byurl[u], quote_or_paraphrase=QO.get((it['old'], u), byurl[u]['quote_or_paraphrase'])) for u in OVR[it['old']]]
        for r in rs: used.add(r['url'])
        return rs
    chosen = []
    cand = []
    for cid in it["cl"]:
        cand += clusters[cid]["refs"]
    def ok(r): return r["url"] not in used and r["url"] not in [c["url"] for c in chosen] and r["quote_or_paraphrase"].strip()
    # outline refs first (swap ones already used by earlier items)
    for u in it["urls"]:
        r = next((x for cid in it["cl"] for x in clusters[cid]["refs"] if x["url"] == u), byurl[u])
        if ok(r): chosen.append(r)
    # top up to 3 with distinct PRs, prefer merged + regular, then closed-unmerged
    def rank(r): return (0 if r["state"] == "merged" else 1, 0 if r["regular"] else 1)
    for r in sorted(cand, key=rank):
        if len(chosen) >= 3: break
        if ok(r) and r["pr"] not in [c["pr"] for c in chosen]: chosen.append(r)
    for r in sorted(cand, key=rank):
        if len(chosen) >= 2: break
        if ok(r): chosen.append(r)
    chosen = chosen[:4]
    for r in chosen: used.add(r["url"])
    return chosen

groups = []
for i, it in enumerate(items, 1):
    it["n"] = i; it["old"] = i
    it["score"] = max(cscore[c] for c in it["cl"]); it["tag"] = tag(it["score"])
    it["refs"] = pick(it)
    if not groups or groups[-1]["name"] != it["group"]: groups.append(dict(name=it["group"], items=[]))
    groups[-1]["items"].append(it)
# group score from scores.json cluster groups (merged groups use union)
gs = {}
for c in scores["clusters"]: gs.setdefault(c["group"], []).append(c["score"])
def gscore(names):
    v = [s for n in names for s in gs[n]]
    return 0.6 * max(v) + 0.4 * sum(v) / len(v)
GN = {"Scope and need for the check": ["Scope and need for the check"],
 "False positives and real-world validation": ["False positives and real-world validation"],
 "Fix-its": ["Fix-its"], "AI use and reviewer burden": ["AI use and reviewer burden"],
 "Matcher and AST correctness": ["Matcher and AST correctness"],
 "Naming, module placement and aliases": ["Naming, module placement and aliases"],
 "Options and configuration": ["Options and configuration"], "Tests": ["Tests"],
 "Diagnostics and documentation": ["Diagnostics", "Documentation and release notes"],
 "Process, PR hygiene and code style": ["Process and PR hygiene", "Code style and LLVM conventions"]}
for g in groups: g["score"] = gscore(GN[g["name"]]); g["tag"] = tag(g["score"])
groups.sort(key=lambda g: -g["score"])
remap = {}; k = 0
for g in groups:
    for it in g["items"]:
        k += 1; remap[it["old"]] = k; it["n"] = k
def rm(m): return str(remap[int(m.group(0))])
json.dump(dict(groups=[dict(name=g["name"], score=g["score"], tag=g["tag"], items=[dict(n=i["n"], score=i["score"], tag=i["tag"], title=T[i["old"]][0], urls=[r["url"] for r in i["refs"]]) for i in g["items"]]) for g in groups]), open(f"{H}/doc-structure.json", "w"), indent=1)

P = "https://github.com/llvm/llvm-project/blob/main/"
out = []
w = out.append
import re as _re
w("""# clang-tidy pre-submission checklist

## Purpose

Our team self-reviews clang-tidy patches, often AI-assisted, before submitting them to [llvm/llvm-project](https://github.com/llvm/llvm-project). Upstream reviewers are overloaded, and AI tooling has lowered the cost of opening a PR far below the cost of reviewing one. This checklist helps us send patches that are worth a reviewer's time.

It is derived from 182 PRs that add a new clang-tidy check (merged, open and closed without merging) and about 10,900 review items (reviews, inline review comments and issue comments; 10,918 by the counts in the raw catalog's PR table), collected in November 2026 with the GitHub CLI. Items are ordered by how severe reviewers found the issue. For the exhaustive reference list, see the raw catalog: [docs/clang-tidy-review-catalog-raw.md](clang-tidy-review-catalog-raw.md).

## How to use this document

- Work through the checklist once before opening the PR, and once more after the last local change.
- Tick a box only when you verified the point yourself in your diff. Do not tick it on the strength of a tool or a model saying it is fine.
- Start with the `High` groups. A `High` miss is the kind of finding that gets a PR closed or stalled.
- Follow the links under each item to see what reviewers actually wrote. Quotes are short or paraphrased; open the comment for context.
- Use the condensed [pre-flight checklist](#pre-flight-checklist) at the end as the final gate.
- Links point at upstream comments, which can be edited or deleted. State shown for each PR is the state when collected.

## How severity was ranked

Severity reflects how seriously reviewers took a point, not how often it came up. Each cited comment was scored on:

- Outcome impact: comments on PRs closed without merging, or that use rejection or redesign language (duplicate, belongs elsewhere, use the analyzer), count most.
- Wording strength: "must", "wrong", "false positive" rank above "should" or "please", and those above "consider", "maybe" or "nit".
- Persistence: how many PRs and distinct reviewers raised the same point.
- Regular-reviewer weight: comments by reviewers who regularly review clang-tidy count more.
- CHANGES_REQUESTED weighs only moderately, because reviewers often just comment, even on serious issues. A plain comment is not read as low severity.
- Frequency is a secondary signal.

Purely mechanical items (formatting, ordering, release-note layout) are discounted unless reviewers used strong wording on them. They are cheap to check but low in impact. Tags: High (score at least 62), Medium (at least 45), Low (below 45). Groups and the items inside them are sorted from high to low. A group tag is a score for the whole group (a blend of its strongest and average item scores), so it can differ from the tag of an individual item: read the item tag for priority. Policy-mandated items can rank below reviewer-severity items in the scoring; where that happens the item text says it is a policy requirement. Scores and the scoring script are in `.agents/tasks/clang-tidy-review-survey/refine/`.

## Official LLVM policy requirements

The requirements below come from the LLVM documents, read from the `main` branch. The section names are given in text; anchors were derived rather than fetched, so use the section name to find the right place.

| Requirement | Source | Checklist items |
|---|---|---|
| Single self-contained commit, up to date with `main`, no merges, no unrelated changes | [Contributing.md]("""+P+"""llvm/docs/Contributing.md), How to Submit a Patch | 43, 47, 48 |
| Include tests; tests are targeted and short | [DeveloperPolicy.md]("""+P+"""llvm/docs/DeveloperPolicy.md), Test Cases | 31-34 |
| Format with `clang-format` before sending | [Contributing.md]("""+P+"""llvm/docs/Contributing.md) | 45 |
| Code adheres to the Coding Standards and compiles without warnings | [DeveloperPolicy.md]("""+P+"""llvm/docs/DeveloperPolicy.md), Quality | 45, 46 |
| Develop incrementally; keep each change as small as possible | [DeveloperPolicy.md]("""+P+"""llvm/docs/DeveloperPolicy.md), Incremental Development | 6, 43 |
| Major changes (for example a new module) need an RFC first | [DeveloperPolicy.md]("""+P+"""llvm/docs/DeveloperPolicy.md), Proposing Major Changes | 23 |
| Pick 2-3 reviewers from `clang-tools-extra/Maintainers.md`; ping once a week at most | [Contributing.md]("""+P+"""llvm/docs/Contributing.md), [CodeReview.md]("""+P+"""llvm/docs/CodeReview.md) | 44 |
| Acknowledge all reviewer comments; press Re-request review after responding | [CodeReview.md]("""+P+"""llvm/docs/CodeReview.md), Acknowledge All Reviewer Feedback | 44 |
| Explicit approval required; wait about 24 hours after a quick approval on non-trivial patches | [CodeReview.md]("""+P+"""llvm/docs/CodeReview.md), LGTM | 44 |
| Update the PR with fix-up commits and avoid force-pushing during review | [GitHub.md]("""+P+"""llvm/docs/GitHub.md), Updating Pull Requests | 47 |
| PR title and description describe the final change; only squash-and-merge | [GitHub.md]("""+P+"""llvm/docs/GitHub.md), Landing your change | 47 |
| Do not force-merge with failing CI tied to your change; you own post-merge breakage | [GitHub.md]("""+P+"""llvm/docs/GitHub.md), [DeveloperPolicy.md]("""+P+"""llvm/docs/DeveloperPolicy.md) | 47 |
| Public email on GitHub commits | [DeveloperPolicy.md]("""+P+"""llvm/docs/DeveloperPolicy.md), Email Addresses | 47 |
| No `@user` tags in commit messages or PR descriptions | [DeveloperPolicy.md]("""+P+"""llvm/docs/DeveloperPolicy.md), Commit messages | 47 |
| No contributor attribution inside source files | [DeveloperPolicy.md]("""+P+"""llvm/docs/DeveloperPolicy.md), Attribution of Changes | 46 |
| Choose Clang warning vs analyzer vs clang-tidy deliberately | [clang-tidy Contributing.rst]("""+P+"""clang-tools-extra/docs/clang-tidy/Contributing.rst), Choosing the Right Place | 1, 23 |
| Use `add_new_check.py`; prefer Transformer where suitable | [clang-tidy Contributing.rst]("""+P+"""clang-tools-extra/docs/clang-tidy/Contributing.rst) | 17, 27 |
| Torture-test with headers, macros, templates; run on a large codebase | [clang-tidy Contributing.rst]("""+P+"""clang-tools-extra/docs/clang-tidy/Contributing.rst), Making your check robust | 7, 19, 31 |
| Provide ways to silence false positives and options for aggressive behavior | [clang-tidy Contributing.rst]("""+P+"""clang-tools-extra/docs/clang-tidy/Contributing.rst) | 9, 28 |
| Checks citing MISRA or AUTOSAR directly are not accepted | [clang-tidy Contributing.rst]("""+P+"""clang-tools-extra/docs/clang-tidy/Contributing.rst) | 3, 26 |
| Options read in the constructor and exposed via `storeOptions` | [clang-tidy Contributing.rst]("""+P+"""clang-tools-extra/docs/clang-tidy/Contributing.rst), Configuring Checks | 29 |
| Document the check; run `clang-tidy-diff.py` and `git clang-format` before the PR | [clang-tidy Contributing.rst]("""+P+"""clang-tools-extra/docs/clang-tidy/Contributing.rst) | 35, 45 |
| Alphabetical release note in New checks, first sentence matching the docs | [ReleaseNotes.md]("""+P+"""clang-tools-extra/docs/ReleaseNotes.md) | 38, 40 |
| Coding Standards: 80 columns, `auto` rules, naming, anonymous namespaces, no braces on simple bodies | [CodingStandards.md]("""+P+"""llvm/docs/CodingStandards.md) | 45, 46 |

Rendered versions: [Contributing](https://llvm.org/docs/Contributing.html), [DeveloperPolicy](https://llvm.org/docs/DeveloperPolicy.html), [CodeReview](https://llvm.org/docs/CodeReview.html), [GitHub](https://llvm.org/docs/GitHub.html), [CodingStandards](https://llvm.org/docs/CodingStandards.html), [clang-tidy docs](https://clang.llvm.org/extra/clang-tidy/Contributing.html).

## AI-assisted patches

The LLVM [AI tool policy]("""+P+"""llvm/docs/AIToolPolicy.md) ([rendered](https://llvm.org/docs/AIToolPolicy.html)) applies to code, RFCs, issues and review comments. The DeveloperPolicy section on AI-generated contributions only points to it. Requirements for us:

- Keep a human in the loop. Read and review all AI-generated code and text before asking anyone to review it.
- You are the author and fully accountable. Be able to answer questions about every line during review.
- Label contributions that contain substantial tool-generated content in the PR description or commit message, for example with an `Assisted-by: <name of code assistant>` trailer.
- Write the PR description yourself (motivation, approach, impact, open questions). Tools are fine only for translation or copy-editing.
- Do not use autonomous agents that act in project spaces without approval, or automated review tools that publish comments without human review.
- Do not feed reviewer feedback straight back to a tool. Understand it and respond yourself.
- Start small. The golden rule: a contribution should be worth more to the project than the time it takes to review it. Maintainers may label PRs that fall short as `extractive`, and repeated non-compliance can lead to locked conversations.
- Check the right to contribute: regenerating copyrighted material with a tool does not remove the copyright.

What reviewers say about it, in survey comments, is in group 4 below. Internal gate before submitting an AI-assisted patch:

- [ ] I can explain every line without the tool, including why each matcher and option exists.
- [ ] I ran the check on a real codebase myself and read the results.
- [ ] I removed generated comments, boilerplate and unrelated changes.
- [ ] The PR description is mine, and AI assistance is disclosed.
- [ ] No review bot is enabled on the PR that posts without a human reading it first.

## Checklist
""")
for gi, g in enumerate(groups, 1):
    w(f"\n### {gi}. {g['name']} ({g['tag']})\n")
    for it in g["items"]:
        text, why = T[it["old"]]
        w(f"- [ ] **{it['n']}. [{it['tag']}] {text}**  \n  {why}")
        for r in it["refs"]: w(fmt(r))
        w("")
w("""## Pre-flight checklist

One line per item. Every box must be ticked, or the PR description must say why not.
""")
for g in groups:
    w(f"\n**{g['name']}**\n")
    for it in g["items"]:
        w(f"- [ ] ({it['tag']}) {it['n']}. {T[it['old']][0]}")
w("""
## Appendix: raw data

All raw files are kept: the exhaustive catalog [clang-tidy-review-catalog-raw.md](clang-tidy-review-catalog-raw.md), plus the intermediate files in `.agents/tasks/clang-tidy-review-survey/` (`parts/`, `refine/clusters.json`, `refine/scores.json`).
""")
doc = "\n".join(out)
def fixrow(line):
    if line.startswith("| ") and line.rstrip().endswith("|") and not line.startswith("| Requirement"):
        a, b = line.rstrip()[:-1].rsplit("|", 1)
        b = _re.sub(r"\d+", rm, b)
        return a + "|" + b + "|"
    return line
doc = "\n".join(fixrow(l) for l in doc.split("\n"))
open(f"{ROOT}/docs/clang-tidy-pre-submission-checklist.md", "w").write(doc)
print(len(items), [ (g['name'], round(g['score'],1)) for g in groups])
