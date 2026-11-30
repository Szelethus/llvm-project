# LLVM policy catalog for clang-tidy patch submission (raw)

Source: `llvm/llvm-project` default branch (`main`), fetched via `gh api repos/llvm/llvm-project/contents/<path>`.

Path notes (the paths in the task description have moved):
- `llvm/docs/DeveloperPolicy.rst`, `CodeReview.rst`, `GitHub.rst`, `CodingStandards.rst`, `Contributing.rst` are now **Markdown (MyST)**: `.md`. The `.rst` paths return 404.
- `clang-tools-extra/docs/ReleaseNotes.rst` is now `clang-tools-extra/docs/ReleaseNotes.md`.
- The AI policy is no longer inside DeveloperPolicy: it was moved to `llvm/docs/AIToolPolicy.md` (DeveloperPolicy `### AI generated contributions` is a pointer only).
- `clang-tools-extra/docs/clang-tidy/Contributing.rst` and `index.rst` are still `.rst`.
- Rendered-doc anchors below are derived from the section headings (Sphinx/MyST slug style); the rendered pages themselves were not fetched.
- The Contributing.rst check doc says the check list lives in `docs/clang-tidy/checks/list.md`.

Base URLs used:
- `GH` = https://github.com/llvm/llvm-project/blob/main/
- Rendered = https://llvm.org/docs/<Name>.html and https://clang.tools.llvm.org / https://clang.llvm.org/extra/clang-tidy/ (clang-tidy docs)

---

# Official LLVM policy requirements

## 1. `llvm/docs/Contributing.md` (Contributing to LLVM)
Doc: https://github.com/llvm/llvm-project/blob/main/llvm/docs/Contributing.md  | Rendered: https://llvm.org/docs/Contributing.html

### Section: How to Submit a Patch (`#how-to-submit-a-patch`)
- C-1. Patch should have a **single commit**, up to date with upstream `origin/main`, and **no merges**.
- C-2. Patch should **include a small unit test**.
- C-3. Patch should conform to the Coding Standards (see CodingStandards.md).
- C-4. Patch should **not contain unrelated changes**.
- C-5. Patch should be an **isolated change**; independent changes go in separate patches.
- C-6. Follow the GitHub review process from there on.
- C-7. Format with `clang-format` before sending; run `git clang-format HEAD~1` to format only the last commit; then `git commit -a` or `git commit --amend -a`.
- C-8. If formatting would obscure the patch intent (e.g. unformatted enum reformatted), put the formatting changes in a **separate commit** within the PR; reviewers may ask for a separate PR. (Easier if the formatting commit comes first.)
- C-9. LLVM uses GitHub Pull Requests for code review.
- C-10. Select suitable reviewers (maintainers of the area, others working in it). Find maintainers in `Maintainers.md` at the project root, e.g. `clang-tools-extra/Maintainers.md`.
- C-11. New contributors who cannot select reviewers should CC them with `@name` in a comment.
- C-12. Ping after one week without comments, with "Ping" in a comment; common courtesy ping rate is **once a week**.
- C-13. After approval, merge yourself; if you lack merge rights, **explicitly ask reviewers to merge on your behalf** (their default assumption is that you can merge).

### Section: For developers to commit changes from Git (`#for-developers-to-commit-changes-from-git`)
- C-14. Use "Squash and merge" in the GitHub UI after approval.
- C-15. Linear-history policy: merge commits are not allowed; rebase before direct push.
- C-16. The "Bypassed rule violations ... buildkite/github-pull-requests" message is just an artifact (not a real warning to act on).
- C-17. Optional pre-push hook: `ln -sf ../../llvm/utils/git/pre-push.py .git/hooks/pre-push`.

(Requirements extracted: 17)

## 2. `llvm/docs/DeveloperPolicy.md`
Doc: https://github.com/llvm/llvm-project/blob/main/llvm/docs/DeveloperPolicy.md  | Rendered: https://llvm.org/docs/DeveloperPolicy.html

### Making and Submitting a Patch (`#making-and-submitting-a-patch`)
- D-1. Patches are submitted to GitHub and reviewed via Pull Requests.
- D-2. **Include a test**; it is "one of the first things a reviewer will ask for".
- D-3. Identify **2-3 individuals** to review; look in the Maintainers file or `git blame`; add `@username` in a PR comment if you cannot add reviewers.
- D-4. Base patches on a **recent commit from `main`** to avoid precommit CI failures from merge conflicts.
- D-5. Release-branch changes: land in `main` first, then follow the backporting instructions.
- D-6. Do **not** add confidentiality/non-disclosure notices to patches (conflict with LLVM licensing; contribution may be excluded).

### Email Addresses (`#email-addresses`)
- D-7. Contributors must have a **public email address associated with GitHub commits**: disable "Keep my email addresses private" (buildbot contacts you by email).

### Code Reviews (`#code-reviews`)
- D-8. LLVM uses code review; see CodeReview.md.

### Maintainers (`#maintainers`)
- D-9. Maintainers are listed in `Maintainers.md` at each project root; they ensure commits get high-quality review. (Relevant for choosing reviewers; no direct submitter requirement.)

### Test Cases (`#test-cases`)
- D-10. Developers are **required to create test cases for any bugs fixed and any new features added**.
- D-11. Feature/regression tests go in the `test` subdirectory of the subproject (clang-tools-extra: `clang-tools-extra/test`).
- D-12. Prefer testing functional changes with `FileCheck` and the tool closest to the code.
- D-13. Subprojects with specific tools (clang `-verify`, clangd `-lit-test`) prefer those over `FileCheck`.
- D-14. Library changes not observable via tools are best tested with **unit tests** in `unittests/`.
- D-15. Test cases must be **targeted**; reduce large inputs (e.g. `llvm-reduce`). "It is not acceptable to place an entire failing program" in the test suite. Keep tests short.
- D-16. Avoid links to resources not available to the entire community (private bug trackers, internal docs); add comments with sufficient context instead.
- D-17. Large integration tests (whole apps, benchmarks) belong in `llvm-test-suite`, not in-tree.

### Release Notes (`#release-notes`)
- D-18. User-facing changes should be added to the project's release notes (author's or reviewer's discretion), **preferably in the same commit**.
- D-19. Triggers listed: adding/removing/modifying command-line options; adding/removing/regrouping a diagnostic; fixing a significant user-facing bug (link the issue); notifying of potentially disruptive changes (in a `Potentially Breaking Changes` section).
- D-20. Reviewers are encouraged to request a release note.

### Quality (`#quality`)
- D-21. Code must adhere to the LLVM Coding Standards.
- D-22. Code must compile cleanly (no errors, **no warnings**) on at least one platform.
- D-23. Bug fixes and new features should include a testcase.
- D-24. Pull requests should **build and pass premerge checks** (first-time contributors need an initial cursory review to run checks).
- D-25. Links in source/test files must point to **publicly available resources** and be used for additional info, not critical context; surrounding comments must provide context.
- D-26. Committer is responsible for fixing problems found later: must compile/pass on stable buildbots; no correctness regressions in llvm-test-suite or major performance regressions; address GitHub Issues resulting from your change; check buildbot emails.
- D-27. Commits violating quality standards may be reverted.

### Commit messages (`#commit-messages`)
- D-28. Not strictly enforced but preferred: commit message communicates briefly *what* and emphasizes *why*; be specific, not vague (example: "Correctly set overflow bits in TargetInfo" vs "bits were not set right").
- D-29. Separate **title and body with a blank line**.
- D-30. Co-authors: use `Co-authored-by:` trailer.
- D-31. Title should be **concise** (long titles frowned on; subject line in emails).
- D-32. For changes restricted to a part of the code, **prefix a tag in square brackets** in the title, e.g. `[SCEV] ...`. (clang-tidy convention in practice: `[clang-tidy] ...`; see survey of PR titles.)
- D-33. Body concise but explanatory with a complete rationale; leave gory details to bug comments/review.
- D-34. Text formatting/spelling follows documentation rules (capitalization, full stop).
- D-35. Fix-on-top-of / revert / reapply commit: include the **hash** of the prior commit.
- D-36. If fixing a GitHub issue, add a reference to the issue (closing keyword, see `{ref}Closing`).
- D-37. Non-public metadata links allowed in commit messages but must not replace a self-explanatory message, and must not appear in code.
- D-38. **Avoid tagging usernames (`@user`) in commits and PR descriptions** (notification spam on cherry-pick/fork).
- D-39. LLVM uses a **squash workflow**: keep the PR description updated during review; GitHub uses only the initial commit message for the PR description; do a final editing pass over the squashed description.
- D-40. Minor violations of commit message guidelines lead to reminders rather than reverts.

### Patch reversion policy (`#patch-reversion-policy`)
- D-41. Reverts are normal and healthy; thank the reverter; follow up in the original commit thread.
- D-42. Revert your own change on serious problems ("revert to green"), buildbot breakage that can't be quickly fixed, a reported failing test case, substantial post-commit feedback, or when asked by another contributor.
- D-43. Reverting commit message should explain why; reapplied commit message should state what problem was addressed and how.
- D-44. Reverter should provide a publicly reproducible test case where possible; revert must be reasonably timely.

### Obtaining Commit Access (`#obtaining-commit-access`)
- D-45. Eligible after **3 or more merged pull requests** (file an issue via the template link); needs **two current contributors** to support.
- D-46. Before commit access, ask someone with access to commit on your behalf and provide the name/email for the Author property.
- D-47. New committers: commit-after-approval everywhere; may commit "obvious" changes without approval (build breakage, reverts of obviously broken patches, docs/comments).
- D-48. Avoid formatting- or whitespace-only changes outside code you will change; separate formatting from functional changes; mark NFC commits clearly as NFC.
- D-49. May commit without approval to parts you maintain/contributed, provided the commit must not break the build ("trust but verify").
- D-50. Multiple or single egregious violations may cause revocation; inactivity for 12 months may revoke access.

### Proposing Major Changes (RFCs) (`#proposing-major-changes-rfcs`)
- D-51. Major changes to how LLVM works need public discussion/consensus (RFC on Discourse) before significant implementation effort.

### Incremental Development (`#incremental-development`)
- D-52. Contributors are **required** to develop large/invasive changes incrementally.
- D-53. **Each change should be kept as small as possible** (simplifies review, lowers chance of negative feedback).
- D-54. Decompose related work into independent sets; agree on the end goal first; independent precursor changes (API cleanup) first.
- D-55. Avoid long-lived branches/forks.

### Making Potentially Breaking Changes (`#making-potentially-breaking-changes`)
- D-56. For deprecations/removals/default-behavior changes: add the "vendors" GitHub team to the review; add info to the `Potentially Breaking Changes` section of the release notes; announce on Discourse Announcements with the `potentially-breaking` label.

### Attribution of Changes (`#attribution-of-changes`)
- D-57. Do **not add contributor names/attributions in source code** ("this code written by ..."); VCS history covers authorship.
- D-58. Do not commit patches authored by others unless they submitted them to the project or you are authorized; use Co-authored-by as needed.

### Bans (`#bans`)
- D-59. No direct contributions from banned individuals; indirect contributions only with full ownership by the submitter; evading a ban leads to a permanent ban.

### Working with the CI system (`#working-with-the-ci-system`)
- D-60. Post-merge testing via Buildbot; if your commit breaks the build, fix ASAP or revert.
- D-61. If someone else's commit blocks you, comment on their review with a link to the broken build.

### AI generated contributions (`#ai-generated-contributions`)
- D-62. Section "has moved into a separate policy document" (AIToolPolicy); see section below.

### Copyright, License, and Patents (`#copyright-license-and-patents`)
- D-63. Contributions are under the Apache 2.0 with LLVM Exceptions license; contributor must have the right to contribute (see also AI policy "Copyright").
- D-64. Do not use embedded "Contributed by" copyright statements in new files (see `#embedded-copyright-or-contributed-by-statements`). Source file headers use the standard license header (see CodingStandards File Headers).

(Requirements extracted: 64)

## 3. `llvm/docs/CodeReview.md` (LLVM Code-Review Policy and Practices)
Doc: https://github.com/llvm/llvm-project/blob/main/llvm/docs/CodeReview.md  | Rendered: https://llvm.org/docs/CodeReview.html

### General Policies (`#general-policies`)
- R-1. Significant changes must be reviewed before being committed (`#what-code-should-be-reviewed`).
- R-2. Developer responsible for a patch must make all necessary review-related changes, including post-commit ones (`#must-code-be-reviewed-prior-to-being-committed`).
- R-3. Strong expectation that authors **respond promptly to post-commit feedback**; failure is cause for revert (`#can-code-be-reviewed-after-it-is-committed`).
- R-4. If a community member asks for a revert over a significant concern, author reverts promptly; recommit generally needs further review.
- R-5. Pre-commit review is on GitHub Pull Requests (`#what-tools-are-used-for-code-review`).
- R-6. RFC required for significant changes (LangRef, Clang language extensions); reviewers can request an RFC for changes with significant user/downstream impact (`#when-is-an-rfc-required`).

### Code-Review Workflow (`#code-review-workflow`)
- R-7. Once sent for review, a patch needs an **explicit approval** before commit. "Do not assume silent approval, or solicit objections to a patch with a deadline."
- R-8. PRs used for purposes other than review: add the `skip-precommit-approval` label.

### Acknowledge All Reviewer Feedback (`#acknowledge-all-reviewer-feedback`)
- R-9. **All reviewer comments must be acknowledged by the patch author.**
- R-10. Suggested changes are expected to be incorporated unless author/other reviewers articulate a good reason, and reviewers agree.
- R-11. If a new revision does not address all feedback, the author **must explicitly state so in a PR comment**.
- R-12. After responding, press **Re-request review**.

### Aim to Make Efficient Use of Everyone's Time (`#aim-to-make-efficient-use-of-everyones-time`)
- R-13. (Reviewer side, informative for authors) reviewers should explain all requested multi-step changes up front; expect "similar change elsewhere" requests to apply across the patch.

### LGTM - How a Patch Is Accepted (`#lgtm-how-a-patch-is-accepted`)
- R-14. Approval of a single reviewer is enough, unless required reviewers are set (then all of them).
- R-15. A reviewer's unqualified LGTM implies they read all prior discussion; qualified approvals ("LGTM, but please wait for @x") must be respected.
- R-16. If feedback arrives after acceptance, use judgement: trivial (typo) can be incorporated; substantial (design) needs further discussion; if unsure, ask the reviewer.
- R-17. Ping after a week if a requested community member hasn't responded: a comment "Ping."
- R-18. If approval comes very quickly, polite to **wait at least 24 hours** (consider weekends/holidays) for non-trivial patches before committing.
- R-19. Final approver should have commit access; every patch should be reviewed by at least one technical expert in the affected area.

### Splitting Requests and Conditional Acceptance (`#splitting-requests-and-conditional-acceptance`)
- R-20. Reviewers may request parts be split out; patches can be accepted conditioned on a follow-up or minor updates; no committed patch should leave the project broken.

### Don't Unintentionally Block a Review (`#dont-unintentionally-block-a-review`)
- R-21. (Reviewer side) state explicitly if you don't intend to block.

### Non-Experts / Experts Should Review Code (`#non-experts-should-review-code`, `#experts-should-review-code`)
- R-22. Authors are encouraged to treat reviewer questions as a prompt to **re-examine readability** and add comments/tests.
- R-23. A relevant maintainer with no other expert reviewing must arrange or perform the review.

### Code Reviews, Speed, and Reciprocity (`#code-reviews-speed-and-reciprocity`)
- R-24. Ways to speed up: review others' patches; ping (urgent: every couple of days with reasons; not urgent: **one week**); ask on Discord; **split into smaller patches** (use "[N/M]" in titles for series).
- R-25. Developers should participate as both reviewers and authors (reciprocity).

### Upstreaming Changes to LLVM (`#upstreaming-changes-to-llvm`)
- R-26. When upstreaming others' code: check with the original authors and licensing; attribute with multiple authors in the commit; invite original authors to review; an LGTM from a co-author is not approval to land.

(Requirements extracted: 26)

## 4. `llvm/docs/GitHub.md` (LLVM GitHub User Guide)
Doc: https://github.com/llvm/llvm-project/blob/main/llvm/docs/GitHub.md  | Rendered: https://llvm.org/docs/GitHub.html

### Before your first PR (`#before-your-first-pr`)
- G-1. Set a valid (public) email address on your GitHub account.

### Creating Pull Requests (`#creating-pull-requests`)
- G-2. A PR should generally contain **one self-contained commit** initially; separate PRs for multiple changes.
- G-3. Create a local branch per commit; push to your fork; open the PR from the fork (`gh pr create` works; let it create a fork).
- G-4. GitHub uses the first commit-message line truncated at **72 characters** as PR title; reword if truncated.

### Updating Pull Requests (`#updating-pull-requests`)
- G-5. Update the PR by pushing additional "fix up" commits; **avoid force-pushing** during review (preserves comment context).
- G-6. If you create fixup/merge commits you must squash-and-merge and use the PR title and description as the commit message.
- G-7. Verify with `git remote -v` that you push to your fork.

### Rebasing Pull Requests and Force Pushes (`#rebasing-pull-requests-and-force-pushes`)
- G-8. In general avoid rebase + force-push during review; to sync with main, update the branch instead (note: Update Branch creates a merge commit).
- G-9. After approval, rebase to avoid merge conflicts when landing; use `--force-with-lease` when collaborating.

### Approvals (`#approvals`)
- G-10. Must have the required approvals before merging.

### Landing your change (`#landing-your-change`)
- G-11. **PR title and description must describe the final changes**; they become the squashed commit title/message (commit titles in the PR are not used).
- G-12. Only "Squash and merge" is allowed (`gh pr merge --squash --delete-branch`); `--rebase`/`--merge` not permitted.
- G-13. Contributors without write access should ask a reviewer to click merge.
- G-14. Resolve merge conflicts via `git fetch upstream && git rebase upstream/main`, rebuild and retest, then one final force push.

### Pre-merge Continuous Integration (CI) (`#pre-merge-continuous-integration-ci`)
- G-15. CI checks are not strictly mandatory, but **do not force-merge with clear test failures linked to your change**.

### Problems After Landing Your Change (`#problems-after-landing-your-change`)
- G-16. You will be notified of post-landing breakage; expected to help fix (see also D-26).

### Example PR with GitHub CLI / git (`#example-pull-request-with-github-cli`)
- G-17. Run clang-format and the tests before committing; use a good commit message; re-run tests after rebasing.

(Requirements extracted: 17)

## 5. `llvm/docs/CodingStandards.md` (relevant to clang-tidy check code)
Doc: https://github.com/llvm/llvm-project/blob/main/llvm/docs/CodingStandards.md  | Rendered: https://llvm.org/docs/CodingStandards.html

### Languages, Libraries, and Standards
- S-1. Code is **C++17** unless documented otherwise; avoid vendor-specific extensions; stay within host-toolchain support (`#c-standard-versions`).
- S-2. Prefer LLVM support libraries/standard library over custom data structures; prefer `llvm::DenseMap`/`llvm::SmallVector` over `std::map`/`std::vector` where appropriate; avoid I/O streams (use `raw_ostream`) (`#c-standard-library`).
- S-3. Python code (e.g. scripts, lit helpers): PEP 8, formatted with **black** (23.x) via `darker` for changed lines only (`#python-version-and-source-code-formatting`).

### Source Code Formatting (`#source-code-formatting`)
- S-4. Comments written as English prose with proper capitalization and punctuation; describe *what* and *why*, not micro-level *how* (`#commenting`).
- S-5. Every source file should have the standard license header (`Part of the LLVM Project ... SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception`) plus a `\file` doxygen comment (`#file-headers`).
- S-6. Header guards: all-caps path with `_` separators, e.g. `LLVM_ANALYSIS_UTILS_LOCAL_H` (`#header-guard`). (For clang-tidy checks: `LLVM_CLANG_TOOLS_EXTRA_CLANG_TIDY_<MODULE>_<NAME>CHECK_H`, per generated skeleton; not stated in the fetched text.)
- S-7. Non-trivial classes need a doxygen comment block; methods/functions documented, including edge cases (`#class-overviews`, `#method-information`).
- S-8. Prefer `//` and `///` comments; `/* */` only in listed cases such as `/*Param=*/nullptr` argument annotations (`#comment-formatting`).
- S-9. **Error/warning/diagnostic messages**: succinct correct English, start with lowercase letter, **no trailing period**; applies to clang-tidy as well unless the project has a consistent different style (`#error-and-warning-messages`). (Directly relevant to `diag()` text.)
- S-10. `#include` order: main module header, local/private headers, LLVM project headers (most specific first), system headers; each group sorted lexicographically (`#include-style`).
- S-11. **80-column limit** for code (`#source-code-width`).
- S-12. **Documentation files are not limited to 80 columns: one sentence per line** (`#source-code-width`). (Relevant for check `.rst` docs.)
- S-13. Prefer spaces to tabs; no trailing whitespace (`#whitespace`).

### Language and Compiler Issues (`#language-and-compiler-issues`)
- S-14. Treat compiler warnings like errors; fix or suppress with small code change (e.g. `if ((V = getValue()))`) (`#treat-compiler-warnings-like-errors`).
- S-15. Write portable code (`#write-portable-code`).
- S-16. **No RTTI or exceptions**; use LLVM `isa<>/cast<>/dyn_cast<>` (`#do-not-use-rtti-or-exceptions`).
- S-17. Prefer C++-style casts; exceptions: `(void)` to suppress unused warnings (use `[[maybe_unused]]` if used only in `assert`), integral functional casts (`#prefer-c-style-casts`).
- S-18. No static constructors (`#do-not-use-static-constructors`).
- S-19. Avoid pointers in global/static constants (`#avoid-pointers-in-globalstatic-constants`).
- S-20. `class` vs `struct` use per access/invariants (`#use-of-class-and-struct-keywords`).
- S-21. Do not use braced initializer lists to call a constructor (`#do-not-use-braced-initializer-lists-to-call-a-constructor`).
- S-22. Use `auto` **only if it makes the code more readable** (obvious types like `cast<Foo>(...)`, iterators) (`#use-auto-type-deduction-to-make-code-more-readable`).
- S-23. Beware unnecessary copies with `auto`: use `auto &`/`const auto &` for values and `auto *` for pointers unless a copy is needed (`#beware-unnecessary-copies-with-auto`).
- S-24. Beware non-determinism from pointer ordering and unstable `std::sort` of equal elements (`#beware-of-non-determinism-due-to-ordering-of-pointers`, `#beware-of-non-deterministic-sorting-order-of-equal-elements`).

### Style Issues (`#style-issues`)
- S-25. Headers self-contained (`#self-contained-headers`); `#include` as little as possible (`#include-as-little-as-possible`); keep internal headers private (`#keep-internal-headers-private`); respect library layering (`#library-layering`).
- S-26. Use namespace qualifiers to define previously declared symbols (`#use-namespace-qualifiers-to-define-previously-declared-symbols`).
- S-27. Use **early exits and `continue`** to simplify code (`#use-early-exits-and-continue-to-simplify-code`).
- S-28. Don't use `else` after a `return` (`#dont-use-else-after-a-return`).
- S-29. Turn predicate loops into predicate functions (`#turn-predicate-loops-into-predicate-functions`).
- S-30. Name types, functions, variables, enumerators properly (types: `UpperCamelCase`, variables: `UpperCamelCase` noun, functions: `lowerCamelCase` verb phrases) (`#name-types-functions-variables-and-enumerators-properly`).
- S-31. Assert liberally, with messages (`#assert-liberally`).
- S-32. No `using namespace std` (`#do-not-use-using-namespace-std`).
- S-33. Provide a virtual method anchor for classes in headers (`#provide-a-virtual-method-anchor-for-classes-in-headers`).
- S-34. No `default:` label in fully covered switches over enumerations (`#dont-use-default-labels-in-fully-covered-switches-over-enumerations`).
- S-35. Use range-based `for` loops; don't re-evaluate `end()` each iteration (`#use-range-based-for-loops-wherever-possible`, `#dont-evaluate-end-every-time-through-a-loop`).
- S-36. `#include <iostream>` is forbidden; use `raw_ostream`; avoid `std::endl` (`#include-iostream-is-forbidden`, `#use-raw-ostream`, `#avoid-stdendl`).
- S-37. Don't use `inline` when defining a function in a class definition (`#dont-use-inline-when-defining-a-function-in-a-class-definition`).
- S-38. Spaces before parentheses for control-flow keywords (`if (`) but not function calls (`#spaces-before-parentheses`); prefer preincrement (`#prefer-preincrement`).
- S-39. No namespace indentation (`#namespace-indentation`).
- S-40. **Restrict visibility**: use anonymous namespaces/`static` for file-local helpers, keep anonymous namespaces small, only declarations of classes in them (`#restrict-visibility`).
- S-41. **Don't use braces on simple single-statement bodies** of if/else/loops (`#dont-use-braces-on-simple-single-statement-bodies-of-ifelseloop-statements`).
- S-42. Use Unix line endings for files (`#use-unix-line-endings-for-files`).

(Requirements extracted: 42; S-24..S-42 summarize headings, details not individually re-read)

## 6. `clang-tools-extra/docs/clang-tidy/Contributing.rst` ("Getting Involved")
Doc: https://github.com/llvm/llvm-project/blob/main/clang-tools-extra/docs/clang-tidy/Contributing.rst  | Rendered: https://clang.llvm.org/extra/clang-tidy/Contributing.html

### Intro / tooling
- T-1. Use `add_new_check.py` to create a new check (class, CMake registration, lit test, doc file, list entry, release note stub); "recommended way of adding new checks" (`#writing-a-clang-tidy-check`).
- T-2. Checks default to C++-only; use the `--language` option of `add_new_check.py` for other language options; implement `isLanguageVersionSupported` accordingly.

### Choosing the Right Place for your Check (`#choosing-the-right-place-for-your-check`)
- T-3. Decide between Clang diagnostic (generic, bug-like patterns, extremely low false-positive rate), Clang Static Analyzer check (needs control-flow analysis) and clang-tidy check (linter-style, coding-style, readability).

### Preparing your Workspace (`#preparing-your-workspace`)
- T-4. Build with `clang` and `clang-tools-extra` enabled; install Sphinx and enable it so check docs can be built (`docs-clang-tools-html`).

### Writing a clang-tidy Check
- T-5. Read the LLVM Coding Standards; code reviews are done via LLVM GitHub.
- T-6. Choose the right **module** (performance, readability, bugprone, modernize, ...) and name; check names follow `<module>-<name>`.
- T-7. Constructor must forward `Name` and `Context` to `ClangTidyCheck`.
- T-8. Use `registerMatchers`/`check` for AST-level checks or `registerPPCallbacks` for preprocessor-level.
- T-9. Consider the Transformer library (`TransformerClangTidyCheck`, `RewriteRule`) unless low-level source location manipulation is needed (`#using-the-transformer-library`).

### Check development tips (`#check-development-tips`)
- T-10. Develop incrementally: write test, prototype matchers with `clang-query`, capture in `registerMatchers`, emit diagnostics/fix-its in `check`, add `CHECK-MESSAGES`/`CHECK-FIXES`, build `check-clang-tools`, repeat (`#developing-your-check-incrementally`).
- T-11. Use private matchers for aspects not covered by public matchers, and unit-test helper code (`ClangTidyTests` target) (`#creating-private-matchers`, `#unit-testing-helper-code`).

### Making your check robust (`#making-your-check-robust`)
- T-12. Torture-test with edge cases: **header files, macros, template classes, template specializations** containing matched code.
- T-13. Validate fix-its apply properly to headers with `clang-tidy` (manual step).
- T-14. Test on both **Windows and Linux** newline styles: use the file's EOL style (`SourceManager::getBufferData(FileID).detectEOL()`), do not hard-code `\n`.
- T-15. Watch for high false-positive rates; provide mechanisms to manage them: a code pattern that silences the diagnostic (e.g. explicit cast to `void`) and/or **check configuration options**.
- T-16. Run the check on a large code base (LLVM/Clang); a larger corpus gives the community more confidence in the false-positive rate. LLVM itself may be insufficient.
- T-17. Use configuration options to allow opt-in aggressive behavior, not burdening the common high-confidence case.

### Documenting your check (`#documenting-your-check`)
- T-18. Check has docs file, entry in list of checks, and release notes entry (generated by `add_new_check.py`).
- T-19. Have a **concise single-sentence summary** repeated in release notes, first sentence of doxygen comment in header, and first sentence of check docs.
- T-20. **Avoid the phrase "this check"** in the summary and docs.
- T-21. If related to a published guideline (C++ Core Guidelines, SEI CERT, ...) or style guide, **link relevant sections** in the doc.
- T-22. **Checks referencing MISRA or AUTOSAR directly are not accepted** (legal/license); generic overlapping checks are fine if they don't claim or link to MISRA/AUTOSAR rules.
- T-23. Provide enough examples of diagnostics and fix-its so users understand what happens; document exceptions and limitations thoroughly.
- T-24. Build `docs-clang-tools-html` and verify the check shows correctly in release notes and the list of checks, with correct formatting.

### Registering your Check (`#registering-your-check`)
- T-25. Register under a distinct name in the module's `addCheckFactories`; new modules need `ClangTidyModuleRegistry` registration and anchor/force-linker entries (only when creating a new module).

### Configuring Checks (`#configuring-checks`)
- T-26. Options are read via `Options.get<Type>("Name", Default)` in the constructor and **must be exposed via an override of `storeOptions`** (`Options.store(...)`).

### Testing Checks (`#testing-checks`)
- T-27. Run `ninja check-clang-tools`; use lit tests with `check_clang_tidy.py` (or unit tests for complex replacements).
- T-28. Use `CHECK-MESSAGES:` and `CHECK-FIXES:`; if `CHECK-MESSAGES:` is used every warning/error in the file must have an associated CHECK; use `CHECK-NOTES:` to also verify all notes.
- T-29. Make CHECK lines **as specific as possible**: use `[[@LINE+X]]`/`[[@LINE-X]]` and distinct function/variable names.
- T-30. `CHECK-FIXES:` can verify code was not modified by fix-its.
- T-31. For multiple scenarios in one file use `-check-suffix(es)=` and correspondingly suffixed `CHECK-MESSAGES-<SUFFIX>`/`CHECK-FIXES-<SUFFIX>` directives.
- T-32. The `-std=` flag supports `-or-later`/`-or-earlier`; default is `c++11-or-later`(C++) / `c99-or-later` (C); **prefer `-std=<minimum>-or-later`** unless behavior applies to a specific standard only.
- T-33. Be aware of macro/template pitfalls: meaning differs per expansion/instantiation; duplicate (slightly different) warnings per instantiation; replacements in macro bodies/templates can break other expansions. Test these.
- T-34. Place multi-file test inputs in a check-named subdirectory under the module's `Inputs` directory; use `checkers/Inputs/Headers` simulated system headers (`%clang_tidy_headers`) for system header interaction.

### Submitting a Pull Request (`#submitting-a-pull-request`)
- T-35. Run `clang-tidy` (via `clang-tidy-diff.py` on staged changes: `git diff --staged -U0 | ./clang-tools-extra/clang-tidy/tool/clang-tidy-diff.py -j $(nproc) -path build/ -p1 -only-check-in-db`) and `git clang-format` on your changes before submitting (encouraged, not CI-enforced).
- T-36. Use judgement on clang-tidy warnings (may be false positives); discuss in the PR if unsure.

### Running clang-tidy on LLVM (`#running-clang-tidy-on-llvm`)
- T-37. Test a check by running it on LLVM/Clang with `run-clang-tidy.py -checks=-*,<your-check>`, `-header-filter`, `-fix`, etc.

### On checks profiling (`#on-checks-profiling`)
- T-38. `-enable-check-profile` / `-store-check-profile` can be used to measure the performance of the check.

(Requirements extracted: 38)

## 7. `clang-tools-extra/docs/ReleaseNotes.md` (conventions; path moved from `.rst`)
Doc: https://github.com/llvm/llvm-project/blob/main/clang-tools-extra/docs/ReleaseNotes.md  | Rendered: https://clang.llvm.org/extra/ReleaseNotes.html
(Also `clang-tools-extra/docs/ReleaseNotesTemplate.txt` exists: the file header says to modify both `ReleaseNotes.md` and `ReleaseNotesTemplate.txt` when changing sections permanently.)

- N-1. Add new checks under `### Improvements to clang-tidy` -> `#### New checks`, in **alphabetical order** by full check name (observed order: bugprone, llvm, modernize, performance, portability, readability).
- N-2. Entry format:
  ```
  - New {doc}`<module>-<name>
    <clang-tidy/checks/<module>/<name>>` check.

    <One-sentence summary>
  ```
  (Observed in file; summary starts with a verb such as "Warns about", "Detects", "Finds", "Replaces".)
- N-3. Changes to existing checks go under `#### Changes in existing checks` as `- Improved {doc}`...` check by ...` entries, alphabetical by check (observed).
- N-4. New aliases go under `#### New check aliases`; removed checks under `#### Removed checks`; other tool improvements in the preceding bullets of that section (observed section headings).
- N-5. Potentially breaking changes go under `### Potentially Breaking Changes`.
- N-6. Release-note summary sentence must match the first sentence of the check documentation (Contributing.rst T-19).
- N-7. Bug fixes with user impact should link the issue (DeveloperPolicy D-19; observed format `([#206875](https://github.com/llvm/llvm-project/issues/206875))`).
- N-8. Write MyST style: line-wrapped paragraphs, `{doc}` roles for check links, backticks for code.

(Requirements extracted: 8; N-1..N-5 and N-8 derived from observing current file content, N-6/7 from other docs)

## 8. `clang-tools-extra/docs/clang-tidy/index.rst`
Doc: https://github.com/llvm/llvm-project/blob/main/clang-tools-extra/docs/clang-tidy/index.rst  | Rendered: https://clang.llvm.org/extra/clang-tidy/

- I-1. Check names use the group prefix from the documented table of name prefixes (`abseil-`, `altera-`, `android-`, ... `#checks-groups-table`); a new check must use an existing module prefix.
- I-2. Check selection is by glob (`-checks=`); name must work with `-list-checks` and glob negation (do not collide in naming).
- I-3. Provide a check-specific suppression mechanism if reasonable (e.g. re-init after move, explicit cast) (`#suppressing-undesired-diagnostics`); otherwise generic `NOLINT`, `NOLINTNEXTLINE`, `NOLINTBEGIN/NOLINTEND` apply automatically.
- I-4. `NOLINT` applies to the same line only; `NOLINTBEGIN`/`NOLINTEND` must be paired with matching arguments, or `clang-tidy-nolint` is raised. Tests should not break these semantics.
- I-5. Explain the motivation in NOLINT comments (`// NOLINT: reason`) in code you add, as the doc recommends.

(Requirements extracted: 5)

---

# AI-assisted contributions policy

Document: https://github.com/llvm/llvm-project/blob/main/llvm/docs/AIToolPolicy.md  | Rendered: https://llvm.org/docs/AIToolPolicy.html (the policy's own handling text links this URL; anchors derived from headings)
Pointer from DeveloperPolicy: https://github.com/llvm/llvm-project/blob/main/llvm/docs/DeveloperPolicy.md (`#ai-generated-contributions`).

## Policy (`#policy`)
- AI-1. Any tools allowed, but "there must be a **human in the loop**."
- AI-2. "Contributors must read and review all AI-generated code or text before they ask other project members to review it."
- AI-3. The contributor "is always the author and is fully accountable for their contributions."
- AI-4. Be confident the contribution quality justifies "scarce maintainer time"; contributors must be "able to answer questions about their work" during review.
- AI-5. New contributors should "**start with small contributions**" they can fully understand.
- AI-6. Paraphrase: passing maintainer feedback straight to an AI "doesn't help anyone grow" and is unsustainable for the community.
- AI-7. Contributors must "be transparent and **label contributions that contain substantial amounts of tool-generated content**" in PR description, commit message, or wherever authorship is indicated; example trailer: `Assisted-by: <name of code assistant>`.
- AI-8. Scope: code (PRs), RFCs/design proposals, issues/security vulnerability reports, and comments/feedback on pull requests.

## Details (`#details`)
- AI-9. Strongly recommended: write **PR descriptions yourself** (tools only for translation/copy-editing), explaining motivation, implementation approach, expected impact, and open questions "to the same extent as" a non-AI contribution.
- AI-10. Banned: agents that "take action in our digital spaces without human approval" (example: GitHub `@claude` agent).
- AI-11. Banned: automated review tools that publish comments without human review; opt-in review tools that keep a human in the loop are acceptable.
- AI-12. Acceptable: AI-generated documentation that the contributor manually reviews for correctness, edits, then posts.
- AI-13. "Using AI tools to fix issues labelled as 'good first issues' is forbidden."

## Extractive Contributions (`#extractive-contributions`)
- AI-14. Unreviewed AI output sent to maintainers "extracts" work from them in design/code review: an "extractive contribution".
- AI-15. **Golden rule**: "a contribution should be worth more to the project than the time it takes to review it."
- AI-16. Reducing a change's size or complexity, or increasing its usefulness to the community, are "the best ways to make a change less extractive"; the judgement is left to maintainers.
- AI-17. Project welcomes new contributors and automatically posts a greeting comment on new contributors' PRs; reviewing new contributors' work is encouraged.

## Handling Violations (`#handling-violations`)
- AI-18. If maintainers judge non-compliance, they paste a standard response: "This PR doesn't appear to comply with our policy on tool-generated content, and requires additional justification for why it is valuable enough to the project for us to review it."
- AI-19. Off-track issues/PRs may get the **`extractive` label** to help prioritization.
- AI-20. If the contributor fails to make the change meaningfully less extractive, maintainers escalate to moderation/admins to lock the conversation.

## Copyright (`#copyright`)
- AI-21. Contributors must ensure they have the right to contribute under the license; "Using AI tools to regenerate copyrighted material does not remove the copyright."
- AI-22. Contributions found violating the policy "will be removed just like any other offending contribution."

## Exceptions (`#exceptions`)
- AI-23. Single exception: the Bazel-fixer bot (project council RFC); any future exception is judged individually on whether it is useful or extracts maintainer work.

## Examples (`#examples`)
- AI-24. Good examples: a PR including an Alive2 proof (https://github.com/llvm/llvm-project/pull/142869); generated documentation reviewed by a human before posting (https://discourse.llvm.org/t/searching-for-gsym-documentation/85185/2).

(Rules extracted: 24)

---

# Per-document requirement counts
- llvm/docs/Contributing.md: 17
- llvm/docs/DeveloperPolicy.md: 64
- llvm/docs/CodeReview.md: 26
- llvm/docs/GitHub.md: 17
- llvm/docs/CodingStandards.md: 42 (S-24 onward summarized from headings)
- clang-tools-extra/docs/clang-tidy/Contributing.rst: 38
- clang-tools-extra/docs/ReleaseNotes.md: 8
- clang-tools-extra/docs/clang-tidy/index.rst: 5
- llvm/docs/AIToolPolicy.md (AI policy): 24
