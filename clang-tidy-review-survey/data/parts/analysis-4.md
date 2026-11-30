# Analysis fragment 4 (shard 4: 30 PRs)

PRs covered: #66139, #73119, #76365, #78028, #80541, #84166, #89925, #91951, #99713, #106061, #109403, #114244, #121291, #130297, #136823, #156763, #160150, #162012, #164566, #167158, #173669, #175342, #177315, #179467, #182027, #186597, #190580, #194807, #210554, #229998


## 1. Check naming, module placement, aliases


### Name checks consistently: use `-std-` prefix for std-type checks; drop needless `-param`

- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#pullrequestreview-3827243287) — @localspook **[REGULAR]** — suggests modernize-use-std-span; '-std' is how similar checks are named
- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#issuecomment-3930433067) — @vbvictor **[REGULAR]** — +1 on removing `-param` from name

### Aliases: move to dedicated alias section in list.rst, as hicpp does

- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3179564275) — @vbvictor **[REGULAR]** — all aliases should be placed to alias section like hicpp

### Moving/renaming a check between modules: keep alias, update docs, list.rst and tests

- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#pullrequestreview-4254724615) — @zeyi2 **[REGULAR]** — LGTM with a nit after rename misc/google aliases

### Prefer a separate derived check over alias when options must not be user-configurable

- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#pullrequestreview-1746105179) — @PiotrZSL **[REGULAR]** — consider separate check instead of alias so function list is not configurable
- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1403162121) — @PiotrZSL **[REGULAR]** — not a fan of such aliases; should be new checks inheriting from a base
- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#issuecomment-1824519762) — @PiotrZSL **[REGULAR]** — derive from original check; --dump-config must not show configurable function list

### List new check in list.rst under checks, not aliases, unless it is an alias

- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1403162978) — @PiotrZSL **[REGULAR]** — added as new check not alias; aliases listed below, confusing

### Register module options in getModuleOptions

- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1403157955) — @PiotrZSL **[REGULAR]** — move this to getModuleOptions

### Check language applicability: C as well as C++ (do not restrict to C++ needlessly)

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#pullrequestreview-1826161041) — @HerrCai0907 **[REGULAR]** — LGTM, but this check is available for C also

### Pick the right module: stylistic-preference checks go in readability, not modernize

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#pullrequestreview-2189913507) — @carlosgalvezp **[REGULAR]** — not a modernize check; both styles valid; fits readability
- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685272861) — @PiotrZSL **[REGULAR]** — modernize check shouldn't remove comments, should transform

### Generalize check scope/naming when design can go both directions (comment-style)

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#pullrequestreview-2189913507) — @carlosgalvezp **[REGULAR]** — make it readability-comment-style enforcing either style

### Add check and alias entries to list.rst

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#pullrequestreview-2264347153) — @nicovank **[REGULAR]** — add check and alias entries to list.rst

### Choose a check name that reflects its full scope (not only sizeof)

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#pullrequestreview-2264347153) — @nicovank **[REGULAR]** — name isn't only sizeof; suggests suspicious-pointer-scaling-arithmetic

### Choose the right module (readability vs bugprone vs performance)

- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3053810931) — @unterumarmung **[REGULAR]** — wonders if it should be bugprone check
- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3053946267) — @localspook **[REGULAR]** — or even performance since removes copies
- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3067802605) — @localspook **[REGULAR]** — performance probably not main concern in error path

### Check name should reflect existing issue/naming (yoda conditions)

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#issuecomment-3539027623) — @denzor200 **[REGULAR]** — considered renaming to avoid-yoda-conditions; withdrawn since configurable

### Place checks in the module matching intent (portability vs google); aliases can come later

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#issuecomment-3251631949) — @nicovank **[REGULAR]** — can go straight into portability; links related PR #146970
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#issuecomment-3271736361) — @carlosgalvezp **[REGULAR]** — could go there and alias to google
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#issuecomment-3271788358) — @vbvictor **[REGULAR]** — weak +1 portability-avoid-long-double; alias can be added later
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#issuecomment-3271814104) — @nicovank **[REGULAR]** — fine for parity with google-runtime-int
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#pullrequestreview-3202801185) — @vbvictor **[REGULAR]** — LGTM minus open portability question, not blocking

### Name check source files after the check name (RuntimeFloatCheck.cpp)

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2325703779) — @vbvictor **[REGULAR]** — files named after check name; hard to find IntegerTypesCheck
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2326023396) — @brenfwd — author: keep consistent with existing, rename in another PR
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2326706372) — @vbvictor **[REGULAR]** — don't see benefit of keeping consistent with wrong names

### Deprecation of a module: announce deprecation in docs with removal release

- [PR #162012 (merged)](https://github.com/llvm/llvm-project/pull/162012#discussion_r2415116799) — @vbvictor **[REGULAR]** — zircon-temporary-objects deprecated, will be removed in 24th release

### Rename checks to clear, descriptive names matching source standard

- [PR #164566 (merged)](https://github.com/llvm/llvm-project/pull/164566#issuecomment-3431271323) — @vbvictor **[REGULAR]** — bugprone-mutating-copy unclear; use bugprone-copy-constructor-mutates-argument per cert docs

### Keep registrations in the module file in alphabetical order

- [PR #164566 (merged)](https://github.com/llvm/llvm-project/pull/164566#discussion_r2485065914) — @vbvictor **[REGULAR]** — out of order, please fix

### Resolve merge conflicts before approval

- [PR #164566 (merged)](https://github.com/llvm/llvm-project/pull/164566#pullrequestreview-3409065813) — @vbvictor **[REGULAR]** — LGTM if conflicts are resolved

### Check names: use precise, consistent terms (field vs member variable) and reflect scope (this/bind/lambda)

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1985422707) — @denzor200 **[REGULAR]** — suggests bugprone-capturing-this-by-field name
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1987859270) — @PiotrZSL **[REGULAR]** — not sure about name; proposes alternatives
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1987864291) — @PiotrZSL **[REGULAR]** — if using 'member' in message use 'member' in name
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988106960) — @denzor200 **[REGULAR]** — votes capturing-this-in-field since std::bind has same problem
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1990389187) — @HerrCai0907 **[REGULAR]** — class member variable is most suitable word
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1990396797) — @HerrCai0907 **[REGULAR]** — proposes capturing-this-in-member-variable; highlight member holding this

### Aliases: add CERT alias when check implements a CERT rule (and handle partial coverage)

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#pullrequestreview-3652689771) — @carlosgalvezp **[REGULAR]** — since this is a CERT check, add alias to that module
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-3742998845) — @balazske — is alias right if rule only partially covered?
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-3854554803) — @NagyDonat **[REGULAR]** — new cert-dcl56-cpp enabling both checks, in follow-up commit
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-3855344563) — @vbvictor **[REGULAR]** — no precedent for alias for combination of checks; would need registration changes

### Keep lists in alphabetical order (module registration, CMake, list.rst)

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1903608004) — @EugeneZelenko **[REGULAR]** — alphabetical order in module

### Reconsider the check name (bugprone-sprintf-argument-overlap)

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835547995) — @nicovank **[REGULAR]** — suggests name bugprone-sprintf-argument-overlap

### Naming: avoid names that are too generic; choose precise, discoverable one

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#pullrequestreview-2524979835) — @PiotrZSL **[REGULAR]** — name too generic; lists alternatives
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2564865142) — @vbvictor **[REGULAR]** — author renamed check
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#pullrequestreview-2619384715) — @PiotrZSL **[REGULAR]** — better name readability-ambiguous-smartptr-reset-call
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2663802913) — @vbvictor **[REGULAR]** — renamed check

### Check names must describe the behaviour ("virtual arithmetic" is not a thing)

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#issuecomment-2108034627) — @carlosgalvezp **[REGULAR]** — no such thing as virtual arithmetic; prefer long descriptive name
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#issuecomment-2108039177) — @carlosgalvezp **[REGULAR]** — alternative bugprone-pointer-arithmetic-base-class
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2052963168) — @PiotrZSL **[REGULAR]** — had to open PR to find out what it does; name concern
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#issuecomment-2108058782) — @PiotrZSL **[REGULAR]** — bugprone-pointer-arithmetic-on-polymorphic-object fine
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2084424145) — @Discookie — renamed as requested

### Check generalizing an llvm- check into misc: reuse naming from llvm-header-guard

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2767949393) — @thorsten-klein — author used same naming as llvm-header-guard
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2715751365) — @zeyi2 **[REGULAR]** — general-purpose version of llvm-header-guard needs self-contained docs

### Choose a generic name when scope is expected to grow (use-std-move) and add options later

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#pullrequestreview-3758544408) — @zwuis **[REGULAR]** — prefer more generic names like performance-use-std-move
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#pullrequestreview-3763066901) — @vbvictor **[REGULAR]** — in favour of more general name
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3862729521) — @vbvictor **[REGULAR]** — general name fine; options like WarnOnCopyAssign later

### Tests/ReleaseNotes alphabetical; list.rst "Yes" only when fixes exist

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578095804) — @PiotrZSL **[REGULAR]** — move to line 119 alphabetical order

### Check name: use "avoid-" prefix consistent with siblings; match title underline

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2376856158) — @vbvictor **[REGULAR]** — should be avoid-default-lambda-capture like other Avoid* checks
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2376525668) — @EugeneZelenko **[REGULAR]** — doc title readability-default-lambda-capture
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379507984) — @EugeneZelenko **[REGULAR]** — doc title readability-avoid-default-lambda-capture

### Module placement: bugprone is the most critical category; style-opinion checks go to readability

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#pullrequestreview-3261059164) — @HerrCai0907 **[REGULAR]** — not bugprone: default capture is common usage; put in readability
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3328384716) — @jjmarr-amd — author fine moving to readability; didn't know unwritten rule

### Keep registrations alphabetical in module file

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433269133) — @localspook **[REGULAR]** — ReadabilityTidyModule alphabetical order

## 2. Belongs in clang-tidy vs static analyzer vs compiler warning (scope/need/duplication of existing checks)


### Check whether a false-positive-prone check can be made usable without a user-supplied list; otherwise it may be dropped

- [PR #78028 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/78028#issuecomment-1890431751) — @maflcko — author concedes check has too many false positives (mutable iterators/pointers returns), would need user class list

### Subset checks: document relationship to existing superset check

- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1418450242) — @PiotrZSL **[REGULAR]** — if bugprone-unused-return-value enabled this isn't needed
- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#pullrequestreview-1746105179) — @PiotrZSL **[REGULAR]** — checks that are and aren't aliases already exist

### Prefer extending an existing check over adding a near-duplicate new check

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#issuecomment-2314719701) — @whisperity **[REGULAR]** — new check dropped; functionality merged into bugprone-sizeof-expression
- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#pullrequestreview-2264347153) — @nicovank **[REGULAR]** — name/scope observations leading to merge into existing check

### Search for existing PRs/issues for the same check before starting

- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#issuecomment-4238005077) — @localspook **[REGULAR]** — existing parallel issue #71292 and PR #86448; keep feedback in mind

### Check advice against other checks' recommendations for contradictions

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#issuecomment-3304873089) — @jj-marr — portability-avoid-platform-specific-fundamental-types contradicts Google's float/double advice
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2321053452) — @carlosgalvezp **[REGULAR]** — what are 128-bit floating types? not in google guidelines

### A "performance" claim needs evidence; heavy-type reasoning and bugprone vs performance

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#pullrequestreview-1623124943) — @PiotrZSL **[REGULAR]** — not a performance issue; moving out of unique_ptr is legitimate; shared_ptr part maybe bugprone
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1323572630) — @PiotrZSL **[REGULAR]** — can't know why unique_ptr used: custom deleter, heap placement, guidelines
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1323821565) — @HerrCai0907 **[REGULAR]** — performance issue only when large trivially movable type
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#issuecomment-1717363605) — @martinboehme — author's colleague argues heavyweight is overwhelmingly the reason to use unique_ptr
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#issuecomment-1717397387) — @PiotrZSL **[REGULAR]** — gives three valid use cases (message content, ref-qualified getter, interface)

### Narrow scope to cases that are actually dangerous (classes with copy/move enabled)

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1987862817) — @PiotrZSL **[REGULAR]** — shouldn't this be limited to classes with copy/move enabled? maybe dangling-this name

### Reference prior discussions/reviews of the same idea (Phabricator, issues)

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#issuecomment-2823510982) — @firewave **[REGULAR]** — see also D144036 and issue #58127

### Consider whether the behaviour should extend a Static Analyzer checker instead of a new tidy check

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#issuecomment-2824422444) — @vbvictor **[REGULAR]** — should be extension of optin.core.EnumCastOutOfRange? option rather than new check
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#issuecomment-2826791063) — @balazske — author: AST-based check differs from analyzer; enabling an option ~ enabling a checker
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#issuecomment-2825004491) — @firewave **[REGULAR]** — UBSan also detects invalid enum values at runtime

### Compare against existing similar checks and explain differences

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-3733230172) — @localspook **[REGULAR]** — cppcoreguidelines-interfaces-global-init seems similar; compare and contrast
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-3737556150) — @balazske — author explains difference and CERT DCL56-CPP relation

### Justify motivation: how common is the bug, what happens at runtime, existing detection?

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#pullrequestreview-2425589367) — @nicovank **[REGULAR]** — questions: how common, runtime effect, existing detection
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2571480455) — @ccotter — author: 2% of ~1500 files; wrong strings; no existing detection known

### Check whether GCC/Clang compiler warnings already cover it (-Wrestrict, -Wall)

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2574054244) — @carlosgalvezp **[REGULAR]** — isn't this covered by GCC -Wall since GCC 9?
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2574393965) — @ccotter — author: GCC covers all my cases and is smarter
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2574563050) — @carlosgalvezp **[REGULAR]** — Clang lacks it; for parity maybe belongs in -Wall

### Dataflow-heavy checks belong in Clang warnings (opt-in) or the Static Analyzer, not tidy

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2575245287) — @AaronBallman **[REGULAR]** — requires dataflow for low FP; live in Clang opt-in warning or CSA; generalize to restrict
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2575273173) — @Xazax-hun — fast syntactic check in -Wall, dataflow elsewhere; CSA relatively straightforward
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2575295829) — @AaronBallman **[REGULAR]** — plausible depending on true-positive rate of -Wall check

### Generalize to restrict-qualified params and other libc functions

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2575245287) — @AaronBallman **[REGULAR]** — restrict-based check; memcpy, strcpy, etc.
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2575273173) — @Xazax-hun — +1 to generalization

### Consider a generic design (object+method pairs) vs many narrow checks

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#pullrequestreview-2619384715) — @PiotrZSL **[REGULAR]** — same issue exists for std::optional/emplace; more generic check with pairs
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2663802913) — @vbvictor **[REGULAR]** — author: detect overlapping methods via operator*/->, but no fix

### Reference prior static-analyzer work and design heuristics from the earlier PR

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#issuecomment-2107456651) — @Discookie — virtual-member-function heuristic from earlier CSA checker PR #82977
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1644046550) — @Discookie — CSA checker PR found size rarely stays same in subclasses

### Add alias to CERT module when it implements a CERT rule

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#issuecomment-2108058782) — @PiotrZSL **[REGULAR]** — check-alias should be added to cert

### Limit check to polymorphic objects; wider coverage via cppcoreguidelines

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#issuecomment-2108058782) — @PiotrZSL **[REGULAR]** — limiting fine; cppguidelines check covers all cases
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#issuecomment-2108078859) — @carlosgalvezp **[REGULAR]** — hard to detect base class unless virtual functions

### Related checks: overlap with portability-avoid-pragma-once; refactor shared logic into utils

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#pullrequestreview-3693263929) — @EugeneZelenko **[REGULAR]** — check should also look for #pragma once
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3800339743) — @EugeneZelenko **[REGULAR]** — two scenarios: warn on conflict or replace pragma once
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3800408399) — @vbvictor **[REGULAR]** — avoid-pragma-once could be alias of misc-header-guard; refactor into util
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3055436860) — @vbvictor **[REGULAR]** — create util hasPragmaOnce reused in both checks
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3663361346) — @vbvictor **[REGULAR]** — nit isPragmaOnce helper naming
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3800474471) — @EugeneZelenko **[REGULAR]** — follow-up PR acceptable

### Link prior PRs/reviews implementing the same check and cc past authors

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3841777925) — @vbvictor **[REGULAR]** — previous PRs #139525 and D137205; cc Febbe
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3841853366) — @firewave **[REGULAR]** — nice subset of #139525; suggestion: const objects
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3861855182) — @Febbe — prior author says old code and name can be reused
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2759544151) — @vbvictor **[REGULAR]** — refer to cases in D137205 and pick missing ones

### Flow-sensitive/dataflow checks: weigh stability and performance of the framework; consider simpler approach or Static Analyzer

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#pullrequestreview-1923203842) — @PiotrZSL **[REGULAR]** — dataflow framework slow/unstable (crashes, hangs); prefer use-after-move style or clang-analyzer
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-1984215188) — @ymand — issues stale; stability work done; ask for way to mark experimental checks off by default
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-1984243685) — @PiotrZSL **[REGULAR]** — will test on clang-tidy 18 for crashes/hangs
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-1984273887) — @ymand — open issue fixed in #84138
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-1984286181) — @whisperity **[REGULAR]** — no consensus policy for experimental checks (D76545); added to clangd forbidden list

### Consider extending to optionals/smart pointers/iterators; related out-of-tree work

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#pullrequestreview-1923203842) — @PiotrZSL **[REGULAR]** — version for optionals, smart pointers, iterators too
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-1981028891) — @gribozavr — Google Crubit nullability work; two booleans per pointer; shadow type system

### Reference prior internal review

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#pullrequestreview-1919760399) — @whisperity **[REGULAR]** — extensive prior review at Discookie/llvm-project#1

### A pure style ban without fix-it or deeper analysis is of low value; add fix-its or analysis

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#pullrequestreview-3264401937) — @vbvictor **[REGULAR]** — not useful to prohibit language part without fixits/analysis
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3330558630) — @jjmarr-amd — useful because codebase adopted rule; StrictMode idea

### Justify with coding guideline (AUTOSAR/MISRA) but check licensing/linking policy

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3330956436) — @HerrCai0907 **[REGULAR]** — some coding guidelines require it e.g. autosar
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379691116) — @vbvictor **[REGULAR]** — can't include AUTOSAR links in clang-tidy
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379696324) — @jjmarr-amd — thanks for clarification
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379883895) — @jjmarr-amd — opened #160745 for discussion
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2415413518) — @HerrCai0907 **[REGULAR]** — copyright issue copying Effective Modern C++ example?
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2416808482) — @jjmarr-amd — made example up myself

### Consider generalizing to all explicit casts / similar helpers

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#pullrequestreview-4891332626) — @zwuis **[REGULAR]** — support all explicit casts?

## 3. False positives and real-world validation on large codebases


### Expect high false-positive rates on real code to sink a check

- [PR #78028 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/78028#issuecomment-1890431751) — @maflcko — too many false positives from methods returning mutable iterators or pointers

### Think about legitimate idioms that cause false positives (/*Param=*/ true, unused-param comments)

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#issuecomment-2257690036) — @njames93 — cpp comments used for arg names / unused params; no reason to warn
- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#issuecomment-2257461425) — @njames93 — cannot fix comment in expression; warn without fix or don't warn

### Evaluate on OSS projects and document noise (macro-expanded cases)

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1734261650) — @whisperity **[REGULAR]** — evaluated on OSS projects; noisy where Ptr+sizeof expanded from macro

### Question unjustified restrictions: why limit scope? does it introduce noise?

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1733501290) — @nicovank **[REGULAR]** — why limit this? noise or no difference? fine to warn

### Run check on real projects (e.g. poco) to find false positives

- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#issuecomment-4207872070) — @vbvictor **[REGULAR]** — try running on projects with exceptions e.g. poco

### Verify matcher binds to the right entity (outer vs inner exception variable)

- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3053980874) — @localspook **[REGULAR]** — code doesn't verify which exception variable is rethrown: FP
- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3789693814) — @zhangweize9-cyber — also consider outer throw after nested catch

### Collect counterexamples of legitimate code before finalizing the matcher

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#issuecomment-1717397387) — @PiotrZSL **[REGULAR]** — many valid patterns; moving contents of unique_ptr is not an issue
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#pullrequestreview-1623124943) — @PiotrZSL **[REGULAR]** — fear of lots of false positives; only heavy types should warn

### Warn only for heavy types; threshold by sizeof is a separate check

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#issuecomment-1844764691) — @PiotrZSL **[REGULAR]** — detect heavy moves by size threshold; separate check

### Consider related idioms (std::bind, Boost lambdas); file follow-up issues instead of scope creep

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988097101) — @denzor200 **[REGULAR]** — provide same tests for std::bind
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988103212) — @denzor200 **[REGULAR]** — many bind variants: std::bind, boost::bind, bind_front, bind_back
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988138144) — @denzor200 **[REGULAR]** — Boost Lambda 2 can capture this too
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988141155) — @denzor200 **[REGULAR]** — asks others whether to handle boost lambdas
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1990399065) — @HerrCai0907 **[REGULAR]** — author: add FIXME and new issue
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1991323344) — @denzor200 **[REGULAR]** — don't worry about bind; will create issues
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1994371199) — @denzor200 **[REGULAR]** — created follow-up issues #131220 #131231

### Run on real code bases to evaluate false positives

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#pullrequestreview-3762158968) — @vbvictor **[REGULAR]** — run on some codebases to evaluate FPs
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-4286734451) — @balazske — profiling on llvm files

### List and handle false negatives: nested arrays, pointer arithmetic, member access, constant-expr indices

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#pullrequestreview-2425599810) — @5chmidti **[REGULAR]** — false negatives: bufss[0][1], *( *(bufss+0)+1), obj.bufs[1], non-literal index
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835547507) — @5chmidti **[REGULAR]** — *(ptr + 10) as alternative to ptr[10]; share bound-node name
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835553728) — @5chmidti **[REGULAR]** — use Expr::hasSideEffects; its limits (operator[])
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2571481257) — @ccotter — author: real bugs were simple DeclRefExpr; simpler matcher chosen

### Anticipate false positives from pointer increments between calls

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2575295829) — @AaronBallman **[REGULAR]** — successive sprintf calls with buffer pointer incremented by return value
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2575273173) — @Xazax-hun — syntactically identical exprs overlap mostly; counterexample with function modifying buf

### Cover inheritance and type aliases in matchers (isAbstract, canonical types)

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598505304) — @5chmidti **[REGULAR]** — check misses inherited pure virtual and type aliases; use hasCanonicalType and isAbstract
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598625616) — @PiotrZSL **[REGULAR]** — may not work for derived classes; create matcher using isPolymorphic
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1620597535) — @5chmidti **[REGULAR]** — isAbstract matcher transitive; move unless(isFinal()) earlier
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618334411) — @Discookie — added alias matches; FIXME for limitation
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1623835214) — @Discookie — added isAbstract and fixed unless(isFinal)
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633727168) — @PiotrZSL **[REGULAR]** — dont repeat cxxRecordDecl; create matcher with isPolymorphic
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633730926) — @PiotrZSL **[REGULAR]** — may fail with typedefs; bind record to a name

### Cover other operators (/=, *=) or justify why not

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633729104) — @PiotrZSL **[REGULAR]** — what about /=, *=, /, *
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1644057418) — @Discookie — no builtin mul/div for pointers; user-defined operators unknown

### Run on real projects; report noisy results; make noisy behaviour an option

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618285547) — @Discookie — quite noisy on projects ran; not default
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2124691102) — @Discookie — results on projects posted; CodeChecker demo; no meaningful FPs
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1647540065) — @Discookie — no compelling FP that wasn't project specific

### Consider enumerators with attributes and language-standard differences (CWG518)

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#issuecomment-3706673366) — @zwuis **[REGULAR]** — enumerators can have attributes; C++98 trailing comma rules

### Run the check on LLVM or other real codebases and discuss the findings

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3855558972) — @EugeneZelenko **[REGULAR]** — did you run on LLVM code base? enable for Clang-Tidy code?
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3858310195) — @vbvictor **[REGULAR]** — llvm-header-guard already enabled in LLVM
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3858700604) — @thorsten-klein — author surprised by valid findings in LLVM
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3858844746) — @vbvictor **[REGULAR]** — expected: no CI enforcement for whole LLVM

### Test shared state across headers: TU-wide pragma once tracking can mask other headers

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3663415984) — @vbvictor **[REGULAR]** — pragma tracked per TU; a.h pragma may hide b.h; add test

### Report pre-existing bugs in shared utils as separate issues; avoid them in tests

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3859320783) — @thorsten-klein — created issue #180155; test uses -std=c++17 to avoid bug
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2773310985) — @thorsten-klein — filed issue #180155
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2773114603) — @thorsten-klein — spurious warning in -std=c++20 from utils/HeaderGuard.cpp

### Run on large codebases (llvm, clang, Firefox) to look for crashes and false positives

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3864525185) — @vbvictor **[REGULAR]** — got a crash on BareMetal.cpp running on clang/; rerun on clang/, llvm/
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3864861058) — @serge-sans-paille — ran previous version on Firefox and llvm
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3867011732) — @serge-sans-paille — fixed; scanned llvm, clang, clang-tools-extra; ~20 suggestions; running on Firefox 12k files
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3867527803) — @serge-sans-paille — no segfault on Firefox; submitted improvements
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3870027774) — @serge-sans-paille — manually reviewed suggestions; std::pair non-trivial move-assign not profitable
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3883119020) — @serge-sans-paille — validated against llvm, clang, tools-extra, lld, Firefox

### Crash testing: a crash on real code blocks review

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3864525185) — @vbvictor **[REGULAR]** — segfault on BareMetal.cpp

### Lambda false positive known; document

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774951033) — @serge-sans-paille — false positive with lambda; others added

### Run with --fix on real source (clang/lib/Basic/Module.cpp) and valgrind to find memory bugs

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-1971921344) — @PiotrZSL **[REGULAR]** — check inserted random chars; use-after-free

### SmallVector size choice informed by real-world data

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1738747986) — @tigbr — results on open source projects used to pick size

### Heuristics must not rely on guesswork about developer intent

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578473906) — @isuckatcs — nearly impossible to detect algorithmically; validValuesCount misleading
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578520219) — @isuckatcs — may not be correct example
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578543612) — @isuckatcs — number of enumerators is 3 not value range
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1707017702) — @isuckatcs — three counter-examples; simplify to last-enumerator == count of others
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1766956748) — @HerrCai0907 **[REGULAR]** — too strict to mark last element as count; enum starting at 256
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1773693138) — @tigbr — author: follow-up
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1777151437) — @HerrCai0907 **[REGULAR]** — example enum starting at 256
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1782572449) — @tigbr — crude heuristic; leave out
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578537049) — @isuckatcs — custom language where count is real AST node → FP

### Run on OSS and show results (CodeChecker demo)

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1687728197) — @Szelethus — early results backed heuristic (XSValue::DataType)

### False positives from legitimate idioms (STL algorithms with [&]): offer option

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3538935410) — @denzor200 **[REGULAR]** — option not to warn with STL algorithms; too noisy
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3542114088) — @jjmarr-amd — agree; other exemptions unknown
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3611093427) — @vbvictor **[REGULAR]** — matcher sketch for ignoring std calls; fine to land as is
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3613066784) — @jjmarr-amd — learned godbolt AST printing; take another stab
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3613195274) — @vbvictor **[REGULAR]** — use clang -ast-dump
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2613819452) — @vbvictor **[REGULAR]** — hasAncestor matches too much; use hasParent
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2620215897) — @jjmarr-amd — immediately-executed std algorithm can't dangle
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2620300020) — @vbvictor **[REGULAR]** — also readability; add nested lambda test

### Run on LLVM/large codebase before submit (Contributing doc)

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3408109206) — @vbvictor **[REGULAR]** — run over LLVM/large codebase to find hidden bugs
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3408116071) — @jjmarr-amd — author ran on internal codebase

## 4. Options and configurability


### Fixed-behaviour derived checks: hide options not meant for users

- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#issuecomment-1824519762) — @PiotrZSL **[REGULAR]** — --dump-config for derived check shouldn't list configurable functions
- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1417567127) — @PiotrZSL **[REGULAR]** — constructor doesn't initialize AllowCastToVoid; support option

### Support/document inherited options (AllowCastToVoid)

- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1417572892) — @PiotrZSL **[REGULAR]** — copy AllowCastToVoid documentation from original check
- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1418149553) — @bjosv — options docs copied from unused-return-value.rst

### Provide options to disable warnings in legitimate idiom cases

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#issuecomment-2257506842) — @carlosgalvezp **[REGULAR]** — config option to disable warning for /*param=*/ comments

### Test with all options via check-suffixes in RUN lines

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508384811) — @localspook **[REGULAR]** — test each option value with check-suffixes

### Add option for custom function wrapper types (boost::function)

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1985424662) — @denzor200 **[REGULAR]** — needs option to add custom function class, e.g. boost::function
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988078656) — @denzor200 **[REGULAR]** — extract default string into constexpr DefaultFunctionWrapperTypes
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988080401) — @denzor200 **[REGULAR]** — also std::move_only_function since C++23
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1995570372) — @vbvictor **[REGULAR]** — single ticks for option values; default list

### Provide an option for custom class lists (smart pointers) instead of hard-coding

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1909201507) — @vbvictor **[REGULAR]** — added option to specify custom smart pointers
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899851850) — @vbvictor **[REGULAR]** — list of smartptr-like classes should be option

### Choose default option values that keep fix-its 100% correct

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1966847946) — @vbvictor **[REGULAR]** — prefer defaults with 100% correct fixes
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2676086944) — @vbvictor **[REGULAR]** — valid fix-its for default SmartPointers
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1965660105) — @vbvictor **[REGULAR]** — stick to 100% correct fix-its for default types

### Option naming: avoid confusing positive/negative names; strict by default, options relax

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633720121) — @PiotrZSL **[REGULAR]** — name confusing; IgnoreInheritedVirtualFunctions
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633740940) — @PiotrZSL **[REGULAR]** — default should detect all polymorphic usages; options reduce scope
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2108579033) — @PiotrZSL **[REGULAR]** — make strict by default per CTR56-CPP; options to relax
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1644058647) — @Discookie — renamed to Ignore...
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1647540065) — @Discookie — default for all aliases
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2124691102) — @Discookie — default false; reports more
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618285547) — @Discookie — added option because noisy on projects

### storeOptions must store the option value, not constant

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1631434396) — @5chmidti **[REGULAR]** — store value of option instead of true
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2104906023) — @5chmidti **[REGULAR]** — LGTM minus stored option value
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2108579033) — @PiotrZSL **[REGULAR]** — storeOptions needs fix

### Options should match how users decide (multi-line vs element count); avoid over-complex configuration

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#pullrequestreview-3613642731) — @localspook **[REGULAR]** — Threshold options don't match logic; use trailing comma iff spans multiple lines
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2648573489) — @EugeneZelenko **[REGULAR]** — is such setup complexity needed? why not always enable diagnostics
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#pullrequestreview-3614579043) — @zeyi2 **[REGULAR]** — agrees multi-line check; single-line {1,2,3,} adds noise
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#issuecomment-3694631354) — @vbvictor **[REGULAR]** — author: originated from work guide; multi-line better for wider audience
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2658405257) — @vbvictor **[REGULAR]** — added policies for single line and multiple lines

### Warn when options are configured to do nothing

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#issuecomment-3706673366) — @zwuis **[REGULAR]** — warn if both options set to Ignore; like simplify-boolean-expr

### Make hard-coded style choices configurable (e.g. #endif comment)

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2715868657) — @zeyi2 **[REGULAR]** — prevents `#endif // MY_HEADER_H` style; make option
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2717570124) — @EugeneZelenko **[REGULAR]** — options docs

### Handle path-separator semantics in option, test missing header dir

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2715956778) — @zwuis **[REGULAR]** — add '/' before HeaderDir
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2749718902) — @vbvictor **[REGULAR]** — what happens if no header dir is found? add tests
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3055421958) — @vbvictor **[REGULAR]** — convert path to slash for Windows

### Do not restrict check to C++20 only when feature works in older modes (GCC extension); add POD-only option

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477076109) — @PiotrZSL **[REGULAR]** — add option restricting to POD types so useful on older standards

### Make heuristics configurable: prefixes/suffixes via parsed lists; regex; opt out

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578093898) — @PiotrZSL **[REGULAR]** — what if 'last' or 'size'; add config option
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1611300820) — @whisperity **[REGULAR]** — support prefix for counting enum constant e.g. LAST_Foo
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1611304641) — @whisperity **[REGULAR]** — vector<string>; use splitOptions in utils
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1684590961) — @tigbr — option breaks anonymous union case; heuristic can be disabled now
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1684867336) — @tigbr — heuristic can be disabled in config

### Boolean option naming: positive "Enable/Allow/Ignore" prefix; StrictMode

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685592298) — @5chmidti **[REGULAR]** — booleans written other way around: EnableCountingEnumHeuristic
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685619762) — @5chmidti **[REGULAR]** — rename StrictModeIsEnabled to StrictMode

### Warn on contradictory configuration (configurationDiag)

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685614650) — @5chmidti **[REGULAR]** — emit configurationDiag when prefixes given but flag false?

### Strict mode: separate noisy diagnostics behind option

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1687706949) — @tigbr — diagnostic only with StrictMode true, disabled by default
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578516640) — @isuckatcs — false negatives possible; if condition true should always report

### Option naming and docs (IgnoreImplicitCapturesInSTL too long)

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#pullrequestreview-3574383195) — @zwuis **[REGULAR]** — name redundant; shorter e.g. IgnoreInSTLCall

### Add IgnoreMacros option rather than hard-coded macro skip

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3658535774) — @vbvictor **[REGULAR]** — add IgnoreMacros option; people can still change inside macro

### Option for alternative helpers (qAsConst) for non-std codebases

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#issuecomment-5233790729) — @void2012 — option to choose non-std synonyms like Qt qAsConst

## 5. AST matcher idioms, language-mode guards, traversal mode, performance


### Handle ParenExpr when matching/skipping implicit nodes

- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#discussion_r2829242365) — @localspook **[REGULAR]** — should we also skip past ParenExprs?

### Use hasName/ast matchers; static helper functions

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1452940804) — @HerrCai0907 **[REGULAR]** — static

### Do not use IgnoreUnlessSpelledInSource when it drops parentheses you need in ranges

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1461117258) — @5chmidti **[REGULAR]** — IgnoreUnlessSpelledInSource unnecessary; drops parens from ranges
- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1461189087) — @PiotrZSL **[REGULAR]** — author: sounds like a bug; it should only drop implicit code
- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1461207645) — @5chmidti **[REGULAR]** — traversal kind that also ignores parens is useful; naming/bug issue; see #71999

### Override isLanguageVersionSupported; support C where applicable and test it

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1733455541) — @nicovank **[REGULAR]** — support C and C++? add C++ test file incl. template types

### Match canonical type, not qualified variants (const/volatile)

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1734602401) — @NagyDonat **[REGULAR]** — match canonical type; why list const variants but not volatile

### Prefer simple robust conditions over explicit ignored-type lists

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1735566894) — @nicovank **[REGULAR]** — redundant with PointeeSize != 1; fewer special cases more robust

### Simplify matchers using hasOperands / hasAnyOperatorName

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1735544059) — @nicovank **[REGULAR]** — suggestion with hasOperands
- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1735544829) — @nicovank **[REGULAR]** — suggestion hasAnyOperatorName + hasOperands

### Enable check for all languages when nothing is C++-specific

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508382432) — @localspook **[REGULAR]** — enable for all languages; nothing limits it to C++

### Use variadic matcher/anyOf to avoid code duplication across TypeLoc/FloatingLiteral

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2325706409) — @vbvictor **[REGULAR]** — variadic matcher for TypeLoc, FloatingLiteral to avoid duplication

### Redundant language guards: CPlusPlus implies !ObjC

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2325721141) — @vbvictor **[REGULAR]** — does && !LangOpts.ObjC matter?
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2326008767) — @brenfwd — author copied from google/IntegerTypesCheck.h

### Merge related matchers with anyOf; don't build matchers at class level

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1323541983) — @PiotrZSL **[REGULAR]** — merge two matchers into one with anyOf
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1323545995) — @PiotrZSL **[REGULAR]** — use matchesAnyListedName directly in registerMatchers

### Use canonical matcher forms (cxxOperatorCallExpr + hasOverloadedOperatorName)

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1324315512) — @martinboehme — canonical: cxxOperatorCallExpr(hasOverloadedOperatorName('*'), callee(cxxMethodDecl(ofClass(...))))

### Specify supported language standard via isLanguageVersionSupported

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1323546767) — @PiotrZSL **[REGULAR]** — specify supported C++ standard to avoid enabling in C, ObjC, C++98

### Redundant language checks

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1324310828) — @martinboehme — redundant if checking CPlusPlus11 anyway

### isLanguageVersionSupported: pick the right minimal standard (CPlusPlus vs CPlusPlus11)

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988092670) — @denzor200 **[REGULAR]** — return LangOpts.CPlusPlus because boost::function works pre-C++11
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1990393033) — @HerrCai0907 **[REGULAR]** — lambda introduced in C++11
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1991317671) — @denzor200 **[REGULAR]** — in C++03 mode could use bind
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1991327055) — @denzor200 **[REGULAR]** — since doesn't cover binds, stay as is

### Check whether C is supported; do not override isLanguageVersionSupported if all languages apply

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2092263149) — @HerrCai0907 **[REGULAR]** — is this check also valuable for C?
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2113342878) — @balazske — improved to handle initializer lists usable in C
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2229795459) — @gamesh411 — relevant for C, C++, ObjC so right not to override
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2235133206) — @balazske — override already removed

### Use variadic isa<A,B>() instead of chains

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2229799190) — @gamesh411 — isa<> supports variadic args

### Avoid redundant desugaring calls in visitor code

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2229781466) — @gamesh411 — is getUnqualifiedDesugaredType necessary in each visit?
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2239875759) — @balazske — removed redundant desugaring

### Performance: avoid walking to TranslationUnitDecl for each DeclRefExpr; stop at CompoundStmt

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r2776074723) — @vbvictor **[REGULAR]** — traversing up to TU for each DeclRefExpr is expensive
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r3051590292) — @balazske — author: should stop when a parent reached or hits unreachable

### Measure check cost with --enable-check-profile and report

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#pullrequestreview-3762158968) — @vbvictor **[REGULAR]** — measure time with --enable-check-profile
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-4286734451) — @balazske — author posts profile data on ASTImporter.cpp, SemaChecking.cpp

### Add isLanguageVersionSupported

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835539905) — @nicovank **[REGULAR]** — add isLanguageVersionSupported

### Simplify matchers: callExpr already all-of; remove extra parens/braces

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835541162) — @5chmidti **[REGULAR]** — allOf not needed; callExpr is all-of variadic

### Use CharSourceRange::getTokenRange for ranges

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835542288) — @5chmidti **[REGULAR]** — use getTokenRange(FirstArg->getSourceRange())

### Use shared utilities (areStatementsIdentical, isStatementIdenticalToBoundNode)

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835544000) — @nicovank **[REGULAR]** — simplify with utils::areStatementsIdentical
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1913744041) — @PiotrZSL **[REGULAR]** — isStatementIdenticalToBoundNode exists in utils/Matchers.h
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1903607675) — @ccotter — author updated to use areStatementsIdentical and HasSideEffects

### Consider TK_IgnoreUnlessSpelledInSource to simplify matchers

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#pullrequestreview-2524979835) — @PiotrZSL **[REGULAR]** — consider TK_IgnoreUnlessSpelledInSource
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2612272076) — @vbvictor **[REGULAR]** — author could not make it work with dependent member expr in templates

### Merge matchers with anyOf (bind names complicate)

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1957095578) — @PiotrZSL **[REGULAR]** — merge both addMatcher using anyOf
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1958610071) — @vbvictor **[REGULAR]** — anyOf leads to single bind-name; leave as is
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1958660778) — @PiotrZSL **[REGULAR]** — reviewer provides example matcher
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1960135439) — @vbvictor **[REGULAR]** — use on(expr()) instead of thisPointerType for nested ptrs

### Avoid computing lookups before they are needed; return early

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899500687) — @5chmidti **[REGULAR]** — move getNodeAs into each if to save lookup
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899508921) — @5chmidti **[REGULAR]** — return inside this if; other case never happens
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1966839775) — @PiotrZSL **[REGULAR]** — duplicated member call, move before if
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1966839852) — @PiotrZSL **[REGULAR]** — bind object to variable
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1971809180) — @vbvictor **[REGULAR]** — binding caused test failures, not hot path

### Language-mode guard: CPlusPlus11 vs supporting boost::shared_ptr in C++03

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899510959) — @5chmidti **[REGULAR]** — use CPlusPlus11
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899837772) — @denzor200 **[REGULAR]** — disagree: issue relevant to C++03 with boost::shared_ptr
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899851850) — @vbvictor **[REGULAR]** — only std pointers matched now; option list in future
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1909201507) — @vbvictor **[REGULAR]** — added option for custom smart pointers so no CPlusPlus11
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1957096435) — @PiotrZSL **[REGULAR]** — ok but add boost::shared_ptr to default configuration

### Add isLanguageVersionSupported (C++ only)

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598453329) — @5chmidti **[REGULAR]** — because check is only for C++
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598539222) — @EugeneZelenko **[REGULAR]** — please add isLanguageVersionSupported
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1617415222) — @EugeneZelenko **[REGULAR]** — please add isLanguageVersionSupported
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618301910) — @Discookie — added
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618335544) — @Discookie — added

### Register distinct matchers separately instead of one generic matcher

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633729962) — @PiotrZSL **[REGULAR]** — too generic, register each matcher separately

### Measure matcher ordering performance before micro-optimizing

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1631432894) — @5chmidti **[REGULAR]** — ran run-clang-tidy timing; couldn't measure difference reordering matchers
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1623835214) — @Discookie — final-class ordering might be slower in practice

### Consider TK_IgnoreUnlessSpelledInSource to exclude implicit code

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633724283) — @PiotrZSL **[REGULAR]** — exclude implicit code with TK_IgnoreUnlessSpelledInSource
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2108579033) — @PiotrZSL **[REGULAR]** — may also exclude template instances; up to author

### Reuse existing helper semantics (getSyntacticForm) instead of redundant isSemanticForm checks

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2648410941) — @localspook **[REGULAR]** — getSyntacticForm already performs isSemanticForm check

### Avoid walking long lists; find positions via lexer helpers (getPreviousToken)

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2658758033) — @localspook **[REGULAR]** — use closing brace location instead of walking enumerators
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2659054305) — @zwuis **[REGULAR]** — scan back gives same location
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2659060680) — @localspook **[REGULAR]** — utils::lexer::getPreviousToken proposal
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2659033231) — @vbvictor **[REGULAR]** — author: diagnostic location better; 1000-2000 elements ok
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2659133905) — @vbvictor **[REGULAR]** — works

### Language mode: C89 support and isLanguageVersionSupported decisions

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2728754890) — @localspook **[REGULAR]** — enable for all language modes including C89?
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2728941570) — @vbvictor **[REGULAR]** — no C89 in LangOptions
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2729412102) — @localspook **[REGULAR]** — clang supports C89 as distinct mode
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2731228841) — @vbvictor **[REGULAR]** — C89 doesn't support enum trailing commas; test infra lacks c89
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2731452683) — @localspook **[REGULAR]** — skip C89 if nontrivial

### isLanguageVersionSupported: does the check make sense for ObjC?

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2717583951) — @EugeneZelenko **[REGULAR]** — does check make sense for Objective C/C++? add isLanguageVersionSupported

### Move predicates into matchers (registerMatchers) rather than filtering in check()

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774140004) — @vbvictor **[REGULAR]** — convert to predicates inside registerMatchers; speeds the check
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2777339878) — @vbvictor **[REGULAR]** — suggested custom AST_MATCHERs; eventually move to main library
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2825446726) — @zwuis **[REGULAR]** — turn this condition into a matcher
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2825467759) — @zwuis **[REGULAR]** — bind decl and use equalsBoundNode

### Avoid hasAncestor (expensive); use forCallable / hasDescendant

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774170981) — @vbvictor **[REGULAR]** — hasAncestor expensive; use functionDecl(hasDescendant(...))
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2793743267) — @zwuis **[REGULAR]** — forCallable better than hasAncestor
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3889119713) — @serge-sans-paille — indeed forCallable

### Compare canonical types / bound nodes; aliases defeat hasType(cxxRecordDecl)

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2830484835) — @vbvictor **[REGULAR]** — compare canonical types or equalsBoundNode
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2830790738) — @zwuis **[REGULAR]** — canonical types lack typedefs; hasType(cxxRecordDecl()) skips aliases
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2832185555) — @serge-sans-paille — moved to copyAssignmentOperator check
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2832196925) — @serge-sans-paille — direct check makes block useless

### Use AST API shortcuts (getAsCXXRecordDecl, hasNonTrivialMoveAssignment)

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2799267989) — @flovent — getAsCXXRecordDecl suggestion
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2799271234) — @flovent — getAsCXXRecordDecl suggestion
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#pullrequestreview-3791415765) — @flovent — getTypePtr not necessary
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2799426586) — @flovent — hasNonTrivialMoveAssignment instead of hasMethod traversal

### Do not restrict check to C++20 only when feature works in older modes (GCC extension); add POD-only option

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477075891) — @PiotrZSL **[REGULAR]** — designated initializers work in C++17/C++11 as extension; don't limit to C++20

### Use getLocalOrGlobal for IgnoreMacros like other checks

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477075729) — @PiotrZSL **[REGULAR]** — should be just getLocal
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1490099588) — @PiotrZSL **[REGULAR]** — use getLocalOrGlobal for IgnoreMacros like other checks

### Push filters into AST matchers rather than post-filtering in check()

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477077031) — @PiotrZSL **[REGULAR]** — exclude already designated and aggregates at matcher level
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1490095774) — @PiotrZSL **[REGULAR]** — cxxRecordDecl(RestrictToPODTypes ? isPOD() : anything())
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1490097198) — @PiotrZSL **[REGULAR]** — initListExpr(IgnoreSingle ? hasSingleElement() : anything())
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488568800) — @PiotrZSL **[REGULAR]** — move IgnoreSingleElementAggregates before unless; no double negation
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488564605) — @PiotrZSL **[REGULAR]** — shouldn't isAggregate suffice regardless of isPOD
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1489899265) — @SimplyDanny **[REGULAR]** — author: conditional ? with matchers doesn't compile (incompatible operand types)
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1489900671) — @SimplyDanny **[REGULAR]** — how to conditionally get isPOD into matcher?
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1490104653) — @SimplyDanny **[REGULAR]** — author: effectively same either way

### Local matcher variables instead of extra custom AST_MATCHER

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488561591) — @PiotrZSL **[REGULAR]** — just create local variable hasBaseWithFields in registerMatchers

### Custom AST matchers go in anonymous namespace

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1485637187) — @5chmidti **[REGULAR]** — move custom AST matchers into anonymous namespace like UseEqualsDeleteCheck

### Reuse existing implementation inside matchers

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1485645243) — @5chmidti **[REGULAR]** — reuse this impl in isFullyDesignated matcher
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1486804352) — @SimplyDanny **[REGULAR]** — one asks all designated, other none: not negations
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1486811932) — @5chmidti **[REGULAR]** — misread

### Defer expensive computation (getUnwrittenDesignators) lazily

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1490105979) — @PiotrZSL **[REGULAR]** — getUnwrittenDesignators heavy; delay; lazy construct
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496110646) — @PiotrZSL **[REGULAR]** — lambda copies Designators each time; return reference
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496454856) — @SimplyDanny **[REGULAR]** — extracted caching logic to a class
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496616545) — @PiotrZSL **[REGULAR]** — avoid double calls to get()
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496111542) — @PiotrZSL **[REGULAR]** — early-return restructure suggestion

### Avoid the lexer for fixes on hot paths; prefer small fix-its

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1485638757) — @5chmidti **[REGULAR]** — new init list via lexer vs multiple small fixits
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1486844496) — @5chmidti **[REGULAR]** — lexer considered slow; check may emit many warnings

### Dataflow matchers: match only the node being visited; avoid TK_IgnoreUnlessSpelledInSource

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514920873) — @gribozavr — transfer fn applies to each CFG element; matching nested nodes applies twice
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1532354338) — @Discookie — author: still required; values not set persistently
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521168105) — @Discookie — traversal only necessary because binding to variable
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r2032654306) — @Discookie — matching modeled pointer values removes need

### Dataflow: new info belongs in flow condition, not replacing values; prvalue vs glvalue

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1615904315) — @martinboehme — don't change value of prvalue origin; reflect new info in flow condition
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1530025987) — @martinboehme — explains prvalue vs glvalue representation
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1532278339) — @Discookie — prefix ++ glvalue surprises

### Dataflow: centralize pointer initialization (transferValue_Pointer pattern); single matcher for all pointer exprs

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514946895) — @gribozavr — simplify using synthetic properties; central init; handle Top
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514966827) — @gribozavr — one matcher for all pointer-valued expressions
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514936930) — @gribozavr — why limit cast argument to a var
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521172861) — @Discookie — ptrToVar takes any pointer value
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521186512) — @Discookie — will refactor for central operations

### Dataflow: avoid expensive SAT solver invocations

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515930073) — @martinboehme — up to four SAT solver calls; use proves() at most two
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515925149) — @martinboehme — early-out when LHSVar == RHSVar
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515927021) — @martinboehme — early-out
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521370367) — @Discookie — author: envs differ; will test alternative
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r2260279619) — @Discookie — keep SatisfiabilityResult for readability
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515941651) — @martinboehme — rename tryToProve; return BoolValue&
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521343327) — @Discookie — returning BoolValue& sounds useful

### Dataflow API tips: assert createValue non-null; isGLValue; Expected::moveInto

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515944724) — @martinboehme — createValue guaranteed non-null; assert
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515942475) — @martinboehme — use isGLValue
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515889864) — @martinboehme — consider Expected::moveInto
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521344862) — @Discookie — fixed
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521213619) — @Discookie — added

### Matchers: cover anonymous unions, class vs struct, typedefs, canonical types

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578405142) — @isuckatcs — anonymous union and class not matched
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578100709) — @PiotrZSL **[REGULAR]** — tests with typedefs; canonical type
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701808707) — @whisperity **[REGULAR]** — recordType alone matches structs; isUnion with canonical
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1711153222) — @whisperity **[REGULAR]** — reviewer-provided matchers for union-field and enum-field
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1738533568) — @tigbr — removed AST_MATCHERs using suggested matchers

### Don't redefine builtin matchers (isEnum, isUnion)

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1706893186) — @isuckatcs — builtin isEnum and isUnion exist
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1687728029) — @Szelethus — already have isUnion for TagDecls
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1708979296) — @tigbr — builtin work on TagDecls not FieldDecls

### Remove redundant allOf: recordDecl args are all-of

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685629405) — @5chmidti **[REGULAR]** — allOf not needed

### Prefer custom AST_MATCHER to filter before callback; bind in matcher

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578504927) — @isuckatcs — limit within matcher; findAll
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685631103) — @5chmidti **[REGULAR]** — create custom matchers for both
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701826524) — @whisperity **[REGULAR]** — custom matcher spares building Result and callback
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1766934801) — @HerrCai0907 **[REGULAR]** — bind in hasMultipleUnionsOrEnums

### Language modes: test C, C++98, ObjC or restrict via isLanguageVersionSupported

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578557769) — @isuckatcs — run with -std=c++98-or-later; add .c and .m tests or restrict
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685624199) — @5chmidti **[REGULAR]** — not sure we need .m and .mm tests
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685685131) — @tigbr — if supported must be tested
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685849910) — @isuckatcs — 100% agreed

### isLanguageVersionSupported: lambdas need CPlusPlus11

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433294561) — @localspook **[REGULAR]** — lambdas are C++11 so return LangOpts.CPlusPlus11

### AST matchers added to ASTMatchers.h need doc regeneration and unit tests, separate PR

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2548842255) — @vbvictor **[REGULAR]** — run dump_ast_matchers.py
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2548844744) — @vbvictor **[REGULAR]** — add unit tests in ASTMatchersNarrowingTest.cpp
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2550225318) — @zwuis **[REGULAR]** — add matcher in a separate PR
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2613813000) — @vbvictor **[REGULAR]** — move into check code or separate PR with tests

### Move conditions (const subexpr, same type, lvalue) into AST matchers

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3658548904) — @vbvictor **[REGULAR]** — exclude in matchers; do we need written type?
- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3658550898) — @vbvictor **[REGULAR]** — can be done in matchers
- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3658554015) — @vbvictor **[REGULAR]** — directly match subtype in matchers
- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3658559817) — @vbvictor **[REGULAR]** — custom ast-matcher maybe
- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3743736944) — @zwuis **[REGULAR]** — condition already checked by other matchers
- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3743743908) — @zwuis **[REGULAR]** — ditto
- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3670352883) — @lucasly-ba — author: cast type is pointee; & only appears as written

### Use hasCanonicalType to avoid false positives with aliases (using T = const int)

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3743778071) — @zwuis **[REGULAR]** — alias to const int causes false positive; missing hasCanonicalType

## 6. Diagnostic message wording


### Stream full source ranges into diagnostics/notes for underlines

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1461112902) — @5chmidti **[REGULAR]** — stream source range of operand to get whole underline and multi-line matches

### Diagnostic text must be lowercase without awkward capitalization of option values

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508381389) — @localspook **[REGULAR]** — message 'on the Right side' awkward capitalization; lowercase

### Diagnostic messages must be consistent between cases

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2321056301) — @carlosgalvezp **[REGULAR]** — warning inconsistent with regular case recommending 64/128-bit

### Diagnostic wording: use ticks for language constructs, say 'member' clearly and give remediation hint

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1985452144) — @vbvictor **[REGULAR]** — use ticks for language constructs
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1985452515) — @vbvictor **[REGULAR]** — ticks suggestion
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1987870487) — @PiotrZSL **[REGULAR]** — suggests message with disable copying/moving remediation
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1995615544) — @vbvictor **[REGULAR]** — make wording more verbose for large classes

### Diagnostics start with lowercase letter (clang-tidy and clang style)

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r2773386692) — @vbvictor **[REGULAR]** — use lower-case for diagnostics
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r2773388950) — @vbvictor **[REGULAR]** — suggested lowercase message
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r2810752219) — @zwuis **[REGULAR]** — Clang diagnostics also start lowercase per InternalsManual

### Show the full chain in diagnostics/notes to help debugging

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#pullrequestreview-3762158968) — @vbvictor **[REGULAR]** — print whole function/variable chain as notes
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-4281821342) — @balazske — check now prints whole chain

### Use %select to avoid duplicated diagnostic text

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r3210566314) — @vbvictor **[REGULAR]** — use %select syntax to conditionally write part of diagnostic

### Underline all relevant ranges: stream source ranges of both arguments

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835542701) — @5chmidti **[REGULAR]** — stream source range of both args so underlined
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835541520) — @nicovank **[REGULAR]** — should be OverlappingArg's begin/end location
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1903608476) — @ccotter — author shows updated diagnostic with underlines

### Don't embed source text of arguments in diagnostics (whitespace, macros, long exprs)

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835547694) — @nicovank **[REGULAR]** — ugly warning with whitespace/macro/long expression; give argument number

### Diagnostic: "what's wrong, how to fix" format; not too generic

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#pullrequestreview-2525491747) — @5chmidti **[REGULAR]** — message too generic, says nothing about problem; proposes wording
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1957096056) — @PiotrZSL **[REGULAR]** — consider format 'whats wrong, how to fix'
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1957096333) — @PiotrZSL **[REGULAR]** — consider assigning 'nullptr' here
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1957096353) — @PiotrZSL **[REGULAR]** — same comments on msg
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2612272076) — @vbvictor **[REGULAR]** — author posts improved warning and note messages
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2663802913) — @vbvictor **[REGULAR]** — created new warning and fix-it messages
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#pullrequestreview-2619384715) — @PiotrZSL **[REGULAR]** — please work a little on warning message

### Stream SourceRange of the offending expression into diagnostics (underline)

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598450335) — @5chmidti **[REGULAR]** — stream SourceRange of PointerExpr to underline
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1620454619) — @5chmidti **[REGULAR]** — explains diag takes location but streamed ranges underline; example
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618282270) — @Discookie — author unaware tidy supports ranges
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1623834142) — @Discookie — author adds range; CodeChecker may not render
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1664667250) — @PiotrZSL **[REGULAR]** — use PointerExpr range not whole class decl; emit note 'defined here'

### Pass declarations/types to diagnostics directly rather than getName (unnamed classes crash)

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1664669178) — @PiotrZSL **[REGULAR]** — getName may crash for unnamed classes; use << PointeeDecl
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598450335) — @5chmidti **[REGULAR]** — no need to quote %0 when passing type

### Diagnostic wording precise: "on polymorphic object of type '%0'" ; "can result in"

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633731483) — @PiotrZSL **[REGULAR]** — on polymorphic object of type '%0'
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1650118243) — @5chmidti **[REGULAR]** — remove ', which'; 'if the dynamic type differs from the pointer type'
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598634998) — @PiotrZSL **[REGULAR]** — 'on polymorphic class'; 'different class' unclear

### Diagnostics: avoid harsh wording ("not allowed"); suggest the alternative

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2749720829) — @vbvictor **[REGULAR]** — 'not allowed' too harsh; use 'use include guards instead of 'pragma once''

### Stream source ranges/record names; include field name in diagnostic; add note "aggregate type defined here"

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-1944623260) — @5chmidti **[REGULAR]** — stream InitExpr->getSourceRange() to underline
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1490108677) — @PiotrZSL **[REGULAR]** — include field name in message
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1490109811) — @PiotrZSL **[REGULAR]** — include record name and a note pointing to record
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496120293) — @PiotrZSL **[REGULAR]** — consider note 'aggregate type is defined here'
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496113529) — @PiotrZSL **[REGULAR]** — `Diag << Type;` not working?
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496624873) — @PiotrZSL **[REGULAR]** — Diag << Type << InitList->getSourceRange()
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#pullrequestreview-1881353431) — @PiotrZSL **[REGULAR]** — diagnostic could still be improved
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1492973382) — @SimplyDanny **[REGULAR]** — author: extra note needs more designator computation; later
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1493257232) — @SimplyDanny **[REGULAR]** — separate PR since may influence clangd
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1493261332) — @PiotrZSL **[REGULAR]** — can be done in separate PR

### Diagnostic wording: lowercase start; counts in message; suggest fix

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578092808) — @PiotrZSL **[REGULAR]** — 'tagged union has more data members (%0) than tags (%1)'; suggest what to do
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685579779) — @5chmidti **[REGULAR]** — diagnostics are lower case
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701808707) — @whisperity **[REGULAR]** — recordType alone also matches structs; use canonical type with isUnion

### Be upfront in notes when a heuristic was applied (counting enum)

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1687728197) — @Szelethus — upfront about heuristic: 'Assuming this constant is auxiliary'
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578509894) — @isuckatcs — wouldn't emit note since heuristic may be wrong

### Diagnostic: state problem then suggestion; follow sibling avoid-* wording

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417683224) — @vbvictor **[REGULAR]** — uniform wording 'avoid default lambda captures; capture specific variables explicitly instead'
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2437224795) — @jjmarr-amd — 'lambda uses default capture mode; explicitly capture variables instead'

### Diagnostic: list captured variables in notes

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2437484769) — @PiotrZSL **[REGULAR]** — list default captured variables at least first
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2534330312) — @vbvictor **[REGULAR]** — additional note message
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2534394548) — @jjmarr-amd — necessary now with fix-it?
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2534463235) — @vbvictor **[REGULAR]** — notes help third-party tools that can't show fix-its

## 7. Fix-it safety and correctness


### Add include insertion when fix-it introduces a new std header (e.g. <span>)

- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#discussion_r2829106407) — @localspook **[REGULAR]** — should add logic to insert a `<span>` include

### A fix must never just delete content; transform it

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685269914) — @njames93 — just deleting a comment sounds like broken logic
- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#pullrequestreview-2189755642) — @PiotrZSL **[REGULAR]** — check should fix comments, not delete them

### Do not attempt fix-its in cases with no safe fix; warn without fix

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#issuecomment-2257461425) — @njames93 — no way to handle that and you shouldn't try

### Handle \r / line endings in text-based fixes

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685273640) — @PiotrZSL **[REGULAR]** — what about \r ?

### Fix-its must be all-or-nothing: no partially applied/broken fix-its

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508378810) — @localspook **[REGULAR]** — unconditionally swap operands but operator fix may not be reached: broken fix-it

### Do not offer fix-its whose semantics differ from the original (std::move(*p) vs *std::move(p))

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#pullrequestreview-1623500517) — @HerrCai0907 **[REGULAR]** — std::move(*p) not same as *std::move(p); demo output provided
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#pullrequestreview-1623124943) — @PiotrZSL **[REGULAR]** — fix *std::move(p) is questionable; move still called
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#issuecomment-1717376902) — @martinboehme — suggests emitting warning only without fix
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1323821565) — @HerrCai0907 **[REGULAR]** — no benefit from rewrite for int

### Fix-its must be correct for each matched type (optional/nullopt, scoped_ptr has no operator=)

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1964521042) — @denzor200 **[REGULAR]** — optional-like classes not assignable with nullptr; wrong fix-hints
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1964525300) — @denzor200 **[REGULAR]** — remove std::optional from this check
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1965427387) — @denzor200 **[REGULAR]** — boost::scoped_ptr has no operator=; wrong fix hint
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1965573082) — @denzor200 **[REGULAR]** — filed issue #128179 for scoped_ptr
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1965655460) — @vbvictor **[REGULAR]** — correct fix for scoped_ptr is reset(nullptr)
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1966846524) — @vbvictor **[REGULAR]** — code correct since scoped_ptr lacks operator=

### Prefer fix-its attached to notes (--fix-notes) when the fix is not always safe

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#pullrequestreview-2525491747) — @5chmidti **[REGULAR]** — don't emit fixes in main diagnostic; attach fix to a note
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2580906719) — @vbvictor **[REGULAR]** — trivial for smart pointer; note-with-fix good for pointee
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1964872972) — @vbvictor **[REGULAR]** — fixes only with --fix-notes

### Fix-its in macro contexts can produce uncompilable code (COMMA macro)

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#pullrequestreview-3646632791) — @zeyi2 **[REGULAR]** — invalid fix-it with #define COMMA , ; code won't compile
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#issuecomment-3796485118) — @vbvictor **[REGULAR]** — fixed; rare pattern

### Fix-it noise: avoid fixes that add visual noise in common code

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#pullrequestreview-3614579043) — @zeyi2 **[REGULAR]** — {1,2,3} -> {1,2,3,} is visual noise

### Fix-it must not leave both #pragma once and guard

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3663353575) — @vbvictor **[REGULAR]** — after suggesting header guard we could have pragma once + guards; remove pragma

### Add fix-its (and <utility> include insertion) when straightforward

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774188583) — @vbvictor **[REGULAR]** — add fixes and <utility> insertion
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774952174) — @serge-sans-paille — follow-up

### Do not replace whole init list: nested init lists cause fix conflicts; use multiple small fix-its

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1486868319) — @PiotrZSL **[REGULAR]** — replacing entire list conflicts with nested init list fixes; none applied
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488526187) — @SimplyDanny **[REGULAR]** — broke into separate fixes for one diagnostic
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1486798531) — @SimplyDanny **[REGULAR]** — author wanted one fix-it for editor click
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488580288) — @PiotrZSL **[REGULAR]** — fine to generate single warning for all
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1489931154) — @SimplyDanny **[REGULAR]** — author likes per-missing designator warnings

### Fix-it must not produce broken code when AST has implicit InitListExpr (S11 s111)

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1485643552) — @5chmidti **[REGULAR]** — test s111 produces wrong code `.i = 1 {}`
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1486801822) — @SimplyDanny **[REGULAR]** — fixed

### Provide the fixes themselves (initially missing auto-fixes)

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477078503) — @PiotrZSL **[REGULAR]** — missing auto-fixes: CreateInsertion .name =

### Fix-it formatting: spaces around '='

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1485637741) — @5chmidti **[REGULAR]** — prefer spaces around =
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1486795526) — @SimplyDanny **[REGULAR]** — clangd inlay style omits spaces
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1486819815) — @5chmidti **[REGULAR]** — not strong opinion; formatting handles it

### Support `p != nullptr` as well as `if (p)`

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515884252) — @martinboehme — is p != nullptr supported? common construct
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521188858) — @Discookie — thought implemented; good catch
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-2107383994) — @Discookie — added p != nullptr and void f(int **ptr) invalidation

### Don't offer fix-its inside macros; test macro-expanded lambdas

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2415414946) — @HerrCai0907 **[REGULAR]** — avoid fix-it hint in macro
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433637299) — @vbvictor **[REGULAR]** — test MY_LAMBDA() macro and CAPTURE_ALL macro
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2534398775) — @jjmarr-amd — would break the linter in macros
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2534427426) — @vbvictor **[REGULAR]** — use isMacroID before generating fix-its
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2534437892) — @vbvictor **[REGULAR]** — leave CAPTURE_ALL as is
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2616308865) — @zwuis **[REGULAR]** — if !isMacroID add fix-it
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433819762) — @vbvictor **[REGULAR]** — fine without fix

### Fix-it correctness: VLA capture, ordering, replace default with implicit captures

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2395126338) — @jjmarr-amd — replace default with implicit capture list easier than append
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2414076495) — @jjmarr-amd — crashes on VLA; must handle
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2415403560) — @HerrCai0907 **[REGULAR]** — ok to ignore VLA capture
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2389602988) — @flovent — use Lambda->captures() directly

## 8. Macros, templates, system headers, implicit code


### Macro-expanded cases were the main noise source

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1734261650) — @whisperity **[REGULAR]** — Ptr + sizeof(T) expanded from a macro was noisy

### Templates: cxxDependentScopeMemberExpr and nested template parameters are hard to match; test them

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2612272076) — @vbvictor **[REGULAR]** — failed to write working matcher for nested template parameters

### Consider TK_IgnoreUnlessSpelledInSource to exclude implicit code; templates trade-off

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2108579033) — @PiotrZSL **[REGULAR]** — this may exclude template instances too

### Document/handle macros: elements from macros, early return when LastInit is macro ID

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2660077905) — @zeyi2 **[REGULAR]** — add test where elements from macros; early return if isMacroID
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2666924421) — @vbvictor **[REGULAR]** — works without changes
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2648419237) — @localspook **[REGULAR]** — doc states macros not analyzed

### Exclude template-dependent code and test template instantiations with different types

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477076641) — @PiotrZSL **[REGULAR]** — consider excluding template dependent code; init<A>/init<B> example
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477077905) — @PiotrZSL **[REGULAR]** — tests with base class; fix would change semantics in templates
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488581818) — @PiotrZSL **[REGULAR]** — add -fno-delayed-template-parsing to avoid template problems on Windows

### Handle macros: IgnoreMacros option and tests with macro values/whole variable

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488585886) — @PiotrZSL **[REGULAR]** — support for macros needed; tests; IgnoreMacros option
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1490070676) — @SimplyDanny **[REGULAR]** — author: strict, any macro-origin element ignored; unsure about whole-expr macros
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496120774) — @PiotrZSL **[REGULAR]** — continue on designated / macro elements

### Handle anonymous structs/unions/classes with anonymous fields

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477080361) — @PiotrZSL **[REGULAR]** — handle anonymous structs/unions; ignore them; tests

### Handle base classes with fields: exclude in first version

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477077905) — @PiotrZSL **[REGULAR]** — exclude classes with base class with fields in first version

### Handle default member initializers (CXXDefaultInitExpr)

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477078151) — @PiotrZSL **[REGULAR]** — add tests where everything is default

### Matchers must not match implicit/lambda-generated records (restrict to non-implicit code)

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#pullrequestreview-2215487247) — @whisperity **[REGULAR]** — lambda capture class with enum+union captures matches; godbolt
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578095138) — @PiotrZSL **[REGULAR]** — use IgnoreUnlessSpelledInSource to exclude implicit code

### Exclude system headers; use global option

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2437478075) — @PiotrZSL **[REGULAR]** — consider excluding system headers
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2539603468) — @jjmarr-amd — global option to exclude system headers?
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2612969912) — @zwuis **[REGULAR]** — done in #151035

## 9. Tests


### Test RUN lines: don't invent prefixes/check names; omit alias check-names like other alias tests

- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3179566678) — @vbvictor **[REGULAR]** — what is `c++20-or-latermisc`? surprised this works
- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3179568869) — @vbvictor **[REGULAR]** — omit these like other tests with aliases

### Remove unnecessary CHECK-MESSAGES lines

- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3179567287) — @vbvictor **[REGULAR]** — we can just remove it

### Avoid cross-module dependencies in module unit tests

- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3179576784) — @vbvictor **[REGULAR]** — don't like deps on misc inside google module tests; leave todo to migrate to lit

### Every fix-it must be demonstrated with CHECK-FIXES in tests

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685270275) — @njames93 — if you emit fixes, you must demonstrate in test with CHECK-FIXES

### Test comments in the middle of code (e.g. int a = /*x*/ 5;)

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685273903) — @PiotrZSL **[REGULAR]** — missing test for comment in middle of code
- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#pullrequestreview-2189755642) — @PiotrZSL **[REGULAR]** — few tests missing, with comments in middle of code

### Add deliberately failing/negative tests for patterns not yet matched

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#issuecomment-2314719701) — @whisperity **[REGULAR]** — added deliberately failing tests for missed patterns

### Add templates, macros and nested scenarios to tests

- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#issuecomment-4207872070) — @vbvictor **[REGULAR]** — add tests with templates/macros and nested throw-catch
- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#pullrequestreview-4077820851) — @unterumarmung **[REGULAR]** — 13-case test list: function try blocks, nested, templates, lambdas, shadowing

### Test function try blocks, nested/consecutive try, lambdas, local classes, shadowing, comments

- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#pullrequestreview-4077820851) — @unterumarmung **[REGULAR]** — detailed list of 13 test scenarios
- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3053980874) — @localspook **[REGULAR]** — nested catch: throw outer FP not verified which variable
- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3789693814) — @zhangweize9-cyber — consider throw outer in nested contexts

### Negative tests: check_clang_tidy already fails on unexpected warnings; CHECK-MESSAGES-NOT is clutter

- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3053957074) — @localspook **[REGULAR]** — check_clang_tidy fails tests with unexpected warnings; NOT is clutter
- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3053823643) — @unterumarmung **[REGULAR]** — for negative cases use CHECK-MESSAGES-NOT (later disputed)
- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3054031695) — @localspook **[REGULAR]** — points to responsible line in check_clang_tidy.py

### Test in old language standards when check applies (-std=c++98-or-later)

- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3053925426) — @localspook **[REGULAR]** — easy to test C++98 here

### Test with all options via check-suffixes in RUN lines

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508384811) — @localspook **[REGULAR]** — suggests RUN lines with -check-suffixes=LEFT and option config

### Test parenthesized expressions and verify line/column numbers

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508954272) — @zwuis **[REGULAR]** — missing tests with parenthesized expressions
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508958045) — @zwuis **[REGULAR]** — verify line and column numbers

### Every code path needs a test

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508937343) — @zwuis **[REGULAR]** — please add tests for this case
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508942632) — @zwuis **[REGULAR]** — ditto missing tests

### Add negative tests for near-miss literals (long int a = 1L)

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2326708501) — @vbvictor **[REGULAR]** — add test for `long int a = 1L` to check no warning on long literal
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2334268343) — @brenfwd — author: done

### Place CHECK-MESSAGES directly below the triggering line

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1324317195) — @martinboehme — put directly below the line that triggers the diagnostic

### Test default option values for each default type (boost::function)

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988083665) — @denzor200 **[REGULAR]** — provide at least trivial test for boost::function and other default wrappers
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1990401090) — @HerrCai0907 **[REGULAR]** — boost::function covered by self-defined Fn

### Tests can't include boost headers: define minimal stand-ins in the test (noncopyable)

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1990403619) — @HerrCai0907 **[REGULAR]** — impossible to add boost header in lit test
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1991268752) — @denzor200 **[REGULAR]** — define boost::noncopyable yourself in test
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1991312312) — @denzor200 **[REGULAR]** — also provide C++11 version of noncopyable
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988087826) — @denzor200 **[REGULAR]** — test the C++03 way to make class noncopyable

### Test all capture variants: [this], [&], [=], and lambda without this capture

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988113196) — @denzor200 **[REGULAR]** — [&] and [=] also capture this
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1988132233) — @denzor200 **[REGULAR]** — add test with lambda that doesn't capture this; no warning
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1987852640) — @PiotrZSL **[REGULAR]** — what about default member initializer with lambda capturing this?
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1991878262) — @HerrCai0907 **[REGULAR]** — add test

### Test forward-declared enums and empty enums (no requirement)

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2055585172) — @PiotrZSL **[REGULAR]** — add test for enum forward declaration and enum without enumerators
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2235138385) — @balazske — tests added

### Test compound assignments, extern, long chains, lambdas, constexpr, decltype/alignof

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r2776100300) — @vbvictor **[REGULAR]** — add tests with += and -=
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r2776110850) — @vbvictor **[REGULAR]** — extern, longer chains, lambdas, constexpr, decltype/alignof
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r3051630791) — @balazske — tests added
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r2823273167) — @balazske — constinit unimportant; compile-time cycles are errors

### Add regression test where the overlapping arg isn't the first

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835540735) — @nicovank **[REGULAR]** — test sprintf(buf, '%d%s', 0, buf)

### Document false negatives in tests with comments

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1905429860) — @Xazax-hun — add comments for false negatives

### Test typedef/using aliases of the matched types

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1958662039) — @PiotrZSL **[REGULAR]** — add tests where smart ptr is behind typedef
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1960120757) — @vbvictor **[REGULAR]** — added tests with using/typedefs
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1960125260) — @vbvictor **[REGULAR]** — added tests for all listed types

### Test files: reuse shared Inputs headers; merge option tests via multiple RUN lines

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1966840603) — @PiotrZSL **[REGULAR]** — include shared smart-ptr Inputs headers
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1966840995) — @PiotrZSL **[REGULAR]** — merge into main test with 2 RUN lines and suffix
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1971793822) — @vbvictor **[REGULAR]** — author prefers separate files

### Add tests for ++b and fix wrong bug-free example (&table[5])

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598628009) — @PiotrZSL **[REGULAR]** — add tests for ++b
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598642930) — @PiotrZSL **[REGULAR]** — add test for bugfree scenario
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618316945) — @Discookie — snippet meant Object &ref?
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633743116) — @PiotrZSL **[REGULAR]** — Object* ptr = &table[5];
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618285684) — @Discookie — added nice catch
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1665482601) — @Discookie — typo fixed

### Add CHECK-FIXES for each warning with fix

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2648422279) — @localspook **[REGULAR]** — add CHECK-FIXES for nested braces
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2648427125) — @localspook **[REGULAR]** — CHECK-MESSAGES and CHECK-FIXES suggestion for C test

### Test naming nits in tests (one, two, three)

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2648424343) — @localspook **[REGULAR]** — 'one, two, three' reads more smoothly

### Add tests with newline at EOF in test files

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2658967945) — @EugeneZelenko **[REGULAR]** — please add newline

### Negative tests: use CHECK-MESSAGES-NOT; unclear test layouts

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2772712665) — @HerrCai0907 **[REGULAR]** — test looks weird; unclear which code is outside guarded area
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2772743065) — @thorsten-klein — author asks how to check no warning
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2772958103) — @vbvictor **[REGULAR]** — use CHECK-MSG-NOT or rely on FileCheck unmatched diagnostics

### Use -check-header instead of YAML export-fixes for header tests

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3663381114) — @vbvictor **[REGULAR]** — -check-header (PR #175735) may remove need for yaml
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3668476372) — @thorsten-klein — author keeps YAML; same-basename headers collide; mentions Claude answer

### Test use-after-assignment (no move possible) cases

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2759416200) — @vbvictor **[REGULAR]** — add tests when source is used after assignment

### Test const/thread_local/extern variables; check previous attempts' test cases

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2759544151) — @vbvictor **[REGULAR]** — variables const/thread_local/extern; refer to D137205

### Use exact column numbers in CHECK-MESSAGES

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2759418858) — @vbvictor **[REGULAR]** — use exact column number elsewhere in tests

### Tests for lambdas, shadowing, templates, macros (Contributing "making your check robust")

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774179560) — @vbvictor **[REGULAR]** — add tests with lambdas, shadowing, templates, macros; link to Contributing.html

### Negative tests where std::move already written

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2777355027) — @vbvictor **[REGULAR]** — add negative cases when std::move already present
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2777423150) — @serge-sans-paille — added a few

### Add tests for base class, defaults, anonymous types, aggregate in aggregate, implicit conversion

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477077905) — @PiotrZSL **[REGULAR]** — tests with base class
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477078151) — @PiotrZSL **[REGULAR]** — tests all-default
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477080361) — @PiotrZSL **[REGULAR]** — tests anonymous
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488585285) — @PiotrZSL **[REGULAR]** — aggregate in aggregate x = {5,{1}} and implicit conversion
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488583986) — @PiotrZSL **[REGULAR]** — this case could be supported {.i=1, .s={2}} or documented
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-1937763287) — @SimplyDanny **[REGULAR]** — author added most of suggested examples as tests

### Use current -config format for options in tests

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496127553) — @PiotrZSL **[REGULAR]** — use new format config CheckOptions list

### Windows test failures: investigate; may reveal real bugs (use-after-free)

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-1961141830) — @SimplyDanny **[REGULAR]** — Windows tests failing, asks for hint
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-1961376587) — @PiotrZSL **[REGULAR]** — crashing on S2 s25 = {.i=1, 2}
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-1962301223) — @SimplyDanny **[REGULAR]** — designators on Windows lack dot; normalization
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-1962478778) — @SimplyDanny **[REGULAR]** — rebased branch fails again
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-1971921344) — @PiotrZSL **[REGULAR]** — valgrind: use-after-free writes garbage into Module.h; run on real code with --fix
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-1972617396) — @SimplyDanny **[REGULAR]** — thanks for fix

### Tests minimal and non-redundant; don't test framework itself

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515904503) — @martinboehme — line redundant; make function void; minimal code per test
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515906368) — @martinboehme — redundant; style fails on unexpected diagnostics
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515907048) — @martinboehme — tests framework rather than check
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515907690) — @martinboehme — redundant
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515909269) — @martinboehme — does this need a chain this long?
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521198080) — @Discookie — author: // no-warning comment instead?
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521205366) — @Discookie — obsolete test from early version
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521207204) — @Discookie — only 3 needed; got carried away
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521395220) — @Discookie — will rewrite to be concise
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1615879192) — @martinboehme — remove unused parameters d and e

### Tests: templates (uninstantiated), macros, enum class, custom underlying types

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578558905) — @isuckatcs — templates, custom underlying types, enum class
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685628746) — @5chmidti **[REGULAR]** — uninstantiated template with non-dependent members and macros

### Tests: use [[@LINE+1]] and prefix-only CHECK-MESSAGES

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578106970) — @PiotrZSL **[REGULAR]** — use [[@LINE+1]]
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1611308768) — @whisperity **[REGULAR]** — no need to repeat full message

### Tests: use spaces not tabs; informative struct names

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578529999) — @isuckatcs — name invalid testcase MaybeTaggedUnion
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578535034) — @isuckatcs — file uses tabs
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578537668) — @isuckatcs — comment fix

### Tests: use true/false for boolean option values

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685620908) — @5chmidti **[REGULAR]** — use true and false for boolean flags

### Test every capture syntax from cppreference; pack expansion, init-captures, *this

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417631471) — @vbvictor **[REGULAR]** — test capture syntax forms from cppreference
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417618581) — @vbvictor **[REGULAR]** — test [&ref = x, =, z = x + 5]
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417726478) — @jjmarr-amd — default specifier must come first
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433669152) — @jjmarr-amd — can't fix pack expansion lambdas; dependent
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433821151) — @jjmarr-amd — init-capture only valid C++20
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433518840) — @jjmarr-amd — checker handled case wrong
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2388195757) — @jjmarr-amd — compilation error result
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2402534711) — @jjmarr-amd — shouldn't this capture value by value?

### Split tests per standard: -std=c++11,c++14,c++17 and c++20-or-later with check-suffixes

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433817936) — @vbvictor **[REGULAR]** — different runs for different standards
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433857916) — @localspook **[REGULAR]** — two ways: separate cxx20 file or suffixes with #if guards
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433922165) — @vbvictor **[REGULAR]** — put in Contributing tests guide
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2437182659) — @jjmarr-amd — done

### Justify unusual test flags (-Wno-vla-extension)

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417644454) — @vbvictor **[REGULAR]** — why -Wno-vla-extension? remove or second run
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417715516) — @jjmarr-amd — implicit VLA capture is clang extension; necessary
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2418031117) — @vbvictor **[REGULAR]** — leave as is

### Test names/loops: remove unnecessary loops; avoid mentioning development crashes

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2539622972) — @localspook **[REGULAR]** — loop unnecessary
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2539633005) — @localspook **[REGULAR]** — rename no_crash to test_vla

### Test fix-it for empty default captures and generic lambdas

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2539690180) — @localspook **[REGULAR]** — test deleting default captures that capture nothing
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2539679428) — @localspook **[REGULAR]** — generic lambda capture lists known; condition should be isDependentType

### Test rvalue operands and every early-return condition in check()

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3658578068) — @vbvictor **[REGULAR]** — add tests with rvalue to test !Sub->isLValue and other conditions

### Test with -std=c++17-or-later rather than fixed standard

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3658565510) — @vbvictor **[REGULAR]** — RUN with -std=c++17-or-later

## 10. Documentation (.rst, examples, options docs, list.rst, alias docs, sphinx warnings)


### Keep documentation statement synchronized with release notes and class description

- [PR #78028 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/78028#discussion_r1451555069) — @EugeneZelenko **[REGULAR]** — please synchronize with statement in Release Notes
- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#discussion_r2823172888) — @EugeneZelenko **[REGULAR]** — synchronize release note with first statement in documentation
- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685273300) — @PiotrZSL **[REGULAR]** — doc line should be synchronized with release notes and class description

### Start docs with "This check"

- [PR #78028 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/78028#discussion_r1451555149) — @EugeneZelenko **[REGULAR]** — `This check`.

### Docs should state language-standard requirement ("enabled for C++20 or later")

- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#discussion_r2823169922) — @EugeneZelenko **[REGULAR]** — suggests doc sentence: check is enabled for C++20 or later

### Aliases: move to dedicated alias section in list.rst, as hicpp does

- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3179564275) — @vbvictor **[REGULAR]** — all aliases in alias section

### Module-specific doc content belongs in the module's own doc

- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3179562059) — @vbvictor **[REGULAR]** — should be placed in google-specific doc

### Doc heading underline must match title length

- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3166501419) — @zeyi2 **[REGULAR]** — suggestion fixes RST underline
- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3166466203) — @EugeneZelenko **[REGULAR]** — suggestion removes doc lines

### Aliases/subset checks: document relationship to superset check

- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1418450242) — @PiotrZSL **[REGULAR]** — add info that this is subset of bugprone-unused-return-value

### Docs must not just repeat the diagnostic; include examples and rationale

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685270404) — @njames93 — documentation shouldn't just print the diagnostic

### End files with newline

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685269714) — @njames93 — missing new line

### Keep docs within 80 columns

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1732963446) — @EugeneZelenko **[REGULAR]** — follow 80 characters limit
- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3166514397) — @zeyi2 **[REGULAR]** — maintain 80 chars limit
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1419490910) — @EugeneZelenko **[REGULAR]** — follow 80 char limit

### Remove excessive blank lines in docs

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1734825340) — @EugeneZelenko **[REGULAR]** — excessive newline

### Option docs: consistent casing and defaults

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2507020620) — @EugeneZelenko **[REGULAR]** — Either `Left` or `Right`. Default: `Right`. lowercase?
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2507020680) — @EugeneZelenko **[REGULAR]** — comma-separated list default
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508146763) — @EugeneZelenko **[REGULAR]** — lowercase option values?

### Docs must be backed by the style guide the check enforces

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2321053452) — @carlosgalvezp **[REGULAR]** — no mention of 128-bit floats in google guidelines
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2322111928) — @HerrCai0907 **[REGULAR]** — agree; what is portable 128bit float?

### Do not claim fix-its in list.rst/docs if check provides none

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2322118260) — @HerrCai0907 **[REGULAR]** — this check does not provide fixit

### Keep docs and release notes in sync; use "Warns"

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2325688059) — @EugeneZelenko **[REGULAR]** — synchronize with Release Notes

### Use up to 80 columns in docs, wrapping consistently

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2334304312) — @EugeneZelenko **[REGULAR]** — use as much of 80 characters as possible

### Docs wording: restrict to what is recommended (only long double)

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2325679830) — @brenfwd — updated to only recommend against long double

### Deprecation of a module: announce deprecation in docs with removal release

- [PR #162012 (merged)](https://github.com/llvm/llvm-project/pull/162012#discussion_r2404481131) — @EugeneZelenko **[REGULAR]** — doc suggestion wording
- [PR #162012 (merged)](https://github.com/llvm/llvm-project/pull/162012#discussion_r2415116799) — @vbvictor **[REGULAR]** — deprecation notice wording

### Use double back-ticks for language constructs in docs

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1326325355) — @EugeneZelenko **[REGULAR]** — use double back-ticks for language constructs
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1326325554) — @EugeneZelenko **[REGULAR]** — `i.e.`?

### Keep doc statement same as Release Notes

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1326323056) — @EugeneZelenko **[REGULAR]** — synchronize first statement with Release Notes
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1419489506) — @EugeneZelenko **[REGULAR]** — make statement same as in Release Notes

### Docs: explain the primary remediation (make class uncopyable) first

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1997121908) — @denzor200 **[REGULAR]** — first fix: make class uncopyable; 90% real cause
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1997128248) — @denzor200 **[REGULAR]** — others who want copyable will refactor
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1991846288) — @HerrCai0907 **[REGULAR]** — asks whether docs should say how to limit and mention dangling this

### Docs: code examples and comments accurate

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1995568242) — @vbvictor **[REGULAR]** — doc example comment suggestion
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1995568694) — @vbvictor **[REGULAR]** — doc example comment suggestion
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1995570013) — @vbvictor **[REGULAR]** — doc wording: method or passing this pointer

### Docs: remove stray blank lines

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1987859990) — @PiotrZSL **[REGULAR]** — remove one empty line

### Docs wording: precise "Detects ..." and describe scoped/non-scoped enums, unions

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2056207170) — @EugeneZelenko **[REGULAR]** — suggestion Detect default initialization
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2058610058) — @EugeneZelenko **[REGULAR]** — suggestion Detects
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2242802514) — @EugeneZelenko **[REGULAR]** — doc line suggestion
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2242806893) — @EugeneZelenko **[REGULAR]** — doc paragraph on default-init vs not initialized, unions not handled

### Docs: first sentence stands alone as summary used in Release Notes

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r2776148654) — @vbvictor **[REGULAR]** — separate first sentence to give main idea; reuse in ReleaseNotes
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r2776044729) — @vbvictor **[REGULAR]** — doc suggestion Finds cyclical initialization
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-4395285314) — @balazske — first sentence already separate

### Docs: sync with release notes and header description

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1824609730) — @EugeneZelenko **[REGULAR]** — synchronize with Release Notes
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835529013) — @nicovank **[REGULAR]** — sync header comment with documentation
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835543559) — @5chmidti **[REGULAR]** — update with sentence from docs/release notes
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1824709509) — @EugeneZelenko **[REGULAR]** — doc sentence suggestion

### Option docs: describe regex option and defaults

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1824610512) — @EugeneZelenko **[REGULAR]** — regex specifying sprintf family; default
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1824610918) — @EugeneZelenko **[REGULAR]** — default regex (::std)?::sn?printf

### Docs: cite the standard, explain real-world consequences of the UB

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835550450) — @nicovank **[REGULAR]** — cite C23 and POSIX; say what can happen in practice

### Docs: name roles clearly (first arg is the destination buffer)

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835543807) — @5chmidti **[REGULAR]** — calling it buffer makes the issue clearer

### list.rst entry formatting

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835539267) — @nicovank **[REGULAR]** — list.rst line suggestion

### Docs statement same as Release Notes; fill 80 columns

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899157939) — @EugeneZelenko **[REGULAR]** — make statement same as Release Notes
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1929550859) — @EugeneZelenko **[REGULAR]** — fill as much as possible to 80-char limit
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899487081) — @5chmidti **[REGULAR]** — wrap lines to 80 chars

### Docs: grammar fixes ("Having a", "such a typo")

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899487164) — @5chmidti **[REGULAR]** — Having a
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899487437) — @5chmidti **[REGULAR]** — such a typo

### Docs: follow style (no parentheses on `reset` etc.), add default option values, fully-qualified names

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899207080) — @vbvictor **[REGULAR]** — removed parentheses in reset to follow style
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1927527226) — @EugeneZelenko **[REGULAR]** — please add default value
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1957096508) — @PiotrZSL **[REGULAR]** — add fully qualified

### Docs: mention fixes require --fix-notes

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1966840762) — @PiotrZSL **[REGULAR]** — mention fixes enabled via --fix-notes
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1964872972) — @vbvictor **[REGULAR]** — fixes only with --fix-notes so no mistakes in normal run

### Docs: keep option default list in sync with code (DefaultSmartPointers)

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1958646270) — @PiotrZSL **[REGULAR]** — out of sync; change DefaultSmartPointers to match
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1958646967) — @PiotrZSL **[REGULAR]** — boost has scoped_ptr not unique_ptr
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1964527355) — @denzor200 **[REGULAR]** — ::boost::unique_ptr -> ::boost::scoped_ptr
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1966840288) — @PiotrZSL **[REGULAR]** — doc suggestion scoped_ptr
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1966847349) — @PiotrZSL **[REGULAR]** — about default settings for configuration option

### Docs: warn about incorrect fix-its on user-defined types

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1965655460) — @vbvictor **[REGULAR]** — note in docs that fix-its may be wrong for user types
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2676086944) — @vbvictor **[REGULAR]** — docs note for non-default smart pointers

### Document option default values

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618950143) — @EugeneZelenko **[REGULAR]** — what is default value?
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1623832840) — @Discookie — default false added
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633722137) — @PiotrZSL **[REGULAR]** — suggested option description

### Docs: put links to rules at the end; single backticks for option values

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618948774) — @EugeneZelenko **[REGULAR]** — links to rules usually placed at end
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618949682) — @EugeneZelenko **[REGULAR]** — single back-ticks for option values
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1623832622) — @Discookie — author asks about placement relative to Options
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1624596934) — @EugeneZelenko **[REGULAR]** — Yes (put at end)
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598540078) — @EugeneZelenko **[REGULAR]** — should be at the end

### Docs: explain why (vtable pointer / size mismatch) and be accurate

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598639125) — @PiotrZSL **[REGULAR]** — apply not only to polymorphic; write why
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633735969) — @PiotrZSL **[REGULAR]** — different sizes also applies to non-polymorphic
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633734636) — @PiotrZSL **[REGULAR]** — derived with new methods ok; only size matters
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633742371) — @PiotrZSL **[REGULAR]** — mention may crash due to size mismatch vtable pointer invalid
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1618301544) — @Discookie — author: better be specific; standard highlights polymorphic
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633739141) — @PiotrZSL **[REGULAR]** — wrap line; move link to new line
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1647540281) — @Discookie — added
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1647540848) — @Discookie — changed description with name
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598505926) — @5chmidti **[REGULAR]** — reflow to 80 columns

### Docs wording and accuracy (macros not analyzed)

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2648418532) — @localspook **[REGULAR]** — doc bullet wording suggestion
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2648419237) — @localspook **[REGULAR]** — check currently doesn't analyze code inside macros

### Docs for a generalized check must be self-contained (not rely on project coding standards)

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2715751365) — @zeyi2 **[REGULAR]** — expand docs; llvm-header-guard relied on LLVM Coding Standards; add examples
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2768076284) — @vbvictor **[REGULAR]** — for general audience be verbose about what check does
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2749721650) — @vbvictor **[REGULAR]** — what do you mean by fixes? elaborate corrections
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2716808107) — @thorsten-klein — author added examples

### Option documentation: put examples inside option descriptions (like const-correctness)

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2749725000) — @vbvictor **[REGULAR]** — add example to each option like const-correctness
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2733271200) — @zwuis **[REGULAR]** — duplicate example

### Option docs: describe separators, list semantics, defaults, and format consistently

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2715910773) — @zwuis **[REGULAR]** — semicolon-separated list; only '/' separator; document HeaderDirs: include/subdir
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2737346006) — @EugeneZelenko **[REGULAR]** — suggested option text with default
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2769735222) — @EugeneZelenko **[REGULAR]** — Default is `false`; consistency with previous description
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2769736166) — @EugeneZelenko **[REGULAR]** — Default is `false`
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3652746827) — @EugeneZelenko **[REGULAR]** — A Boolean that controls whether ... suggested wording
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3652747916) — @EugeneZelenko **[REGULAR]** — A Boolean controls pragma once allowed
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3652758216) — @EugeneZelenko **[REGULAR]** — consistency with next option description
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2732742698) — @EugeneZelenko **[REGULAR]** — warning block for HeaderDirs search
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2769729755) — @EugeneZelenko **[REGULAR]** — HeaderDirs wording
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2769731886) — @EugeneZelenko **[REGULAR]** — matches header path example

### Docs: rst syntax details (indent, option roles) and sync with release notes

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2769727233) — @EugeneZelenko **[REGULAR]** — synchronize with Release Notes
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2768235543) — @thorsten-klein — author hopes rst syntax correct
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2717570124) — @EugeneZelenko **[REGULAR]** — suggestion removes doc lines
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2732743487) — @EugeneZelenko **[REGULAR]** — suggestion
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2732745631) — @EugeneZelenko **[REGULAR]** — suggestion

### Docs are migrating from .rst to .md; follow current format

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3647120524) — @EugeneZelenko **[REGULAR]** — please convert to Markdown format
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3652181295) — @thorsten-klein — author confused: only .md file in directory
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3652252640) — @zwuis **[REGULAR]** — we are migrating rst to md

### Docs: path examples formatting

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3023137078) — @EugeneZelenko **[REGULAR]** — path example suggestion
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3581301732) — @EugeneZelenko **[REGULAR]** — suggestion

### list.rst entry: correct fix-it column and format

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3663362729) — @vbvictor **[REGULAR]** — list.rst row suggestion with 'Yes'
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3668383511) — @thorsten-klein — CI failed after list.rst change

### Add documentation and list.rst entry; use add_new_check.py to scaffold

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#pullrequestreview-3745643450) — @zeyi2 **[REGULAR]** — add documentation and list.rst entry
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#pullrequestreview-3745653222) — @vbvictor **[REGULAR]** — run add_new_check.py and see what it produces

### list.rst entries format

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2760509047) — @EugeneZelenko **[REGULAR]** — list.rst row suggestion

### Doc line removal

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2760509496) — @EugeneZelenko **[REGULAR]** — suggestion removes doc line

### Docs: write C++20 as on cppreference

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1485620260) — @EugeneZelenko **[REGULAR]** — `C++20` as in cppreference

### Docs: 80 columns; mention -Wc99-designator and -Wc++20-designator

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488576714) — @PiotrZSL **[REGULAR]** — too long lines, 80 max
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488579563) — @PiotrZSL **[REGULAR]** — add comment about -Wc99-designator (mixed) and -Wc++20-designator

### Docs: _Nullable/_Nonnull capitalization; accurate examples

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515881565) — @martinboehme — annotations should be upper-case _Nullable/_Nonnull

### Docs: examples like `return p ? *p : 0;`

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r2161654469) — @denzor200 **[REGULAR]** — return p ? *p : 0 ?

### Docs wording & capitalization: Clang-tidy, double backticks, "check"

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514812271) — @EugeneZelenko **[REGULAR]** — `Clang-tidy`
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514813482) — @EugeneZelenko **[REGULAR]** — double back-ticks for language constructs
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514814377) — @EugeneZelenko **[REGULAR]** — `check`
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r2161674933) — @EugeneZelenko **[REGULAR]** — average Clang-Tidy check wording

### Docs 80 columns; sync with release notes

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521612037) — @EugeneZelenko **[REGULAR]** — synchronize with Release Notes
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r2245634175) — @EugeneZelenko **[REGULAR]** — follow 80 characters limit

### list.rst: remove "Yes" when check provides no fixes

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578098725) — @PiotrZSL **[REGULAR]** — check does not provide fixes; remove 'Yes'

### Docs: describe heuristic honestly and mention what is covered (struct vs class)

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1577966105) — @EugeneZelenko **[REGULAR]** — check detects pattern heuristically
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578525698) — @isuckatcs — matcher only matches struct

### Docs: examples must use same naming convention as source and match actual diagnostics

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578526531) — @isuckatcs — use same naming convention as source in examples
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578527692) — @isuckatcs — keep in sync with actual diagnostics
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1611296841) — @whisperity **[REGULAR]** — example warning with counts

### Docs: explain heuristic option, case-insensitivity, defaults, 80 columns

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685587168) — @5chmidti **[REGULAR]** — suggested wording for last enum constant
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685588424) — @5chmidti **[REGULAR]** — sentence confusing; rewrite
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685594625) — @5chmidti **[REGULAR]** — 80 column limit
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685616347) — @5chmidti **[REGULAR]** — mention case-insensitive
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701844740) — @whisperity **[REGULAR]** — illustrated counter enum examples
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1707035745) — @isuckatcs — wording
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1707037014) — @isuckatcs — wording auxiliary values
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1707038857) — @isuckatcs — wording aliases

### Docs: use :option: roles with explicit true/false states

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1763334666) — @EugeneZelenko **[REGULAR]** — When :option:`EnableCountingEnumHeuristic` is false
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1763334994) — @EugeneZelenko **[REGULAR]** — is true
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1763335499) — @EugeneZelenko **[REGULAR]** — options do nothing if heuristic false
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1763336101) — @EugeneZelenko **[REGULAR]** — default of suffixes
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1763336645) — @EugeneZelenko **[REGULAR]** — prefixes empty
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1763337293) — @EugeneZelenko **[REGULAR]** — suffix example
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1763337629) — @EugeneZelenko **[REGULAR]** — is count;size
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1763339540) — @EugeneZelenko **[REGULAR]** — prefix example
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1763339981) — @EugeneZelenko **[REGULAR]** — StrictMode false
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1763340308) — @EugeneZelenko **[REGULAR]** — StrictMode true

### Docs: heading levels and stray lines

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701793706) — @whisperity **[REGULAR]** — line not needed
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701842596) — @whisperity **[REGULAR]** — heading underline
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701843185) — @whisperity **[REGULAR]** — heading underline
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701845119) — @whisperity **[REGULAR]** — heading underline

### Docs: cite sources properly; give real justification example (dangling ref)

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2376866242) — @vbvictor **[REGULAR]** — place a link
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2376869426) — @vbvictor **[REGULAR]** — is it legal to link; behind paywall
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2376906909) — @jjmarr-amd — more detailed citation possible
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2376952189) — @vbvictor **[REGULAR]** — add example with dangling ref and named captures
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2377013788) — @jjmarr-amd — justification thin; just a style opinion

### Docs: avoid meaningless statements; wording

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2415412086) — @HerrCai0907 **[REGULAR]** — avoid meaningless statements
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433248615) — @localspook **[REGULAR]** — 'reminds ... to know' unnatural

### Docs: omit empty parentheses in lambdas

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433237678) — @localspook **[REGULAR]** — can omit empty parentheses
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433915319) — @vbvictor **[REGULAR]** — keep [](){} since familiar
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433919545) — @jjmarr-amd — didn't know optional
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433925428) — @localspook **[REGULAR]** — ok leaving as is

### Docs: mention fix-its provided; document unsupported cases (VLA, member-function callees)

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2437487257) — @PiotrZSL **[REGULAR]** — mention somewhere that check provides autofixes
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417100275) — @vbvictor **[REGULAR]** — document VLA captures not warned
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#pullrequestreview-3574383195) — @zwuis **[REGULAR]** — document option; doesn't work for member callees like std::ranges::all_of
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2414240339) — @EugeneZelenko **[REGULAR]** — move before list of guidelines
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2414244139) — @jjmarr-amd — seemed post-script

### Docs: keep punctuation; fix documentation linter warnings

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2539465087) — @EugeneZelenko **[REGULAR]** — missing punctuation?
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3850216298) — @EugeneZelenko **[REGULAR]** — take care of documentation linter warnings

### list.rst: alphabetical; "Yes" when fix provided

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433177725) — @localspook **[REGULAR]** — move up alphabetical; 'Yes' since fixes
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2434118819) — @EugeneZelenko **[REGULAR]** — alphabetical order
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2434121282) — @jjmarr-amd — forgot to git push

### Docs now Markdown (.md)

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3744184473) — @EugeneZelenko **[REGULAR]** — please convert to Markdown format

## 11. Release notes


### Keep release note in sync with documentation first sentence

- [PR #78028 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/78028#discussion_r1451555069) — @EugeneZelenko **[REGULAR]** — release note must match docs
- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#discussion_r2823172888) — @EugeneZelenko **[REGULAR]** — synchronize with first statement in documentation
- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685273300) — @PiotrZSL **[REGULAR]** — doc line synchronized with release notes

### Release notes: end sentences with a full stop

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685270530) — @njames93 — end sentences with a full stop
- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685273268) — @PiotrZSL **[REGULAR]** — missing dot at the end

### Release notes entries must be sorted correctly

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685482386) — @5chmidti **[REGULAR]** — sort release note after modernize-min-max-use-initializer-list

### Release notes: keep 80-column limit; do not mention pre-existing aliases unnecessarily

- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3166514397) — @zeyi2 **[REGULAR]** — maintain 80 chars limit in release notes
- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3166509941) — @zeyi2 **[REGULAR]** — no need to mention hicpp alias that already existed

### Follow formatting of previous release's Release Notes

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1732963317) — @EugeneZelenko **[REGULAR]** — see previous release notes for proper formatting

### Release notes need a one-sentence description

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2507020013) — @EugeneZelenko **[REGULAR]** — missing one sentence description

### Keep docs and release notes in sync; use "Warns"

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2325688324) — @EugeneZelenko **[REGULAR]** — just `Warns`?

### Keep release note identical to doc first sentence

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1326323056) — @EugeneZelenko **[REGULAR]** — sync with release notes
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1419489506) — @EugeneZelenko **[REGULAR]** — same as release notes

### Add Release Notes entry for every new check

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#pullrequestreview-2787574129) — @EugeneZelenko **[REGULAR]** — please add Release Notes entry
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#pullrequestreview-3762158968) — @vbvictor **[REGULAR]** — please add ReleaseNotes about new check
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#pullrequestreview-4219919057) — @NagyDonat **[REGULAR]** — mention check in changelog just before merging
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r3051602121) — @balazske — author defers release notes due to merge conflicts

### Release notes entries in alphabetical order by check name

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2058609198) — @EugeneZelenko **[REGULAR]** — keep alphabetical order by check name

### Release notes wording: "Detects ..." consistent with docs

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2058609730) — @EugeneZelenko **[REGULAR]** — suggestion wording

### Release notes: sync with docs and use "Warns"/"Finds" wording with double backticks

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1824608856) — @EugeneZelenko **[REGULAR]** — release note suggestion
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1824709149) — @EugeneZelenko **[REGULAR]** — release note suggestion Warns if any arguments

### Rebase onto main after branch cut; release notes were cleared

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2624833501) — @EugeneZelenko **[REGULAR]** — release notes cleared after branch

### Keep the check's description sentence identical across header, docs first line, release notes

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598451780) — @5chmidti **[REGULAR]** — release note missing

### Release notes: describe the check accurately; alias info; check previous release format

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633725614) — @PiotrZSL **[REGULAR]** — change description to point at polymorphic-object
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1633753126) — @PiotrZSL **[REGULAR]** — add info about new alias; check previous release notes
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1644039777) — @Discookie — author added alias info and doc redirect

### Mention new check in Release Notes

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2052812919) — @EugeneZelenko **[REGULAR]** — please mention new check in Release Notes

### Release note: one sentence only; rest belongs in docs

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2717567492) — @EugeneZelenko **[REGULAR]** — one sentence is enough; everything else belongs to documentation
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2715699431) — @zeyi2 **[REGULAR]** — suggests 'Finds and fixes header guards.'

### Release note: use standard "New :doc:`check` check." format

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2715711336) — @zeyi2 **[REGULAR]** — suggestion for standard New :doc: entry

### Release notes must be alphabetically ordered; the lit alphabetical-order test enforces it

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2769724728) — @EugeneZelenko **[REGULAR]** — keep alphabetical order; docs linter job wasn't launched
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2770189181) — @thorsten-klein — author ran check locally and had to place elsewhere
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2770218740) — @thorsten-klein — alphabetical-order.test fails at suggested place
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2770274673) — @thorsten-klein — needed a newline in ReleaseNotes.rst

### Release notes wrapping

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3581302919) — @EugeneZelenko **[REGULAR]** — release note line suggestion
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2769720831) — @EugeneZelenko **[REGULAR]** — suggestion removes lines

### Put clang-tidy release notes in clang-tools-extra/docs/ReleaseNotes.rst "New checks" section

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2759398781) — @zeyi2 **[REGULAR]** — move into clang-tools-extra/docs/ReleaseNotes.rst New checks
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2759407507) — @vbvictor **[REGULAR]** — should go into clang-tools-extra ReleaseNotes

### Release note synchronize with docs first statement

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2760512009) — @EugeneZelenko **[REGULAR]** — synchronize with first statement in documentation

### Release note: "Finds ..." describing behaviour without referring to the check

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477075991) — @PiotrZSL **[REGULAR]** — better just 'Finds ...'; point what check does

### Release notes alphabetical by check name

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488537922) — @EugeneZelenko **[REGULAR]** — keep alphabetical order by check name

### Mention the new check in Release Notes, alphabetical, 80 columns, omit "This check"

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#pullrequestreview-1920274323) — @EugeneZelenko **[REGULAR]** — mention new check in Release Notes
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521611022) — @EugeneZelenko **[REGULAR]** — alphabetical order
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1555887175) — @EugeneZelenko **[REGULAR]** — omit This check
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r2161680997) — @EugeneZelenko **[REGULAR]** — use as much as possible of 80 chars

### Class doc, release notes and first sentence of docs must be in sync

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578096661) — @PiotrZSL **[REGULAR]** — in sync

### Release notes: alphabetical order, one sentence, correct section ("New checks")

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369431312) — @EugeneZelenko **[REGULAR]** — keep alphabetical order
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369432337) — @EugeneZelenko **[REGULAR]** — one sentence is enough
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379506034) — @EugeneZelenko **[REGULAR]** — added to wrong section
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369472633) — @jjmarr-amd — author thought chronological
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2548847230) — @vbvictor **[REGULAR]** — should be in sync with release notes

### Release note must sync with docs first statement

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3610855201) — @EugeneZelenko **[REGULAR]** — synchronize with first statement in documentation

## 12. LLVM coding standards, clang-format, comments, naming, auto, includes


### Use LLVM containers (DenseSet) where appropriate

- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#discussion_r2823164045) — @EugeneZelenko **[REGULAR]** — could DenseSet be used?

### Remove redundant null checks / dead code

- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#discussion_r2829074335) — @localspook **[REGULAR]** — neither of these should be null

### Comments must match implemented code; do not leave comment promising unimplemented logic

- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#discussion_r2829083334) — @localspook **[REGULAR]** — comment present but code to implement it seems absent

### Keep CMakeLists in alphabetical order

- [PR #194807 (merged)](https://github.com/llvm/llvm-project/pull/194807#discussion_r3210823680) — @zeyi2 **[REGULAR]** — maintain alphabetical order

### Use std::move for by-value sink params

- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1417558095) — @PiotrZSL **[REGULAR]** — std::move(CheckedFunctions)

### Make base-class members private/encapsulate

- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1417575116) — @PiotrZSL **[REGULAR]** — make CheckedFunctions and CheckedReturnTypes private

### No stray semicolons / trailing `;`

- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1417569212) — @PiotrZSL **[REGULAR]** — no need for ; at the end

### Use constructor delegation

- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1417567127) — @PiotrZSL **[REGULAR]** — maybe use constructor delegate
- [PR #73119 (merged)](https://github.com/llvm/llvm-project/pull/73119#discussion_r1417574283) — @PiotrZSL **[REGULAR]** — or constructor argument

### Make file-local helpers static

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1452940804) — @HerrCai0907 **[REGULAR]** — static

### Remove debug output (dump) before submission

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1452944481) — @HerrCai0907 **[REGULAR]** — clean dump

### Prefer methods on data class over many overloads

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1452946755) — @HerrCai0907 **[REGULAR]** — dislike many overloads; make them methods of ChainedComparisonData

### Prefer simple naming (v0, v1...) to simplify code

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1452940403) — @HerrCai0907 **[REGULAR]** — code simpler using v0, v1

### Remove unused includes

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1461085199) — @5chmidti **[REGULAR]** — unused include <array>

### Avoid unneeded `.str()` on SmallString

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1461087113) — @5chmidti **[REGULAR]** — SmallString converts to StringRef; .str() not needed

### Hoist common sub-expressions out of if statements

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1461096478) — @5chmidti **[REGULAR]** — get LHS/RHS before if stmts

### Simplify control flow of boolean-returning helpers

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#discussion_r1461103509) — @5chmidti **[REGULAR]** — extract overloads return bool so || works instead of if/else-if

### Clang-format the patch before approval

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#pullrequestreview-1835481996) — @5chmidti **[REGULAR]** — LGTM (-formatting)

### End comments with a full stop

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685271136) — @njames93 — missing full stop at end of a comment

### Do not explicitly override defaulted destructor / unused callbacks

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685272253) — @njames93 — explicit defaulted destructor unnecessary
- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685272540) — @njames93 — callback never runs, no need to override

### Prefer private inheritance of CommentHandler

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685273252) — @njames93 — simpler to privately inherit CommentHandler

### Explain regexes in comments

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#discussion_r1685302430) — @HerrCai0907 **[REGULAR]** — could you explain more about the regex in the comment?

### Clang-format the patch; keep comment banner lengths consistent

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1731349719) — @EugeneZelenko **[REGULAR]** — please clang-format
- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1731349137) — @EugeneZelenko **[REGULAR]** — make same length as closing comment
- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1731351330) — @EugeneZelenko **[REGULAR]** — header banner length
- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1731446592) — @whisperity **[REGULAR]** — banner can't be fixed without removing -*- C++ -*- which should stay for emacs

### Do not use auto when the type is not spelled in the initializer; do use it when it is

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1731350906) — @EugeneZelenko **[REGULAR]** — type explicit in statement, use auto/const auto* per suggestion
- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1734823817) — @EugeneZelenko **[REGULAR]** — auto should not be used - type is not spelled explicitly

### Remove unused variables/bindings

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1733450434) — @nicovank **[REGULAR]** — doesn't seem like anything from this is used
- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#discussion_r1733523465) — @nicovank **[REGULAR]** — this is unused

### Use assert for invariants that can't be null

- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#discussion_r3053786630) — @unterumarmung **[REGULAR]** — MatchedThrow never null; use assert
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508380716) — @localspook **[REGULAR]** — this can be an assert

### Use static functions instead of anonymous namespace

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2507019163) — @EugeneZelenko **[REGULAR]** — no need for anonymous namespace; static enough

### Use const for locals (LLVM style in clang-tidy)

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2507019443) — @EugeneZelenko **[REGULAR]** — const StringRef / const std::string suggestions
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508143609) — @EugeneZelenko **[REGULAR]** — suggestion
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508144781) — @EugeneZelenko **[REGULAR]** — const std::string OpsCSV
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508145655) — @EugeneZelenko **[REGULAR]** — const StringRef LText/RText
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508146009) — @EugeneZelenko **[REGULAR]** — const SourceLocation/OpRange
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508146342) — @EugeneZelenko **[REGULAR]** — const StringRef Trim
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508379076) — @localspook **[REGULAR]** — const StringRef NewOp
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508379319) — @localspook **[REGULAR]** — return StringRef from helper

### Remove useless comments

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2507019867) — @EugeneZelenko **[REGULAR]** — useless comment
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508145430) — @EugeneZelenko **[REGULAR]** — suggestion removes lines

### Remove unused declarations/definitions from header and cpp

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2508383414) — @localspook **[REGULAR]** — this isn't needed; delete .cpp definition too

### Remove empty/needless doc & test lines (suggested deletions)

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2320395893) — @EugeneZelenko **[REGULAR]** — suggestion removes lines in docs
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2320396309) — @EugeneZelenko **[REGULAR]** — suggestion removes lines in test

### Use const auto when type is spelled; dyn_cast_if_present for nullable

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2320472208) — @EugeneZelenko **[REGULAR]** — const auto QualLoc suggestion
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2320472360) — @EugeneZelenko **[REGULAR]** — dyn_cast<BuiltinType> suggestion
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2325714005) — @vbvictor **[REGULAR]** — dyn_cast_if_present to propagate null, see ProgrammersManual

### Check pointers for null or assert before dereferencing

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2325711176) — @vbvictor **[REGULAR]** — could getTypePtr() return nullptr? check or assert

### Use clang::tidy::<module> namespace, no extra nested namespace

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2325725357) — @vbvictor **[REGULAR]** — use clang::tidy::google namespace; no extra
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2326005606) — @brenfwd — author: consistent with other google checks; out of scope
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2326707459) — @vbvictor **[REGULAR]** — ok keeping as is, rework later

### Use const where possible (but getParents needs non-const)

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2056206199) — @EugeneZelenko **[REGULAR]** — const? same for Parents
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2057716871) — @balazske — getParents requires non-const

### Report/handle clang-tidy self-lint output: suppress with NOLINT or fix

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-3733224719) — @vbvictor **[REGULAR]** — tell us about naming problems from stl/llvm to add to IgnoreRegexp
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-3790792008) — @balazske — asks whether to fix linter errors; some not applicable
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-3794244714) — @vbvictor **[REGULAR]** — bot comments are raw; suppress nodes_begin etc. with NOLINT, others valid

### Avoid surprising operators with mismatched operand types

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r2727426787) — @NagyDonat **[REGULAR]** — why equality operator with different LHS/RHS types? inline instead

### One canonical storage per piece of data

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r2727444923) — @NagyDonat **[REGULAR]** — why store Root separately instead of getRoot() from map

### Use raw_string_ostream; remove unneeded includes (sstream)

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r3143445212) — @zwuis **[REGULAR]** — use llvm::raw_string_ostream
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r3181431734) — @NagyDonat **[REGULAR]** — delete include now that raw_ostream used
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#pullrequestreview-4219919057) — @NagyDonat **[REGULAR]** — don't include sstream

### Use LLVM API helpers (scc_iterator::isAtEnd)

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r3143449219) — @zwuis **[REGULAR]** — can we use scc_iterator::isAtEnd?

### Express intent clearly in code (cycle arrows)

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#discussion_r3210568852) — @vbvictor **[REGULAR]** — nit better express cycle

### Do not use auto unless type is spelled or an iterator

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1824607570) — @EugeneZelenko **[REGULAR]** — auto should not be used if type not spelled explicitly or iterator

### Keep lists in alphabetical order (module registration, CMake, list.rst)

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1903608004) — @EugeneZelenko **[REGULAR]** — keep alphabetical order, same in other list-like places
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1903616119) — @EugeneZelenko **[REGULAR]** — alphabetical order
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1903616200) — @EugeneZelenko **[REGULAR]** — ditto CMakeLists
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1903616282) — @EugeneZelenko **[REGULAR]** — ditto list.rst

### Simplify matchers: callExpr already all-of; remove extra parens/braces

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835541407) — @5chmidti **[REGULAR]** — second pair of parentheses not needed

### Single-statement if has no braces

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835541439) — @5chmidti **[REGULAR]** — nit: single stmt if -> no braces

### Use const llvm::StringRef locals

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1835540995) — @nicovank **[REGULAR]** — const llvm::StringRef suggestion
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#discussion_r1913746680) — @PiotrZSL **[REGULAR]** — llvm::StringRef fine here

### Remove useless conditions

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1928546350) — @HerrCai0907 **[REGULAR]** — looks useless since it returns at end if empty
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1928546504) — @HerrCai0907 **[REGULAR]** — same

### Sort registration alphabetically

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899511728) — @5chmidti **[REGULAR]** — please sort alphabetically

### Do not use auto when type is not spelled

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#discussion_r1899852275) — @EugeneZelenko **[REGULAR]** — auto should not be used here

### Keep the check's description sentence identical across header, docs first line, release notes

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598451780) — @5chmidti **[REGULAR]** — three sentences should be the same

### End files with newline

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#discussion_r1598509153) — @5chmidti **[REGULAR]** — add newline to end of file

### Check unexpected fix-its from other modules before merge

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2124691102) — @Discookie — spurious fixits in results; investigate before merging
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#issuecomment-2180762988) — @Discookie — CodeChecker-specific, doesn't block

### Narrow variable scope; avoid duplicate assignments

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2648414164) — @localspook **[REGULAR]** — const Expr *LastInit suggestion
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2648416517) — @localspook **[REGULAR]** — limit InsertLoc to first if branch
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2660074577) — @zeyi2 **[REGULAR]** — duplicate assignment?
- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2660185186) — @localspook **[REGULAR]** — clang should diagnose redundant assignment; GCC does better

### Prefer SourceRange over two SourceLocations in helper signatures

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2728701771) — @localspook **[REGULAR]** — take a SourceRange for cleaner call sites

### Add tests with newline at EOF in test files

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#discussion_r2658967945) — @EugeneZelenko **[REGULAR]** — newline

### Remove excessive newlines in tests

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2715714377) — @zeyi2 **[REGULAR]** — remove excessive newlines in test files

### Variable naming should reflect meaning (AbsPath instead of Guard)

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2749715543) — @vbvictor **[REGULAR]** — name variable AbsPath; Guard misleading

### Do not modify repo .clang-tidy for new checks unnecessarily

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3055445168) — @vbvictor **[REGULAR]** — should not add anything here; llvm-header-guard exists

### Run clang-format: broken formatting

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2759408295) — @vbvictor **[REGULAR]** — broken formatting
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2759425395) — @vbvictor **[REGULAR]** — broken formatting in header

### Header banner comment must have exact width

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2759414990) — @zeyi2 **[REGULAR]** — file banner suggestion

### Reuse utilities (allDeclRefExprs) and matchers (hasLocalStorage)

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2770403741) — @zwuis **[REGULAR]** — move logic to matchers using hasLocalStorage
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2770414660) — @zwuis **[REGULAR]** — use allDeclRefExprs from DeclRefExprUtils.h
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2771184657) — @serge-sans-paille — thanks for pointer
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2770397258) — @zwuis **[REGULAR]** — pointer type is a scalar type

### Use early return/continue to lower nesting

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774125902) — @vbvictor **[REGULAR]** — early return/continue to lower nesting
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2825472392) — @zwuis **[REGULAR]** — use early continue

### Use const where possible; private fields at end

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774129239) — @vbvictor **[REGULAR]** — could we do const CFG
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774146333) — @vbvictor **[REGULAR]** — const ASTContext
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774159193) — @vbvictor **[REGULAR]** — private fields at end with private specifier
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774203387) — @vbvictor **[REGULAR]** — hopefully same semantics
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774948445) — @serge-sans-paille — not possible

### Do not use auto unless type explicit or iterator

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1477088269) — @EugeneZelenko **[REGULAR]** — don't use auto unless type stated

### Defensive null checks for syntactic form, QualType::isNull; use find over at; const std::string&/StringRef to avoid copies

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488559084) — @PiotrZSL **[REGULAR]** — verify SyntacticForm not null
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1490104571) — @PiotrZSL **[REGULAR]** — verify Designators size in sync to avoid crashes
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1490106576) — @PiotrZSL **[REGULAR]** — early exit if no syntactic form
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496105159) — @PiotrZSL **[REGULAR]** — suggestion early return
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496105545) — @PiotrZSL **[REGULAR]** — suggestion early return
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496114678) — @PiotrZSL **[REGULAR]** — const std::string& no copy
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496115564) — @PiotrZSL **[REGULAR]** — not fan of at; use find
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496116121) — @PiotrZSL **[REGULAR]** — suggest empty check
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496121798) — @PiotrZSL **[REGULAR]** — again const std::string&
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496124056) — @PiotrZSL **[REGULAR]** — consider StringRef
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1496618957) — @PiotrZSL **[REGULAR]** — && !Designator->empty()

### Use llvm::all_of range wrappers

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1490097908) — @PiotrZSL **[REGULAR]** — llvm::all_of with isa<DesignatedInitExpr>
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488560000) — @PiotrZSL **[REGULAR]** — use llvm::all_of

### Public members in check header

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1485639854) — @5chmidti **[REGULAR]** — both are public members

### Naming: function names should say what they do (getUnwrittenDesignators)

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1485640388) — @5chmidti **[REGULAR]** — rename to getUnwrittenDesignators

### Constexpr/constants placement; move constructor after anonymous namespace

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488554066) — @PiotrZSL **[REGULAR]** — move constructor after anonymous namespace
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488554374) — @PiotrZSL **[REGULAR]** — constexpr or inline values

### Add explanatory one-line comments in long check() bodies

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#pullrequestreview-1891705404) — @PiotrZSL **[REGULAR]** — put comments about what next block does

### Auto: not for unspelled types; allowed when type stated in same statement

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514818553) — @EugeneZelenko **[REGULAR]** — do not use auto unless type explicit
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514821223) — @EugeneZelenko **[REGULAR]** — auto fine because type stated
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1555888772) — @EugeneZelenko **[REGULAR]** — dyn_cast with if-init suggestion

### Add doc comments explaining data members

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514921421) — @gribozavr — doc comment explaining what vectors hold
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1514923810) — @gribozavr — comment fix suggestion

### Naming: accurate names (State, containsPointerValue, tryToProve, initializePointerProperties)

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515887742) — @martinboehme — State instead of lattice state
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515892399) — @martinboehme — contains instead of has
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515900826) — @martinboehme — name should be more generic
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515943585) — @martinboehme — why root value?
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515908551) — @martinboehme — function isn't a function call
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521391158) — @Discookie — State works

### Keep class internals private; remove dead/unused code

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515910959) — @martinboehme — why public?
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515912049) — @martinboehme — could be private
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515913557) — @martinboehme — internal details
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521209367) — @Discookie — made public for non-member functions
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521211193) — @Discookie — unused leftover fixed
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521212901) — @Discookie — maps used for note-tags
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1615883451) — @martinboehme — transfer function does nothing, commented out
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1615885343) — @martinboehme — delete struct
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1615891582) — @martinboehme — maps could remain private
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r2032641593) — @Discookie — deleted
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r2260273559) — @Discookie — put behind getters

### Declarations vs definitions: reviewers must be able to find implementation

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1515898791) — @martinboehme — where is ptrValueMatcher defined?
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1521194470) — @Discookie — author points to header; in hindsight meaningless dedup
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1530013345) — @martinboehme — link doesn't work; still can't find implementation
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#discussion_r1615836557) — @martinboehme — found implementation now

### Format code and tests with clang-format (move test file out of excluded dir if needed)

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1577967424) — @EugeneZelenko **[REGULAR]** — run Clang-format over this file
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578104055) — @PiotrZSL **[REGULAR]** — run clang-format on test; move out of test dir to bypass exclude
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1611289590) — @whisperity **[REGULAR]** — should be re-formatted

### Remove excessive newlines

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1577962407) — @EugeneZelenko **[REGULAR]** — excessive newline
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1577968003) — @EugeneZelenko **[REGULAR]** — excessive newline in other files

### Use const for locals/members; checks should not modify AST

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1577963550) — @EugeneZelenko **[REGULAR]** — should be const
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1611296190) — @whisperity **[REGULAR]** — config option values should be const
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701792265) — @whisperity **[REGULAR]** — non-const AST node pointer suspicious

### Local variables and parameters use CamelCase

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578090349) — @PiotrZSL **[REGULAR]** — local variables CamelCase per coding standard
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685581830) — @5chmidti **[REGULAR]** — CamelCase for parameters
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685629641) — @5chmidti **[REGULAR]** — CamelCase lambda parameters
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685630076) — @5chmidti **[REGULAR]** — CamelCase
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1731069264) — @whisperity **[REGULAR]** — all variable names LLVM-formatted CamelCase

### No braces on single-statement control flow

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685630754) — @5chmidti **[REGULAR]** — single statements should not have braces in LLVM
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685630799) — @5chmidti **[REGULAR]** — same
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1766941140) — @HerrCai0907 **[REGULAR]** — use llvm::count_if or remove brace

### Remove leftover in-development comments

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1611294255) — @whisperity **[REGULAR]** — in-development comments remained

### Use size_t/APInt correctly; avoid truncation/overflow with getExtValue

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578441305) — @isuckatcs — use size_t when count cannot be negative
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578444874) — @isuckatcs — assumes signed values; use EnumDecl::getValueRange
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578458828) — @isuckatcs — getExtValue may truncate; compare APInts
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578462613) — @isuckatcs — can overflow; use APInt
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701829022) — @whisperity **[REGULAR]** — std::size_t not guaranteed defined portably
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701824491) — @whisperity **[REGULAR]** — signEquals helper for APSInt

### Prefer LLVM range helpers (enumerate, range_size, min/max, count_if)

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578451009) — @isuckatcs — llvm::enumerate suggestion
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578456809) — @isuckatcs — std::distance / llvm::range_size
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578460315) — @isuckatcs — std::min/std::max
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578506931) — @isuckatcs — range_size suggestion
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1578440788) — @isuckatcs — simplified hasMultipleUnionsOrEnums

### Do not static_cast to derived decl; use dyn_cast

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685631461) — @5chmidti **[REGULAR]** — static_cast to derived class not good; use llvm::dyn_cast
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701838312) — @whisperity **[REGULAR]** — dyn_cast_or_null and return on null

### StringRef is cheap; pass by value

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701828610) — @whisperity **[REGULAR]** — StringRefs glorified pointers

### Use static constexpr llvm::StringLiteral for option and bind names

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701789003) — @whisperity **[REGULAR]** — static constexpr llvm::StringLiteral
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701814318) — @whisperity **[REGULAR]** — literals as constexpr StringLiteral
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1766933035) — @HerrCai0907 **[REGULAR]** — static const variable in registerMatchers not common

### Close anonymous namespaces with comment

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1731069333) — @whisperity **[REGULAR]** — } // namespace

### Sort includes/lists alphabetically

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701787743) — @whisperity **[REGULAR]** — usually sorted alphabetically

### Use assert for matcher bind results; also return early to avoid release-mode crash

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701814984) — @whisperity **[REGULAR]** — many dereferences; add asserts
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701837106) — @whisperity **[REGULAR]** — assert(Root && UnionField && TagField)
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1707023659) — @isuckatcs — return if missing so release mode doesn't crash; separate asserts
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1707023905) — @isuckatcs — same

### Don't use auto unless type explicit

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1766946864) — @HerrCai0907 **[REGULAR]** — don't use auto unless in init expr

### Avoid quasi-global state in check member (CountingEnumConstantDecl); return pair instead

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701835356) — @whisperity **[REGULAR]** — member never cleared; return pair or out param
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1706989224) — @isuckatcs — returns std::pair suggestion
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1731085339) — @whisperity **[REGULAR]** — simplified last-enum counting condition
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1731121401) — @tigbr — simplified to name+value check

### Move private helpers to cpp; lifetime of StringRef from options

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1685580953) — @5chmidti **[REGULAR]** — move to cpp file
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701791351) — @whisperity **[REGULAR]** — StringRef empty() can tell whether set
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701791551) — @whisperity **[REGULAR]** — these surely won't dangle?
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1738928790) — @tigbr — StringRefs valid while check alive
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701792534) — @whisperity **[REGULAR]** — noexcept size_t nit

### SmallVector size choice informed by real-world data

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701831135) — @whisperity **[REGULAR]** — 32 elements large?
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1738747986) — @tigbr — tested on OSS projects: enum sizes avg ~14 so 16

### Option has_value() redundant with operator bool

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1706896321) — @isuckatcs — has_value equals operator bool
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1706896484) — @isuckatcs — same
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1686623006) — @tigbr — author: separate default from user value via has_value

### storeOptions: re-serialize parsed options with utils function rather than extra members

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#discussion_r1701799422) — @whisperity **[REGULAR]** — storeOptions re-serialises parsed input

### Use const for locals (misc-const-correctness discussion)

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369450256) — @EugeneZelenko **[REGULAR]** — did you enable misc-const-correctness?
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369471308) — @jjmarr-amd — no; didn't notice rule
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369488028) — @EugeneZelenko **[REGULAR]** — internal conventions prevent enabling
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369576050) — @localspook **[REGULAR]** — enable in multiple PRs
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369629393) — @localspook **[REGULAR]** — const pointers question
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2371738588) — @vbvictor **[REGULAR]** — enable only when premerge CI stable; AllowedTypes

### Doc comments use ///; link style

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2376863731) — @vbvictor **[REGULAR]** — should be /// instead for comment
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369429238) — @EugeneZelenko **[REGULAR]** — doc link comment suggestion

### Avoid braces on single-statement if; omit clang:: when using namespace

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417655710) — @vbvictor **[REGULAR]** — no braces; link to coding standards; RemoveBracesLLVM
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417658617) — @vbvictor **[REGULAR]** — omit all clang::
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2415405342) — @HerrCai0907 **[REGULAR]** — using namespace clang::ast_matchers; avoid prefixes
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2415409047) — @HerrCai0907 **[REGULAR]** — namespace clang::tidy::readability

### Explicit types unless written

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417659963) — @vbvictor **[REGULAR]** — use explicit type unless written

### Avoid needless lambdas/IIFE for simple values

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417687051) — @vbvictor **[REGULAR]** — why need lambda? use llvm::join directly

### Check header comment same as docs first section

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2415410917) — @HerrCai0907 **[REGULAR]** — same as first section in doc

### Remove obvious comments

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#discussion_r3658524770) — @vbvictor **[REGULAR]** — remove obvious comments

## 13. PR hygiene (scope, title/description format, one check per PR, rebase, unrelated changes, responsiveness, AI-use disclosure, author understanding of own code)


### Link the issue the PR fixes and read prior attempts at the same check

- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#pullrequestreview-3827243287) — @localspook **[REGULAR]** — 'Fixes #156058?' and prior attempt #140001 worth reading

### Study previous attempts' limitations before resubmitting a check

- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#issuecomment-3930433067) — @vbvictor **[REGULAR]** — previous attempt should be studied for limitations; does the check handle them?
- [PR #182027 (open)](https://github.com/llvm/llvm-project/pull/182027#pullrequestreview-3827243287) — @localspook **[REGULAR]** — comments on first attempt #140001 worth reading

### Reviewers expect clean formatting before LGTM

- [PR #76365 (merged)](https://github.com/llvm/llvm-project/pull/76365#pullrequestreview-1835481996) — @5chmidti **[REGULAR]** — approval conditioned on formatting

### Approval criteria: overall quality satisfied after iteration

- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#pullrequestreview-2266138199) — @NagyDonat **[REGULAR]** — LGTM, satisfied with overall quality
- [PR #106061 (merged)](https://github.com/llvm/llvm-project/pull/106061#pullrequestreview-2270167662) — @nicovank **[REGULAR]** — looks good to me

### Reviewers are short on bandwidth: ping weekly if no activity

- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#issuecomment-4207872070) — @vbvictor **[REGULAR]** — review shortage; ping once a week
- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#issuecomment-4205075927) — @tharunvk — gentle reminder after few days (reviewer later says weekly)
- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#issuecomment-4190569895) — @tharunvk — author pings specific reviewer

### Search for existing PRs/issues for the same check before starting

- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#issuecomment-4238005077) — @localspook **[REGULAR]** — parallel PR #86448 existed, stale

### Link the issue being fixed

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#issuecomment-3539018237) — @denzor200 **[REGULAR]** — please attach issue #31860 to PR
- [PR #190580 (open)](https://github.com/llvm/llvm-project/pull/190580#issuecomment-4190569895) — @tharunvk — PR addresses issue #189672

### Remove unrelated changes and comments from code

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#issuecomment-3508834023) — @vbvictor **[REGULAR]** — remove unrelated changes/comments to proceed

### Remove rebase artifacts from list.rst

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#discussion_r2507020259) — @EugeneZelenko **[REGULAR]** — rebase artifact?

### Expect several review rounds; PR in rough shape needs polish

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#pullrequestreview-3440411665) — @localspook **[REGULAR]** — initial round; PR in rough shape, will need several more rounds

### Contributors thanking without addressing review (stalled)

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#issuecomment-3508525491) — @saideepaksana — 'give us some more time'

### Out-of-scope cleanups of existing code belong in separate PRs

- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2326005606) — @brenfwd — renaming/namespace out of scope for this PR
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2326706372) — @vbvictor **[REGULAR]** — reviewer accepts rename in another PR
- [PR #156763 (merged)](https://github.com/llvm/llvm-project/pull/156763#discussion_r2326023396) — @brenfwd — rename in another PR

### Don't submit AI-generated PR descriptions

- [PR #164566 (merged)](https://github.com/llvm/llvm-project/pull/164566#issuecomment-3430963393) — @vbvictor **[REGULAR]** — please don't place AI generated PR descriptions. It's just white noise

### When moving/renaming a check, move test files (git mv) rather than copying

- [PR #164566 (merged)](https://github.com/llvm/llvm-project/pull/164566#issuecomment-3431090794) — @vbvictor **[REGULAR]** — diff differs; test files copied not moved

### Resolve merge conflicts before approval

- [PR #164566 (merged)](https://github.com/llvm/llvm-project/pull/164566#pullrequestreview-3409065813) — @vbvictor **[REGULAR]** — approval conditional on resolving conflicts

### One check per PR: split distinct behaviours (shared_ptr vs unique_ptr) into separate checks/PRs

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#issuecomment-1736011152) — @pizzud — extracted shared_ptr part to #67467
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#issuecomment-1844764691) — @PiotrZSL **[REGULAR]** — consider extracting shared_ptr into separate check; maybe abandon
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#issuecomment-1717397387) — @PiotrZSL **[REGULAR]** — consider extracting shared_ptr part into separate check, finish that one

### Remove merge-conflict remnants

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1324309698) — @martinboehme — remnants of a merge conflict here?

### Respond to review and mark resolved

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#discussion_r1323746934) — @pizzud — author acknowledges, asks about additive C++ versions

### Consider related idioms (std::bind, Boost lambdas); file follow-up issues instead of scope creep

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#discussion_r1994371199) — @denzor200 **[REGULAR]** — follow-up issues filed rather than expanding PR

### Approval conditioned on waiting for other reviewers

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#pullrequestreview-2685643532) — @vbvictor **[REGULAR]** — LGTM, wait for others
- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#issuecomment-2727007438) — @denzor200 **[REGULAR]** — LGTM please address one comment

### First review round: idea nice but needs clarification

- [PR #130297 (merged)](https://github.com/llvm/llvm-project/pull/130297#pullrequestreview-2671925633) — @PiotrZSL **[REGULAR]** — idea nice; check needs work to clarify stuff

### Rebase vs merge during review: LLVM prefers merge commits during review, squash on landing

- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2240035384) — @EugeneZelenko **[REGULAR]** — merge complicates history and makes it non-linear
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2242312549) — @NagyDonat **[REGULAR]** — GitHub UI confused by rebase/amend; use merge commits during review; squashed on merge
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2243028108) — @NagyDonat **[REGULAR]** — Squash and merge is primary workflow; merge main if nontrivial, rebase trivially at end
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2239867894) — @balazske — author avoids rebase because it makes comparison difficult
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2242733088) — @balazske — LLVM GitHub docs say rebase after review; comparing is hard
- [PR #136823 (merged)](https://github.com/llvm/llvm-project/pull/136823#discussion_r2229804928) — @EugeneZelenko **[REGULAR]** — please rebase from main

### Link/mention origin of copied code (based on NoRecursionCheck)

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-3733196678) — @balazske — code partially based on NoRecursionCheck.cpp and CallGraph.cpp

### Approval from one reviewer may be informal; wait for other domain-expert reviewers

- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#pullrequestreview-3705831137) — @NagyDonat **[REGULAR]** — LGTM but didn't dig into details; no formal approval
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#pullrequestreview-3757963481) — @NagyDonat **[REGULAR]** — LGTM, merge if nobody objects quickly
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-3855169565) — @vbvictor **[REGULAR]** — asks to wait before merging, wants a look
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#issuecomment-3876496147) — @gamesh411 — LGTM, add += for completeness
- [PR #175342 (merged)](https://github.com/llvm/llvm-project/pull/175342#pullrequestreview-4254428361) — @vbvictor **[REGULAR]** — LGTM with couple nits

### Ping specific reviewers politely when review stalls

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2466039543) — @ccotter — asks PiotrZSL and 5chmidti to review

### Reviewers may duplicate effort; read all comments

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2466518743) — @nicovank **[REGULAR]** — crossed signals with another reviewer

### Ping reviewers when no activity; ask for help merging if you lack write access

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2624825645) — @vbvictor **[REGULAR]** — Ping
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2643203334) — @vbvictor **[REGULAR]** — Ping
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2660817655) — @vbvictor **[REGULAR]** — ping reviewers
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2702153354) — @vbvictor **[REGULAR]** — all approved; can we land
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2708858864) — @vbvictor **[REGULAR]** — asks maintainer to merge; write access
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2708887499) — @EugeneZelenko **[REGULAR]** — three merged PRs needed to request commit access

### Use a public/noreply commit email consciously (merge uses author email)

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2711456635) — @PiotrZSL **[REGULAR]** — change email privacy settings or merged with noreply email

### Rebase onto main after branch cut; release notes were cleared

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#issuecomment-2624833501) — @EugeneZelenko **[REGULAR]** — rebase; Release Notes cleared after 20 branch creation

### Approvals with nits

- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#pullrequestreview-2574008431) — @HerrCai0907 **[REGULAR]** — LGTM
- [PR #121291 (merged)](https://github.com/llvm/llvm-project/pull/121291#pullrequestreview-2635681315) — @PiotrZSL **[REGULAR]** — looks fine, few nits

### Approval conditional: wait for other reviewers; changes requested for nits

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2052653134) — @5chmidti **[REGULAR]** — needs small changes before landing; good check
- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2157232250) — @PiotrZSL **[REGULAR]** — small issues with diagnostic left; otherwise good enough

### Release branch timing hint: land before branch-off

- [PR #91951 (merged)](https://github.com/llvm/llvm-project/pull/91951#pullrequestreview-2108579033) — @PiotrZSL **[REGULAR]** — next release branch ~ month; would be nice to fit

### Approval

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#pullrequestreview-3703844739) — @zeyi2 **[REGULAR]** — LGTM thank you
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#pullrequestreview-3828889325) — @vbvictor **[REGULAR]** — LGTM minus open comments

### CI must be green: list.rst/doc linters fail

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3668383511) — @thorsten-klein — author reports CI failure after change

### Larger features can be deferred to follow-up PRs

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3800449984) — @thorsten-klein — asks to handle replace pragma once in follow-up
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3800474471) — @EugeneZelenko **[REGULAR]** — sure, may be implemented separately
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3858844385) — @zeyi2 **[REGULAR]** — fix LLVM findings in a separate PR
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#issuecomment-3858844746) — @vbvictor **[REGULAR]** — fix per project

### First pass review limited to docs/tests; code review later

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#pullrequestreview-3691054333) — @zeyi2 **[REGULAR]** — quick review on docs style and tests; code later
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#pullrequestreview-3691294885) — @zwuis **[REGULAR]** — Thanks
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#pullrequestreview-3693263929) — @EugeneZelenko **[REGULAR]** — suggests also pragma once

### Start minimal; generalization later

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3842069120) — @serge-sans-paille — minimal version first; generalization later
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774952174) — @serge-sans-paille — do followup for fixes
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#discussion_r2774947254) — @serge-sans-paille — done some; finish later

### Update PR title to match final check name

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3862911796) — @EugeneZelenko **[REGULAR]** — please update pull request title
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3862909671) — @serge-sans-paille — all comments addressed

### Fix known false positives from earlier merged changes

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3847138163) — @firewave **[REGULAR]** — unaddressed false positive in merged changes #178167
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3847411758) — @serge-sans-paille — fixed in this PR

### Reviewers are volunteers with limited time; ping politely

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3885227681) — @vbvictor **[REGULAR]** — reviewer rough week; reviews in free time; backlog
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3957892557) — @serge-sans-paille — gentle ping
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3938754442) — @serge-sans-paille — should be all good now
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3861326210) — @serge-sans-paille — applied most fixes; few remain

### CI all green before asking for re-review

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3845652560) — @serge-sans-paille — all green
- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3842501244) — @serge-sans-paille — update done

### Shared code between clangd and clang-tidy: put in proper library with unit tests; involve clangd reviewers

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1485599174) — @SimplyDanny **[REGULAR]** — author moves clangd code to tidy utils; asks where it fits
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1486801319) — @SimplyDanny **[REGULAR]** — ask whether clang/Tooling is ok
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1486861809) — @5chmidti **[REGULAR]** — not good location; maybe clang-tidy/utils since clangd links clangTidy
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1493261439) — @PiotrZSL **[REGULAR]** — clangd link to clang-tidy configurable
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1493391790) — @SimplyDanny **[REGULAR]** — moved into utils and linked in clangd
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1494222718) — @SimplyDanny **[REGULAR]** — asks last confirmation
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#discussion_r1488576250) — @PiotrZSL **[REGULAR]** — should be unit tests in lib/Tooling
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-2059308589) — @sam-mccall — post-merge: clangd dep on tidy::utils not OK; need clangd reviewer; revert threat
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-2059692781) — @SimplyDanny **[REGULAR]** — author asks why tidy::utils not okay
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-2059858075) — @PiotrZSL **[REGULAR]** — no reverts on old code; library extraction separate PR
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#issuecomment-2060036931) — @sam-mccall — layering, build time, perf expectations; revert clangd changes

### Approvals: nits only

- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#pullrequestreview-1861041609) — @PiotrZSL **[REGULAR]** — changes requested: auto-fixes, corner cases
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#pullrequestreview-1874409477) — @5chmidti **[REGULAR]** — general comments and a bug
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#pullrequestreview-1878880459) — @PiotrZSL **[REGULAR]** — no critical issues, nits
- [PR #80541 (merged)](https://github.com/llvm/llvm-project/pull/80541#pullrequestreview-1890873367) — @PiotrZSL **[REGULAR]** — few style/performance issues; fix and it can land

### Use fixup commits instead of force-pushing; trim reviewers list; signal readiness for re-review

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-2006510080) — @martinboehme — ready for review? use fixups not force-push; too many reviewers
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-2006513135) — @martinboehme — tests failing
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-2107383994) — @Discookie — ready for another round

### Address all old comments and finish refactors before asking for another round

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-2133262041) — @martinboehme — many old comments unaddressed; hard to review PR author says isn't final
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-2126966525) — @Discookie — gentle ping
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#pullrequestreview-1930583266) — @Discookie — fixed a lot; a few things to test
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#pullrequestreview-2749073604) — @Discookie — on and off; fixed all except one
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#pullrequestreview-3097083790) — @Discookie — needs another review after significant refactors

### Approvals after many rounds; merge when two established contributors approve

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#issuecomment-2355445149) — @Szelethus — no problems after many rounds; ok to merge?
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#pullrequestreview-2339916987) — @Szelethus — two accepts; close this out
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#pullrequestreview-2315712325) — @HerrCai0907 **[REGULAR]** — LGTM fix nits
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#pullrequestreview-2020208790) — @PiotrZSL **[REGULAR]** — may not have many users but fine; fix nits
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#pullrequestreview-2020748061) — @isuckatcs — like motivation; more testing and formatting

### Resolve addressed comments; list changes in commit message

- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#issuecomment-2239551183) — @tigbr — listed important changes topically in commit message
- [PR #89925 (merged)](https://github.com/llvm/llvm-project/pull/89925#issuecomment-2239708851) — @EugeneZelenko **[REGULAR]** — please resolve comments already fixed

### Author must understand all code in the PR; don't include code you can't explain

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3608829854) — @jjmarr-amd — won't include AI-generated option because author doesn't understand it
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2433432615) — @jjmarr-amd — author asks reviewer to elaborate comment they don't understand
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2542461746) — @jjmarr-amd — author doesn't understand dependent-type lambda comment
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417719994) — @jjmarr-amd — IIFE was development detritus

### Leave development detritus/leftover logic out

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2391605572) — @jjmarr-amd — remnants of split logic left over
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2417719994) — @jjmarr-amd — development detritus
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379552156) — @jjmarr-amd — self-review comments left in PR

### Self-review before requesting review (comments to self visible)

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#pullrequestreview-3268332783) — @jjmarr-amd — leave comments for myself
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379543643) — @jjmarr-amd — still need fix-it
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379545230) — @jjmarr-amd — self note
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379546183) — @jjmarr-amd — self note: ASTMatchers.h
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379547992) — @jjmarr-amd — what happens if value comes before &
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379548828) — @jjmarr-amd — period at end
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379549949) — @jjmarr-amd — todo verify HTML link
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379551312) — @jjmarr-amd — redundant phrasing
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2388702423) — @jjmarr-amd — do not re-open namespace
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2388704987) — @jjmarr-amd — add test for init-capture
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2388707817) — @jjmarr-amd — ranges::generate

### Reviewer burden: author deliberately omitted fixits to reduce review burden

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3330558630) — @jjmarr-amd — left out fixits to reduce review burden; too many comments last PR

### Request re-review manually when ready

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#pullrequestreview-3491571320) — @vbvictor **[REGULAR]** — please request re-review manually when ready
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3324207610) — @EugeneZelenko **[REGULAR]** — address Clang-Tidy complaints

### Address clang-tidy self-lint complaints; configure clangd locally

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369443374) — @jjmarr-amd — debugging why clangd didn't warn
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3324897316) — @jjmarr-amd — trying to figure out why not flagged by clangd
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369848700) — @jjmarr-amd — created user-specific clangd config enabling more linters
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2369427993) — @EugeneZelenko **[REGULAR]** — const SourceLocation suggestion

### Check ordering rationale: LGTM scope

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#pullrequestreview-3317014713) — @HerrCai0907 **[REGULAR]** — LGTM with nits
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#pullrequestreview-3479629328) — @localspook **[REGULAR]** — LGTM even without STL option
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#pullrequestreview-3571381091) — @vbvictor **[REGULAR]** — mostly looks good

### Read "Making your check robust" in Contributing.html before requesting review

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#issuecomment-5014994331) — @vbvictor **[REGULAR]** — please see Contributing#making-your-check-robust
- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#issuecomment-5015543073) — @lucasly-ba — author 'made some change'
- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#issuecomment-5017228259) — @lucasly-ba — should be good
- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#issuecomment-5111886828) — @lucasly-ba — need another review

### Bot-generated PR summary comments are noise (ignore)

- [PR #210554 (open)](https://github.com/llvm/llvm-project/pull/210554#issuecomment-5013141877) — @llvmorg-github-actions[bot] — LLVM PR summary bot comment (skipped)

### Check PR is not trivially duplicate or accidental; verify target before opening

- [PR #229998 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/229998#issuecomment-6053644629) — @llvmorg-github-actions[bot] — PR opened by mistake touching many files; closed without review

## 14. AI-assisted / LLM-generated patch remarks (any reviewer remark about AI/LLM/Copilot/ChatGPT/generated code, low-effort PRs, reviewer burden)


### If AI was used, disclose it and to what extent

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#issuecomment-3508834023) — @vbvictor **[REGULAR]** — asks AI disclosure; numerous strange comments suggest AI use

### Don't submit AI-generated PR descriptions

- [PR #164566 (merged)](https://github.com/llvm/llvm-project/pull/164566#issuecomment-3430963393) — @vbvictor **[REGULAR]** — AI generated PR descriptions are white noise

### Reviewer/contributor cites LLM answer to stop digging; blocker analysis pasted from Claude

- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r3668476372) — @thorsten-klein — 'some answer from Claude, which stopped me from digging deeper' with pasted analysis
- [PR #177315 (open)](https://github.com/llvm/llvm-project/pull/177315#discussion_r2773114603) — @thorsten-klein — author asks reviewer to explain unfamiliar logic in utils/HeaderGuard.cpp

### Contributor admits AI-generated refactor was wrong; re-review AI output yourself

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379516628) — @jjmarr-amd — 'serves me right for trusting the AI to do the refactor correctly'
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2379525699) — @jjmarr-amd — wrong first time as well; have to re-review that commit

### Contributor used AI for fix-it code but could not make it work or understand it

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3348157962) — @jjmarr-amd — attempted AI for auto fix-it; LLM kept flagging VLA capture
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2388699505) — @jjmarr-amd — no idea how to handle this
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2391605572) — @jjmarr-amd — spent time arguing with the AI which said it was impossible; leftover split logic
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#discussion_r2414206843) — @jjmarr-amd — surprised LLM flagged VLA issue but not that it is unfixable
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#pullrequestreview-3280926757) — @jjmarr-amd — 'I like reviewing AI-generated code in the web interface'
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3608829854) — @jjmarr-amd — used AI to generate option; 'don't really understand the code so I won't include it'

## 15. Closed-unmerged PRs: why rejected or abandoned (per PR: number, title, reason, evidence links)


### PR #78028 bugprone-eval-order — author closed: unusable without user-provided class list

- [PR #78028 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/78028#issuecomment-1893519491) — @maflcko — author closes: cannot implement without user-provided class names so check would not be used/discovered

### PR #186597 "closed" — libc atanpif16 patch, not a clang-tidy check (mis-targeted/abandoned)

- [PR #186597 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/186597#discussion_r2935832448) — @lntue — reviewer lntue gives libc math implementation feedback; unrelated to clang-tidy

### PR #109403 matcher doc fix — closed because superseded by #94248

- [PR #109403 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/109403#issuecomment-2363524144) — @5chmidti **[REGULAR]** — FYI should be fixed by #94248

### PR #99713 still open: modernize-use-cpp-style-comments (stalled)

- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#pullrequestreview-2189913507) — @carlosgalvezp **[REGULAR]** — requested move to readability and generalized scope; deleting comments broken
- [PR #99713 (open)](https://github.com/llvm/llvm-project/pull/99713#pullrequestreview-2189755642) — @PiotrZSL **[REGULAR]** — changes requested: fix not delete; tests missing

### PR #167158 still open: rough shape, AI suspected, several review rounds

- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#issuecomment-3508834023) — @vbvictor **[REGULAR]** — AI disclosure demanded
- [PR #167158 (open)](https://github.com/llvm/llvm-project/pull/167158#pullrequestreview-3440411665) — @localspook **[REGULAR]** — rough shape

### PR #66139 performance-move-smart-pointer-contents — author dropped: unique_ptr part not clearly a performance problem; split into separate checks

- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#issuecomment-1845941894) — @pizzud — author drops; will open new PRs for each check
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#issuecomment-1844764691) — @PiotrZSL **[REGULAR]** — reviewer suggests abandon, heavy-move separate
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#pullrequestreview-1623124943) — @PiotrZSL **[REGULAR]** — changes requested, not performance
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#pullrequestreview-1623500517) — @HerrCai0907 **[REGULAR]** — semantics of fix differ
- [PR #66139 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/66139#issuecomment-1736061133) — @pizzud — consensus: no fixes, split shared_ptr, be more precise

### PR #114244 bugprone-sprintf-argument-overlap — approved but open; redundancy with GCC -Wrestrict and request to move to clang warning/CSA

- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2574054244) — @carlosgalvezp **[REGULAR]** — already covered by GCC -Wall
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#issuecomment-2575245287) — @AaronBallman **[REGULAR]** — Aaron: belongs in Clang opt-in or CSA
- [PR #114244 (open)](https://github.com/llvm/llvm-project/pull/114244#pullrequestreview-2547745541) — @PiotrZSL **[REGULAR]** — PiotrZSL LGTM

### PR #84166 bugprone-null-check-after-dereference — still open since 2024, dataflow complexity, long review latency

- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#pullrequestreview-1923203842) — @PiotrZSL **[REGULAR]** — dataflow stability concern
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#issuecomment-2133262041) — @martinboehme — reviews stalled on unaddressed comments
- [PR #84166 (open)](https://github.com/llvm/llvm-project/pull/84166#pullrequestreview-3097083790) — @Discookie — author asks for another review after refactor

### PR #160150 readability-avoid-default-lambda-capture — open, stalled on STL-algorithm false-positive option; AI-assisted code

- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3608829854) — @jjmarr-amd — author could not complete AI-generated option
- [PR #160150 (open)](https://github.com/llvm/llvm-project/pull/160150#issuecomment-3538935410) — @denzor200 **[REGULAR]** — STL false-positive concern

### PR #229998 "Opened by mistake" — author opened PR accidentally (bugprone-dataflow-dead-code draft touching clang dataflow + clangd); closed with no human review

- [PR #229998 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/229998#issuecomment-6053644629) — @llvmorg-github-actions[bot] — only bot summary comment; no human reviewer comments; closed as opened by mistake

### PR #78028 bugprone-eval-order — author closed: too many false positives without user-provided class list

- [PR #78028 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/78028#issuecomment-1893519491) — @maflcko — author closes: cannot implement without user-provided class names
- [PR #78028 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/78028#issuecomment-1890431751) — @maflcko — check has too many false positives

### PR #186597 "closed" — not a clang-tidy check (libc atanpif16 math patch), mis-targeted/abandoned

- [PR #186597 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/186597#discussion_r2936616209) — @lntue — libc review by lntue; no clang-tidy content

### PR #109403 matcher doc example fix — closed, superseded by #94248

- [PR #109403 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/109403#issuecomment-2363524144) — @5chmidti **[REGULAR]** — should be fixed by #94248

## 16. Other


### Sanity check the PR targets the right subsystem; some PRs in the clang-tidy label are libc

- [PR #186597 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/186597#discussion_r2935833516) — @lntue — libc math review (early return, exceptions)
- [PR #186597 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/186597#discussion_r2936616209) — @lntue — libc: fputil::cast and underflow exceptions

### Closed PRs may be superseded by fixes elsewhere

- [PR #109403 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/109403#issuecomment-2363524144) — @5chmidti **[REGULAR]** — example fix superseded by #94248

### Post-merge buildbot failure notifications on merged PRs (watch bots after landing)

- [PR #173669 (merged)](https://github.com/llvm/llvm-project/pull/173669#issuecomment-3829304100) — @llvm-ci — buildbot reported failure after merge
- [PR #162012 (merged)](https://github.com/llvm/llvm-project/pull/162012#issuecomment-3383556296) — @llvm-ci — buildbot failure after merge (clang-m68k cross, OOM kill unrelated)
- [PR #164566 (merged)](https://github.com/llvm/llvm-project/pull/164566#issuecomment-3505528415) — @llvm-ci — buildbot failure after merge (unrelated codegen test)

### Post-merge buildbot failure on sanitizer bot

- [PR #179467 (merged)](https://github.com/llvm/llvm-project/pull/179467#issuecomment-3982594202) — @llvm-ci — buildbot failure after merge
