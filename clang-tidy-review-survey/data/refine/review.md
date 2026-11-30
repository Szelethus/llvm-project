# clang-tidy pre-submission checklist (docs/clang-tidy-pre-submission-checklist.md)

A 48-item, 10-group checklist for self-reviewing clang-tidy check patches before upstream submission. It has intro, how-to-use, severity method, LLVM policy table, AI-assisted section, groups with checkbox/severity/rationale/links, and a pre-flight list. All five defects from the previous pass are fixed, and 26 cited comments checked live against the GitHub API match their paraphrase, reviewer and PR. Raw files are unchanged and no commit was made.

Watch for: item 14 cites an author comment (jjmarr-amd) as its third link, a weak fit for "reviewer" evidence (confirmed, minor). Group tags (Medium) differ from some item tags (High) by design and the doc explains it (confirmed, informational).

**Verdict**: APPROVED

## High-level view

The structure meets the brief: 48 items in 10 groups, every item with a checkbox, severity tag, imperative statement, short rationale and 3-4 links carrying handle, PR number and state, and a paraphrase. Groups are ordered by blended score and items by score within groups, matching verification.md's checks against scores.json. Mechanical groups (release notes, formatting, style, rebase hygiene) sit at Low and at the end of their groups, below design and false-positive items, as the user asked. CHANGES_REQUESTED is only one of the signals, which fits the "moderate weight" rule.

Policy, AI-assisted and pre-flight sections are present. The policy table maps each LLVM requirement to checklist item numbers. Item 44 (Low by score) is explicitly flagged as a policy requirement to do regardless of tag, which resolves the tension between reviewer-severity ranking and policy.

The live spot-check found no mismatched reviewer or PR. One link is a PR author's statement rather than a reviewer's.

<details>
<summary>Issues (2)</summary>

1. **Item 14 author-as-evidence (confirmed, minor)** — jjmarr-amd PR #160150 comment 3608829854 is the PR author saying an AI-generated option was dropped, not a reviewer comment. Optionally swap for a reviewer comment on AI artifacts. Not blocking, since the paraphrase labels it as the author.
2. **Item 31 paraphrase loose (possible, minor)** — isuckatcs PR #82403 (r1501118908) argues the docs' CRTP wording is wrong because the example breaks "Y instantiated with Z = X". "Doc must explain why pattern is bad" compresses this, but it is a doc-accuracy point. Optional rewording.

</details>

<details>
<summary>Details</summary>

### Link accuracy against the live API

Twenty-six comments were fetched read-only through `gh api` (issue comments, review comments, reviews). Reviewer handle, PR number and paraphrase matched in all of them: items 1 (130421, 206349), 3 (183384), 5 (126425), 7 (125420), 8 (90043), 9 (160150), 11 (74663, 77816 review), 14 (203474, 174288 review), 15 (181558, 203474 r3499975163, 164566), 16 (203474, 191218 review, 181558), 24 (77816), 25 (164061), 26 (167143), 28 (118120), 30 (85572), 32 (82403), 40 (99713), 41 (185435), 43 (186946), 44 (190580, 84166, 74663 review), 47 (147478), 48 (167158). The five replacements made in the last iteration (items 14, 30, 41, 43, 44) now point at comments whose content supports the claim. Item 14's Copilot-review-ban link (zeyi2, 203474) matches: it quotes the AI policy and asks to disable the automatic Copilot review. Item 30's PiotrZSL suggestion states default 32 in bytes, matching the paraphrase. Item 3's unterumarmung comment confirms the "very noisy, many false positives, valid hierarchies" paraphrase.

### Ordering and the High-item-in-Medium-group effect

Groups 5 to 10 carry a Medium group tag while holding High items (for example item 17, 18, 23, 24, 28, 39, 43). The intro explains that the group tag is a blend of strongest and average item scores, and says to read the item tag. A reader skimming only group headings might underweight those, but the pre-flight list repeats item-level tags, so the information is reachable.

### AI-assisted section

It covers human-in-the-loop, accountability, labeling with `Assisted-by`, writing the PR description, no autonomous agents or unreviewed review bots, no feeding feedback back to tools, the "extractive" label and copyright. It adds a five-line internal gate. This is consistent with the cited reviewer comments (zwuis, vbvictor, zeyi2).

### Raw files and git state

All 218 files in checksums-before.txt match by sha256 (checked with `sha256sum -c`), and verification.md reports mtimes unchanged. `git status` shows only untracked files, with no new commits since HEAD `bc8935e8c`.

</details>

<details>
<summary>File map</summary>

- docs/clang-tidy-pre-submission-checklist.md: the reviewed checklist (new, untracked)
- .agents/tasks/clang-tidy-review-survey/refine/verification.md: coder's mechanical evidence
- .agents/tasks/clang-tidy-review-survey/refine/scores.json: scoring used for ordering
- .agents/tasks/clang-tidy-review-survey/refine/checksums-before.txt: raw-file baseline

</details>
