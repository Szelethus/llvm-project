# clang-tidy pre-submission checklist

## Purpose

Our team self-reviews clang-tidy patches, often AI-assisted, before submitting them to [llvm/llvm-project](https://github.com/llvm/llvm-project). Upstream reviewers are overloaded, and AI tooling has lowered the cost of opening a PR far below the cost of reviewing one. This checklist helps us send patches that are worth a reviewer's time.

It is derived from **182 PRs** that add a new clang-tidy check: 94 merged, 54 open and 34 closed without merging. The PRs were opened between **September 2023 and October 2026** (first: 2023-09-01, last: 2026-10-08). That range starts when LLVM moved code review from Phabricator to GitHub, so older Phabricator reviews are not included. By year: 18 PRs in 2023, 39 in 2024, 66 in 2025 and 59 in 2026. The guidelines draw on 10,918 review items (reviews, inline review comments and issue comments) dated 2023-09-01 to 2026-10-16. The data was collected in November 2026 with the GitHub CLI. Items are ordered by how severe reviewers found the issue. For the exhaustive reference list, see the raw catalog: [docs/clang-tidy-review-catalog-raw.md](clang-tidy-review-catalog-raw.md).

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

Purely mechanical items (formatting, ordering, release-note layout) are discounted unless reviewers used strong wording on them. They are cheap to check but low in impact. Tags: High (score at least 62), Medium (at least 45), Low (below 45). Groups and the items inside them are sorted from high to low. A group tag is a score for the whole group (a blend of its strongest and average item scores), so it can differ from the tag of an individual item: read the item tag for priority. Policy-mandated items can rank below reviewer-severity items in the scoring; where that happens the item text says it is a policy requirement. Scores and the scoring script are in [`data/refine/`](data/refine/).

## Official LLVM policy requirements

The requirements below come from the LLVM documents, read from the `main` branch. The section names are given in text; anchors were derived rather than fetched, so use the section name to find the right place.

| Requirement | Source | Checklist items |
|---|---|---|
| Single self-contained commit, up to date with `main`, no merges, no unrelated changes | [Contributing.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/Contributing.md), How to Submit a Patch | 43, 47, 48 |
| Include tests; tests are targeted and short | [DeveloperPolicy.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/DeveloperPolicy.md), Test Cases | 39-42 |
| Format with `clang-format` before sending | [Contributing.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/Contributing.md) | 45 |
| Code adheres to the Coding Standards and compiles without warnings | [DeveloperPolicy.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/DeveloperPolicy.md), Quality | 45, 46 |
| Develop incrementally; keep each change as small as possible | [DeveloperPolicy.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/DeveloperPolicy.md), Incremental Development | 6, 43 |
| Major changes (for example a new module) need an RFC first | [DeveloperPolicy.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/DeveloperPolicy.md), Proposing Major Changes | 23 |
| Pick 2-3 reviewers from `clang-tools-extra/Maintainers.md`; ping once a week at most | [Contributing.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/Contributing.md), [CodeReview.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/CodeReview.md) | 44 |
| Acknowledge all reviewer comments; press Re-request review after responding | [CodeReview.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/CodeReview.md), Acknowledge All Reviewer Feedback | 44 |
| Explicit approval required; wait about 24 hours after a quick approval on non-trivial patches | [CodeReview.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/CodeReview.md), LGTM | 44 |
| Update the PR with fix-up commits and avoid force-pushing during review | [GitHub.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/GitHub.md), Updating Pull Requests | 47 |
| PR title and description describe the final change; only squash-and-merge | [GitHub.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/GitHub.md), Landing your change | 47 |
| Do not force-merge with failing CI tied to your change; you own post-merge breakage | [GitHub.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/GitHub.md), [DeveloperPolicy.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/DeveloperPolicy.md) | 47 |
| Public email on GitHub commits | [DeveloperPolicy.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/DeveloperPolicy.md), Email Addresses | 47 |
| No `@user` tags in commit messages or PR descriptions | [DeveloperPolicy.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/DeveloperPolicy.md), Commit messages | 47 |
| No contributor attribution inside source files | [DeveloperPolicy.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/DeveloperPolicy.md), Attribution of Changes | 46 |
| Choose Clang warning vs analyzer vs clang-tidy deliberately | [clang-tidy Contributing.rst](https://github.com/llvm/llvm-project/blob/main/clang-tools-extra/docs/clang-tidy/Contributing.rst), Choosing the Right Place | 1, 23 |
| Use `add_new_check.py`; prefer Transformer where suitable | [clang-tidy Contributing.rst](https://github.com/llvm/llvm-project/blob/main/clang-tools-extra/docs/clang-tidy/Contributing.rst) | 17, 27 |
| Torture-test with headers, macros, templates; run on a large codebase | [clang-tidy Contributing.rst](https://github.com/llvm/llvm-project/blob/main/clang-tools-extra/docs/clang-tidy/Contributing.rst), Making your check robust | 7, 19, 39 |
| Provide ways to silence false positives and options for aggressive behavior | [clang-tidy Contributing.rst](https://github.com/llvm/llvm-project/blob/main/clang-tools-extra/docs/clang-tidy/Contributing.rst) | 9, 28 |
| Checks citing MISRA or AUTOSAR directly are not accepted | [clang-tidy Contributing.rst](https://github.com/llvm/llvm-project/blob/main/clang-tools-extra/docs/clang-tidy/Contributing.rst) | 3, 26 |
| Options read in the constructor and exposed via `storeOptions` | [clang-tidy Contributing.rst](https://github.com/llvm/llvm-project/blob/main/clang-tools-extra/docs/clang-tidy/Contributing.rst), Configuring Checks | 29 |
| Document the check; run `clang-tidy-diff.py` and `git clang-format` before the PR | [clang-tidy Contributing.rst](https://github.com/llvm/llvm-project/blob/main/clang-tools-extra/docs/clang-tidy/Contributing.rst) | 31, 45 |
| Alphabetical release note in New checks, first sentence matching the docs | [ReleaseNotes.md](https://github.com/llvm/llvm-project/blob/main/clang-tools-extra/docs/ReleaseNotes.md) | 34, 36 |
| Coding Standards: 80 columns, `auto` rules, naming, anonymous namespaces, no braces on simple bodies | [CodingStandards.md](https://github.com/llvm/llvm-project/blob/main/llvm/docs/CodingStandards.md) | 45, 46 |

Rendered versions: [Contributing](https://llvm.org/docs/Contributing.html), [DeveloperPolicy](https://llvm.org/docs/DeveloperPolicy.html), [CodeReview](https://llvm.org/docs/CodeReview.html), [GitHub](https://llvm.org/docs/GitHub.html), [CodingStandards](https://llvm.org/docs/CodingStandards.html), [clang-tidy docs](https://clang.llvm.org/extra/clang-tidy/Contributing.html).

## AI-assisted patches

The LLVM [AI tool policy](https://github.com/llvm/llvm-project/blob/main/llvm/docs/AIToolPolicy.md) ([rendered](https://llvm.org/docs/AIToolPolicy.html)) applies to code, RFCs, issues and review comments. The DeveloperPolicy section on AI-generated contributions only points to it. Requirements for us:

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


### 1. Scope and need for the check (High)

- [ ] **1. [High] Confirm clang-tidy is the right tool: not a Static Analyzer check, a compiler warning, a sanitizer or clang-format territory.**  
  Matchers cannot cheaply do path-sensitive analysis, and reviewers redirect patterns that a compiler warning, sanitizer or the analyzer already handles. If you port an analyzer idea, say why tidy is the better home.
  - [@vbvictor, PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2966275387): Lots of manual node traversing/ExecutionVisitor; should this be a CSA check instead?
  - [@vbvictor, PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-4826911303): Use -fsanitize=unsigned-integer-overflow; check noisy and misses simple cases
  - [@whisperity, PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2384122319): even omniscient oracle can't prove determinism; propose archetypes (printed, sent to network)

- [ ] **2. [High] Search issues, open and closed PRs and Discourse for earlier attempts, and address why they stalled.**  
  Maintainers remember earlier attempts and expect you to have read their objections. Reviewers point to a previous attempt or an in-flight PR on the same idea, and ask you to cover its test cases. Repeating a closed idea without answering them costs reviewers time for the same outcome.
  - [@vbvictor, PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#pullrequestreview-2858106146): Check all test cases of previous attempt D137205 are covered; otherwise document Limitations
  - [@vbvictor, PR #182015 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/182015#issuecomment-3920751115): same purpose already in review as #162741
  - [@zwuis, PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#issuecomment-3664430022): There is already a PR working on it (#170986)

- [ ] **3. [High] Justify the check with a real bug, a style-guide rule or a measured benefit, and own its maintenance cost.**  
  Reviewers ask who needs the check. Taste-only rules, noisy declaration-level heuristics and 'no use case' checks get redirected to another module or closed. Checks that cite MISRA or AUTOSAR rules directly are not accepted.
  - [@unterumarmung, PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3980644993): Declaration-level heuristic, very noisy, warns on valid hierarchies; XY problem; successful checks map to major style guides
  - [@PiotrZSL, PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#pullrequestreview-1813078543): no use case; explicit return is more readable; not readability, at most misc
  - [@PiotrZSL, PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496389288): Not a bug; someone may want class not constructible, e.g. boost::noncopyable

- [ ] **4. [High] Verify that no existing check, option or in-flight PR already covers the pattern.**  
  Reviewers point to existing checks or options within the first comments. Extend the existing check or add an option when behavior differs only slightly.
  - [@denzor200, PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2094524450): make_unique/make_shared should not be in this check or hidden behind option
  - [@PiotrZSL, PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1812801402): We already have readability-container-contains; unclear how it applies to std::string
  - [@firewave, PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2090076571): Isn't this already covered by -Wmissing-prototypes?

- [ ] **5. [Medium] Keep checks generic: do not add checks specific to one third-party library or framework.**  
  Maintainers keep clang-tidy focused on the language and the standard library. In the survey, a library-specific check was closed with the advice that the library should ship its own migration tooling or a plugin.
  - [@carlosgalvezp, PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2647126655): library should provide migration; keep clang-tidy for C++/STL; use plugin
  - [@AaronBallman, PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2647890683): boost near-STL, abseil/cert/cppcore are standards; wouldn't add fuchsia/linuxkernel today
  - [@vbvictor, PR #145307 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/145307#issuecomment-2996793184): specific to userver framework

- [ ] **6. [Medium] Keep the check to one concern with a tight scope; move extra ideas into follow-up checks.**  
  Reviewers want a clear subset implemented well, with extension ideas split off. Broad scope multiplies false-positive cases that you then have to defend.
  - [@PiotrZSL, PR #131455 (open)](https://github.com/llvm/llvm-project/pull/131455#pullrequestreview-2687908104): not easy: modification, move, reassign, thread safety; default config should include STL classes
  - [@AaronBallman, PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#discussion_r1949428354): handle wchar_t/std::wstring and string_view?
  - [@PiotrZSL, PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#pullrequestreview-1970097074): ideas for separate check: sorted enums, duplicate values


### 2. False positives and real-world validation (High)

- [ ] **7. [High] Run the check on large real codebases (at least LLVM) and post counts and examples in the PR.**  
  Reviewers want evidence of the false-positive rate before reading code. PRs that skipped this had false positives found by reviewers who ran the check themselves.
  - [@5chmidti, PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3064089259): Author fixed erase_if, volatile; still open: VTK, DeclStmt, duplicate constexpr
  - [@firewave, PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2631874259): Ran on Cppcheck: several false positives and awkward-to-fix cases
  - [@PiotrZSL, PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1836822778): Ran on LLVM: 3 issues, no false positives

- [ ] **8. [High] Do not warn or rewrite where semantics differ; walk through tricky language cases and legitimate idioms.**  
  Promotion, narrowing, side effects, overloaded operators and idioms such as buffer-pointer increments change meaning. Reviewers treat a wrong diagnostic as a bug in the check.
  - [@PiotrZSL, PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579846269): someMap[key]=10 -> at() changes behavior
  - [@AaronBallman, PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2575295829): successive sprintf calls with buffer pointer incremented by return value
  - [@PiotrZSL, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449273945): int vs short: std::min template argument may need to be explicit

- [ ] **9. [High] Prefer false negatives to false positives, avoid noisy heuristics and document the limits.**  
  A quiet check is accepted and extended later; a noisy one is rejected. Write unsupported cases into the docs and tests instead of guessing.
  - [@denzor200, PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3538935410): STL false-positive concern
  - [@HerrCai0907, PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1629617441): Tolerate false negatives instead of false positives; check all redecls in main file
  - [@HerrCai0907, PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534933655): sequential values can also be a bitmap; inferring leads to FPs

- [ ] **10. [Medium] Handle unusual layouts, typedefs, aliases, canonical types and inheritance of the target type.**  
  Real code reaches the matched type through aliases, derived classes, unity builds and platform-specific headers. Reviewers probe these cases quickly.
  - [@PiotrZSL, PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2035200868): Add support for unity builds, isInMainFile not sufficient
  - [@5chmidti, PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667001401): iota in <numeric> not <algorithm>
  - [@zwuis, PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2793478847): use getAsTemplateSpecializationType; Type class internals manual


### 3. Fix-its (High)

- [ ] **11. [High] Make every fix-it compile and preserve behavior; if you cannot guarantee it, demote it to a note.**  
  Wrong fixes are the most common reason for a request to postpone or drop a check. A conservative first version without fixes is acceptable.
  - [@PiotrZSL, PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421373267): Code wrong: use std::copy_n instead of std::copy; sizeof not good; cast needed
  - [@PiotrZSL, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1837972014): Functional bugs remain; safer to postpone check to next release
  - [@PiotrZSL, PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395309407): May cause problem when comparison ends in macro

- [ ] **12. [Medium] Build fix-its from source ranges and lexer utilities, keep edits minimal and handle include insertion with IncludeInserter.**  
  Reviewers reject text reassembly and whole-type rewrites. Multiple small replacements and insertions keep user formatting and survive macros.
  - [@PiotrZSL, PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421370670): Use MemcpyNode->getCallee()->getSourceRange() and remove extra paren
  - [@vbvictor, PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346157713): Typedef: append const in front and & in back, don't rewrite whole type
  - [@PiotrZSL, PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395305487): Avoid getSourceText mess with multiple fixes; use multiple CreateReplacement/Insertion

- [ ] **13. [Medium] Decide on purpose whether the check offers a fix-it; if the fix is ambiguous, offer none.**  
  When two valid rewrites exist, clang-tidy cannot guess and users should decide. Keep list.rst and docs consistent with the choice.
  - [@unterumarmung, PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985509166): Two possible solutions; clang-tidy cannot guess; users should think or suppress
  - [@jj-marr, PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3034213726): Argues float/double fix is unambiguous (IEEE754)
  - [@PiotrZSL, PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451668758): remove 'Yes' from docs: this check does not provide fixes


### 4. AI use and reviewer burden (High)

- [ ] **14. [High] Strip AI artifacts (generated comments, boilerplate, bot noise) and review all generated output yourself.**  
  Reviewers spot generated code quickly and decline to review it. LLVM policy bans automated review bots that publish without a human in the loop.
  - [@zeyi2, PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#issuecomment-4688940740): Copilot review ban
  - [@PiotrZSL, PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#pullrequestreview-3648576043): would personally remove most comments; they make code less readable
  - [@jjmarr-amd, PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3608829854): author could not complete AI-generated option

- [ ] **15. [Medium] Disclose AI assistance in the PR description or commit message, including how much was generated.**  
  The LLVM AI tool policy requires labeling substantial tool-generated content. Reviewers ask when they suspect it, and a suspected undisclosed use ended in a closed PR.
  - [@zwuis, PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-3943864960): if AI was used, disclose in PR description and extent; ditto all your other PRs
  - [@vbvictor, PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3499975163): test style out of sync means no human check; violates the AI policy
  - [@vbvictor, PR #164566 (merged)](https://github.com/llvm/llvm-project/pull/164566#issuecomment-3430963393): AI generated PR descriptions are white noise

- [ ] **16. [Medium] Be able to explain every line, write the PR description yourself, and keep the patch worth more than its review time.**  
  Reviewers treat unreviewed or fragile prototypes as extractive. Start small and answer questions about the code yourself.
  - [@vbvictor, PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#issuecomment-4845311330): start small with false-positive bugfixes; other open PRs may be seen as extractive
  - [@unterumarmung, PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#pullrequestreview-4086120343): useful prototype but too fragile; textual heuristics, must be AST-driven; narrow body shape
  - [@vbvictor, PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-4188639744): more AI-assisted contributions raised burden; can't keep up; prioritizing bugfixes; discourse link


### 5. Matcher and AST correctness (Medium)

- [ ] **17. [High] Put predicates in matchers, reuse existing matchers and utilities, and never parse source text by hand.**  
  Reviewers point to existing helpers, Transformer rules and AST accessors for what you hand-rolled. String searches for operators or ranges are rejected as brittle.
  - [@PiotrZSL, PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2150103593): Return NamedDecl and use %select; getNameAsString may fail
  - [@PiotrZSL, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462103210): unless(hasAncestor(ifStmt())) blocks valid nested else-if cases
  - [@PiotrZSL, PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1587300506): Reviewer shares complete matcher with many exclusions from a private check

- [ ] **18. [High] Choose the traversal kind and language guards deliberately, and support C where it applies.**  
  Reviewers ask what the traversal kind changes and why a check is C++-only or limited to a standard. Override isLanguageVersionSupported to match.
  - [@5chmidti, PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#pullrequestreview-2485996089): Explains what the traversal kind does and performance/readability impact
  - [@vbvictor, PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#issuecomment-5092767521): Emit only in C++26 mode for attribute on binding
  - [@PiotrZSL, PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397227540): Limit it to C++ only
  - [@PiotrZSL, PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421365535): Use isLanguageVersionSupported returning CPlusPlus

- [ ] **19. [Medium] Handle macros, templates, system headers and implicit code explicitly, and test each.**  
  Template instantiations, macro expansions and implicit nodes are where real code differs from your test file. Use the matchers and traversal that exclude what you do not support.
  - [@5chmidti, PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1838775631): Hint: search other checks for unresolvedLookupExpr and OverloadExpr::decls
  - [@vbvictor, PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2653650820): Already handled; remove redundant isExpansionInSystemHeader elsewhere
  - [@PiotrZSL, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1469110143): Try unless(isTypeDependent()) matcher
  - [@PiotrZSL, PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421369861): Exclude implicit code with TK_IgnoreUnlessSpelledInSource

- [ ] **20. [Medium] Keep matchers and check() cheap: narrow matchers first, early returns, no redundant conditions.**  
  Checks run on every translation unit. Reviewers flag redundant comparisons, unreachable branches and expensive matchers placed before cheap ones.
  - [@vbvictor, PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514253494): Redundant location comparison conditions
  - [@5chmidti, PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899508921): return inside this if; other case never happens
  - [@PiotrZSL, PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397220764): Put anyOf first to exclude calls with more than 1 argument

- [ ] **21. [Medium] Cover all relevant AST node kinds and know matcher limits such as else-if nesting and spelled form.**  
  Matchers silently miss some shapes, such as brace-less if or nested else-if. Dropping coverage to avoid a false positive is fine if documented.
  - [@isuckatcs, PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612295069): dropping coverage to prevent false positives is fine
  - [@localspook, PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2467172616): Matcher may miss if inside brace-less if
  - [@PiotrZSL, PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451667544): what about binaryConditionalOperator?

- [ ] **22. [Medium] Follow dataflow framework idioms: match only visited nodes and avoid expensive solver calls.**  
  Dataflow checks have their own conventions for values, origins and flow conditions. Reviewers expert in the framework correct misuse.
  - [@martinboehme, PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1615904315): don't change value of prvalue origin; reflect new info in flow condition
  - [@gribozavr, PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514920873): transfer fn applies to each CFG element; matching nested nodes applies twice


### 6. Naming, module placement and aliases (Medium)

- [ ] **23. [High] Place the check in the module that matches its purpose; new modules need an RFC.**  
  Reviewers debate readability vs misc vs modernize and weigh how widely the module is enabled. The policy requires an RFC for new modules, and new llvm-* checks affect the LLVM tree.
  - [@5chmidti, PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#pullrequestreview-2479857079): misc or readability, not modernize: not necessarily modernization
  - [@PiotrZSL, PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1812758452): Name 'startswith' too narrow if ends_with also supported; suggests modernize-use-starts-ends-with
  - [@PiotrZSL, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451677555): Still thinks this should be a modernize check

- [ ] **24. [High] Name the check precisely after the problem it detects, neither vague nor too narrow.**  
  Names are hard to change later. Reviewers ask for names covering the whole scope, such as ends_with next to starts_with.
  - [@EugeneZelenko, PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3197129265): At least name should be generic now
  - [@PiotrZSL, PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#pullrequestreview-1773628211): Suggests broader name modernize-use-std-copy-fill and covering memset too
  - [@PiotrZSL, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449268998): Name should be readability-use-min-max / use-std-min-max / modernize-use-min-max

- [ ] **25. [Medium] Create renames and moves with rename_check.py so history, links and old-name aliases stay correct.**  
  Hand-edited renames leave broken doc links and misplaced release-note entries, so reviewers ask for the script and for consensus on the new name first.
  - [@carlosgalvezp, PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#issuecomment-3225443493): name too vague; suggests derived-method-shadowing-base-method; use rename_check.py after consensus
  - [@localspook, PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2309268158): because renamed, move release note up for alphabetical order
  - [@localspook, PR #164061 (merged)](https://github.com/llvm/llvm-project/pull/164061#discussion_r2442510007): check the script output: stray duplicated line left behind; was it rename_check.py?

- [ ] **26. [Medium] Add and document aliases (CERT, CppCoreGuidelines, renames) in the right place and direction.**  
  Reviewers expect aliases to be listed in the alias section and in the release notes under the proper heading. Mention the standard rule in the docs.
  - [@carlosgalvezp, PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2767171484): If this is a CERT check, add aliases towards the CERT module
  - [@zeyi2, PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506958535): Document in ReleaseNotes under New check aliases
  - [@vbvictor, PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3179564275): all aliases should be placed to alias section like hicpp

- [ ] **27. [Low] Scaffold with add_new_check.py and verify registrations, CMake and list.rst are consistent and alphabetical.**  
  Hand-written registration produces wrong list.rst entries and unsorted entries, and reviewers infer the script was not used.
  - [@PiotrZSL, PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374586): Wrong check link in list.rst; use add_new_check.py
  - [@5chmidti, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459061209): Sort registration alphabetically in module, as in CMakeLists.txt
  - [@localspook, PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2466730524): add_check.py got overzealous in list.rst entry; verify generated list.rst


### 7. Options and configuration (Medium)

- [ ] **28. [High] Add options only when justified, and keep them minimal.**  
  Reviewers resist options for constants or speculative customization. If the difference is small, extend an existing check's option instead.
  - [@denzor200, PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2094525369): must be option for list of template types and make functions
  - [@PiotrZSL, PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#pullrequestreview-1607880468): Put differences under configuration option of existing check, or separate check
  - [@PiotrZSL, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1452634463): No need for option with header name; copy IncludeInserter from InitVariablesCheck

- [ ] **29. [Medium] Implement options correctly: read in the constructor, write in storeOptions, initialize every field.**  
  Missing storeOptions entries and uninitialized option fields are common review comments. Reuse the shared option helpers where they exist.
  - [@PiotrZSL, PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1417567127): constructor doesn't initialize AllowCastToVoid; support option
  - [@PiotrZSL, PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421366029): IncludeStyle is uninitialized
  - [@vbvictor, PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2213942397): Option storeOptions StaticConstexprString
  - [@whisperity, PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701799422): storeOptions re-serialises parsed input

- [ ] **30. [Low] Name options clearly with unambiguous boolean semantics and document each with type and default.**  
  Defaults should be the setting with 100% correct results. Reviewers check that docs and code agree and that the :option: roles are used.
  - [@PiotrZSL, PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575265174): Option documents size in bytes of trivial types above which they are ignored, default 32
  - [@segoon, PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2351494106): Author explains default strict => no false positives
  - [@vbvictor, PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1966847946): prefer defaults with 100% correct fixes


### 8. Diagnostics and documentation (Medium)

- [ ] **31. [Medium] Write docs that explain the rationale, with accurate formatted examples and limits.**  
  Docs are what users read first. Reviewers ask for the why, correct before/after snippets, a list of the options, and links between complementary checks.
  - [@isuckatcs, PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501118908): Doc must explain why pattern is bad
  - [@NagyDonat, PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705272590): Doc should explain why throwing is problematic
  - [@NagyDonat, PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705483400): Docs of complementary checks should link to each other
  - [@PiotrZSL, PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666441025): Document the options the check has (include style)

- [ ] **32. [Medium] Make diagnostics say what is wrong, why and how to fix it.**  
  Third-party tools often show only the warning text. Merge notes into the message where possible so it stands alone.
  - [@PiotrZSL, PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496412033): Merge note with warning in way what's wrong, how to fix
  - [@PiotrZSL, PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395307835): Point diagnostic at where find/rfind call happens
  - [@NagyDonat, PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705256264): Word 'throwable' means type that can be thrown; wrong here

- [ ] **33. [Medium] Anchor diagnostics at the right source range and use notes, ranges and entities.**  
  Reviewers ask for the diagnostic at the construct that needs changing, with ranges underlined and notes for context.
  - [@vbvictor, PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2534463235): notes help third-party tools that can't show fix-its
  - [@5chmidti, PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835542701): stream source range of both args so underlined
  - [@PiotrZSL, PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501193155): CRTPDeclaration incorrect; argument not used by diag

- [ ] **34. [Low] Add a correctly formatted, alphabetical release note under the right heading.**  
  Duplicates and wrong sections come from bad rebases. Keep the entry to one sentence with no marketing.
  - [@EugeneZelenko, PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2391307734): Duplicated entry; incorrect merge/rebase?
  - [@EugeneZelenko, PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1863721539): Wrong section and format; see New checks section
  - [@PiotrZSL, PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1394382604): No need for 'both readability and performance' in release notes
  - [@vbvictor, PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140922596): format alphabetically

- [ ] **35. [Low] Follow RST formatting and build the docs locally.**  
  Double backticks, directives and examples are checked by reviewers. Build the docs to catch errors.
  - [@vbvictor, PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138642168): Code block works inside option directive; example avoid-do-while
  - [@vbvictor, PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#discussion_r3386527882): 80-column limit no longer enforced in docs; one sentence per line (RFC and CodingStandards)
  - [@EugeneZelenko, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449265903): Enclose std::min and std::max in double back-ticks in release notes

- [ ] **36. [Low] Use the same first sentence in the docs, release note and header comment.**  
  Reviewers compare the three and ask for them to match.
  - [@vbvictor, PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140925087): sync with docs first sentence, identical
  - [@PiotrZSL, PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706838414): "Check if class publicly derive..."; wrap 80
  - [@5chmidti, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459965022): First sentence must be same as in header

- [ ] **37. [Low] Write short, lowercase diagnostics without a trailing period, consistent with sibling checks.**  
  Reviewers compare with existing diagnostics. Use %select for variants and quote constructs with single quotes.
  - [@vbvictor, PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2120889092): Message should say which operator to use; unambiguous for users reading only warnings
  - [@PiotrZSL, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449278667): message format: use `std::max` instead of `<`
  - [@PiotrZSL, PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1987864291): if using 'member' in message use 'member' in name

- [ ] **38. [Low] Add the check to list.rst correctly: alphabetical, with the fix-it marker only if fixes exist.**  
  The marker must match the implementation, and a bad rebase often breaks the file. Regenerate it with the script.
  - [@PiotrZSL, PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414160049): Remove 'Yes' from list.rst and do not provide fixes for this check
  - [@localspook, PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433177725): move up alphabetical; 'Yes' since fixes
  - [@HerrCai0907, PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2322118260): this check does not provide fixit


### 9. Tests (Medium)

- [ ] **39. [High] Test every documented behavior, edge case and variant, including cases that must not warn.**  
  Reviewers read the docs, then look for a test per claim. Missing variants (capture forms, ternaries, macros) are requested again and again.
  - [@denzor200, PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2178162930): negative test: make_tuple with cref must not warn
  - [@vbvictor, PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417631471): test capture syntax forms from cppreference
  - [@PiotrZSL, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449271743): Add test with {} under if and ternary

- [ ] **40. [Medium] Write RUN lines correctly and test every language standard the check supports.**  
  Windows bots and language modes break tests that rely on defaults. A check that emits fixes needs CHECK-FIXES lines.
  - [@njames93, PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685270275): if you emit fixes, you must demonstrate in test with CHECK-FIXES
  - [@localspook, PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433857916): two ways: separate cxx20 file or suffixes with #if guards
  - [@PiotrZSL, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468939293): Add -fno-delayed-template-parsing and -std=c++11-or-later
  - [@denzor200, PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2191882728): Author: requested test becomes obsolete in future

- [ ] **41. [Medium] Add negative tests and mark known gaps with TODO or FIXME comments.**  
  Near-miss code shows the check stays quiet where it should. Documented gaps tell reviewers that the omission is deliberate.
  - [@vbvictor, PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2909880568): Add more near-miss expressions as negatives
  - [@whisperity, PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#issuecomment-2314719701): added deliberately failing tests for missed patterns
  - [@vbvictor, PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2326708501): add test for `long int a = 1L` to check no warning on long literal

- [ ] **42. [Low] Follow lit conventions, reuse shared test headers, and ship tests and docs in the same PR.**  
  Reviewers ask for precise CHECK lines, fix placement and minimal stubs. A single happy-path test does not meet the policy.
  - [@vbvictor, PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#pullrequestreview-3765124166): Keep tests for all standards to protect refactoring
  - [@PiotrZSL, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1452633514): Fixes don't work per line; put right under CHECK-MESSAGES or new line
  - [@zeyi2, PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401690685): CHECK-MESSAGES line offsets


### 10. Process, PR hygiene and code style (Medium)

- [ ] **43. [High] Keep the PR to one change and split follow-ups into separate PRs.**  
  LLVM policy requires incremental development. Reviewers ask for splits and for extra features after the first merge.
  - [@vbvictor, PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#pullrequestreview-3030402445): Could we break this PR into multiple ones? Also repeated visitor methods
  - [@zeyi2, PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#discussion_r3007569903): Propose universal helper; remove notes for now and add as follow-up
  - [@PiotrZSL, PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#pullrequestreview-1759713327): Consider adding ends_with in separate PR after merge

- [ ] **44. [Low] Respond to every review comment, re-request review and ping politely.**  
  The CodeReview policy says all comments must be acknowledged, and you press Re-request review after responding. Pick 2-3 reviewers from clang-tools-extra/Maintainers.md; they are volunteers, so ping once a week at most. After a quick approval on a non-trivial patch, expect to wait about 24 hours before landing. Reviewer scoring ranks this Low because reviewers rarely argue about it, but it is an LLVM policy requirement: do it regardless of the tag.
  - [@vbvictor, PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#issuecomment-4207872070): review shortage; ping once a week
  - [@martinboehme, PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-2133262041): reviews stalled on unaddressed comments
  - [@PiotrZSL, PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#pullrequestreview-1773628211): changes requested: missing tests and many issues, plus naming advice

- [ ] **45. [Low] Run clang-format and keep includes, comments and formatting clean.**  
  Format and include-order comments are cheap to avoid and cost a review round each. Run git clang-format and clang-tidy-diff.py before pushing, and keep to 80 columns.
  - [@zwuis, PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2793467139): wrong include order; CodingStandards include style
  - [@vbvictor, PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2213903866): Do we need all headers? DeclBase.h part of Decl.h; include as little as possible
  - [@EugeneZelenko, PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2947448942): Please run Clang-Format over code
  - [@5chmidti, PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685594625): 80 column limit

- [ ] **46. [Low] Follow LLVM style: auto, const, braces, naming, ADT types and simple code.**  
  Reviewers cite the Coding Standards for auto, braces and naming. Prefer LLVM ADT, avoid dead null checks and duplicate casts, build without warnings and keep contributor names out of source files.
  - [@vbvictor, PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2025640436): Avoid duplicate casts
  - [@EugeneZelenko, PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1394440572): Do not use auto unless type spelled in same statement or iterator
  - [@EugeneZelenko, PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449263251): const auto * since type spelled in same statement

- [ ] **47. [Low] Rebase cleanly, get CI green and write an accurate PR title and description.**  
  Bad rebases corrupt list.rst and release notes. Title and description become the squashed commit message, so update them to match the final change, and leave out @user tags. Push fix-up commits instead of force-pushing during review, use a public email on GitHub (reviewers noticed a noreply merge address), and never force-merge with failing CI.
  - [@PiotrZSL, PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446474565): list.rst incorrectly rebased; run add_new_check.py --update-docs to regenerate
  - [@PiotrZSL, PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#pullrequestreview-1795751279): Change GitHub privacy settings so merge email is not noreply
  - [@vgvassilev, PR #147478 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/147478#issuecomment-3161195092): Asked to update commit message to reflect final changes
  - [@carlosgalvezp, PR #157285 (merged)](https://github.com/llvm/llvm-project/pull/157285#issuecomment-3262614257): Commit title misleading; direction of alias (bugprone to cert) unclear

- [ ] **48. [Low] Self-review the diff and remove unrelated changes and leftovers before requesting review.**  
  Reviewers ask authors to drop unrelated edits, leftovers and unneeded code before they continue. Read your own diff first.
  - [@vbvictor, PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#issuecomment-3508834023): remove unrelated changes and comments to proceed
  - [@zeyi2, PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2645613596): Seems unrelated change; clang-format will lint it
  - [@vgvassilev, PR #147478 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/147478#discussion_r2249638405): Drop unneeded code until it is needed
  - [@vbvictor, PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140927340): sync check name across all files; MakeFunctionToDirect leftover

## Pre-flight checklist

One line per item. Every box must be ticked, or the PR description must say why not.


**Scope and need for the check**

- [ ] (High) 1. Confirm clang-tidy is the right tool: not a Static Analyzer check, a compiler warning, a sanitizer or clang-format territory.
- [ ] (High) 2. Search issues, open and closed PRs and Discourse for earlier attempts, and address why they stalled.
- [ ] (High) 3. Justify the check with a real bug, a style-guide rule or a measured benefit, and own its maintenance cost.
- [ ] (High) 4. Verify that no existing check, option or in-flight PR already covers the pattern.
- [ ] (Medium) 5. Keep checks generic: do not add checks specific to one third-party library or framework.
- [ ] (Medium) 6. Keep the check to one concern with a tight scope; move extra ideas into follow-up checks.

**False positives and real-world validation**

- [ ] (High) 7. Run the check on large real codebases (at least LLVM) and post counts and examples in the PR.
- [ ] (High) 8. Do not warn or rewrite where semantics differ; walk through tricky language cases and legitimate idioms.
- [ ] (High) 9. Prefer false negatives to false positives, avoid noisy heuristics and document the limits.
- [ ] (Medium) 10. Handle unusual layouts, typedefs, aliases, canonical types and inheritance of the target type.

**Fix-its**

- [ ] (High) 11. Make every fix-it compile and preserve behavior; if you cannot guarantee it, demote it to a note.
- [ ] (Medium) 12. Build fix-its from source ranges and lexer utilities, keep edits minimal and handle include insertion with IncludeInserter.
- [ ] (Medium) 13. Decide on purpose whether the check offers a fix-it; if the fix is ambiguous, offer none.

**AI use and reviewer burden**

- [ ] (High) 14. Strip AI artifacts (generated comments, boilerplate, bot noise) and review all generated output yourself.
- [ ] (Medium) 15. Disclose AI assistance in the PR description or commit message, including how much was generated.
- [ ] (Medium) 16. Be able to explain every line, write the PR description yourself, and keep the patch worth more than its review time.

**Matcher and AST correctness**

- [ ] (High) 17. Put predicates in matchers, reuse existing matchers and utilities, and never parse source text by hand.
- [ ] (High) 18. Choose the traversal kind and language guards deliberately, and support C where it applies.
- [ ] (Medium) 19. Handle macros, templates, system headers and implicit code explicitly, and test each.
- [ ] (Medium) 20. Keep matchers and check() cheap: narrow matchers first, early returns, no redundant conditions.
- [ ] (Medium) 21. Cover all relevant AST node kinds and know matcher limits such as else-if nesting and spelled form.
- [ ] (Medium) 22. Follow dataflow framework idioms: match only visited nodes and avoid expensive solver calls.

**Naming, module placement and aliases**

- [ ] (High) 23. Place the check in the module that matches its purpose; new modules need an RFC.
- [ ] (High) 24. Name the check precisely after the problem it detects, neither vague nor too narrow.
- [ ] (Medium) 25. Create renames and moves with rename_check.py so history, links and old-name aliases stay correct.
- [ ] (Medium) 26. Add and document aliases (CERT, CppCoreGuidelines, renames) in the right place and direction.
- [ ] (Low) 27. Scaffold with add_new_check.py and verify registrations, CMake and list.rst are consistent and alphabetical.

**Options and configuration**

- [ ] (High) 28. Add options only when justified, and keep them minimal.
- [ ] (Medium) 29. Implement options correctly: read in the constructor, write in storeOptions, initialize every field.
- [ ] (Low) 30. Name options clearly with unambiguous boolean semantics and document each with type and default.

**Diagnostics and documentation**

- [ ] (Medium) 31. Write docs that explain the rationale, with accurate formatted examples and limits.
- [ ] (Medium) 32. Make diagnostics say what is wrong, why and how to fix it.
- [ ] (Medium) 33. Anchor diagnostics at the right source range and use notes, ranges and entities.
- [ ] (Low) 34. Add a correctly formatted, alphabetical release note under the right heading.
- [ ] (Low) 35. Follow RST formatting and build the docs locally.
- [ ] (Low) 36. Use the same first sentence in the docs, release note and header comment.
- [ ] (Low) 37. Write short, lowercase diagnostics without a trailing period, consistent with sibling checks.
- [ ] (Low) 38. Add the check to list.rst correctly: alphabetical, with the fix-it marker only if fixes exist.

**Tests**

- [ ] (High) 39. Test every documented behavior, edge case and variant, including cases that must not warn.
- [ ] (Medium) 40. Write RUN lines correctly and test every language standard the check supports.
- [ ] (Medium) 41. Add negative tests and mark known gaps with TODO or FIXME comments.
- [ ] (Low) 42. Follow lit conventions, reuse shared test headers, and ship tests and docs in the same PR.

**Process, PR hygiene and code style**

- [ ] (High) 43. Keep the PR to one change and split follow-ups into separate PRs.
- [ ] (Low) 44. Respond to every review comment, re-request review and ping politely.
- [ ] (Low) 45. Run clang-format and keep includes, comments and formatting clean.
- [ ] (Low) 46. Follow LLVM style: auto, const, braces, naming, ADT types and simple code.
- [ ] (Low) 47. Rebase cleanly, get CI green and write an accurate PR title and description.
- [ ] (Low) 48. Self-review the diff and remove unrelated changes and leftovers before requesting review.

## Appendix: raw data

All raw files are kept: the exhaustive catalog [clang-tidy-review-catalog-raw.md](clang-tidy-review-catalog-raw.md), plus the intermediate files in [`data/`](data/) (`parts/`, `refine/clusters.json`, `refine/scores.json`).
