# Analysis batch 6 (shard-6): clang-tidy review feedback catalog


## 1. Check naming, module placement, aliases


### Choose a descriptive check name that says what is detected; prefer correct module (bugprone vs misc)

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434335898) — @PiotrZSL **[REGULAR]** — Name too short, does not say what is unused; should be a bugprone check with preconfigured types
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#pullrequestreview-1793402670) — @PiotrZSL **[REGULAR]** — Main blocker for this check is its name
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434556563) — @PiotrZSL **[REGULAR]** — Rename check and we go from this
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1313638408) — @Xazax-hun — Suggests clearer helper naming like isDefaultValueUninitialized

### Refer to checks by user-facing name with link, not implementation class name

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1320276983) — @carlosgalvezp **[REGULAR]** — ProTypeMemberInitCheck is implementation detail; use cppcoreguidelines-pro-type-member-init with link

### Use "check" terminology, not "checker"

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1317876029) — @EugeneZelenko **[REGULAR]** — Clang-tidy uses `check` terminology; same in other places
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1313654967) — @EugeneZelenko **[REGULAR]** — (same review) LangOpts.CPlusPlus should be enough for language guard

### If implementing a CERT rule, add the corresponding aliases in cert module

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2767171484) — @carlosgalvezp **[REGULAR]** — If this is a CERT check, add aliases towards the CERT module
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119137007) — @vbvictor **[REGULAR]** — Create alias entries in docs/ like cert/con54-cpp.rst

### Filenames end with Check; use add_new_check.py

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2025551521) — @vbvictor **[REGULAR]** — Filename should end with "Check"; use add_new_check.py to create all files
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2062491733) — @ConcreteCactus — Author renamed files and added script-created changes
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2062400939) — @ConcreteCactus — Header guard back to original name

### Choose a simple check name

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#pullrequestreview-2730014418) — @PiotrZSL **[REGULAR]** — Not sure about name; some simpler name better

### Choose simple check name

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3024639262) — @carlosgalvezp **[REGULAR]** — Asked about misc-use-constexpr
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3024669404) — @denzor200 **[REGULAR]** — Suggests modernize-use-constexpr
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3024728349) — @5chmidti **[REGULAR]** — Weighs modernize vs misc; lists modernize-use-* checks for precedent
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3024750081) — @denzor200 **[REGULAR]** — constexpr is C++11 feature; users will look in modernize; misc-const-correctness exists as misc because C++98 relevant
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3024770839) — @vbvictor **[REGULAR]** — +1 on modernize-use-constexpr
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3025015469) — @carlosgalvezp **[REGULAR]** — OK with modernize-use-constexpr

### Rename cert-* checks into proper module with CERT alias kept

- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#pullrequestreview-3250173643) — @vbvictor **[REGULAR]** — Place in modernize-avoid-setjmp-longjmp
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2367251104) — @vbvictor **[REGULAR]** — The `cert-err52-cpp` check is an alias, please see
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#issuecomment-3312988620) — @llvmbot — PR moves cert-err52-cpp into new module with clearer name
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2366407513) — @vbvictor **[REGULAR]** — Keep link to CERT rule in both places
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2365269766) — @zeyi2 **[REGULAR]** — Fixed broken external CERT link

### Typo/typo in check names in PR titles

- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#pullrequestreview-3250173643) — @vbvictor **[REGULAR]** — Reviewer notes proposed name modernize-avoud-setjmp-longjmp typo in his own suggestion

### Check names should not start with "dont-" or similar; use verbs like "avoid"

- [PR #165659 (merged)](https://github.com/llvm/llvm-project/pull/165659#pullrequestreview-3409035055) — @vbvictor **[REGULAR]** — Name `bugprone-dont-xxx` doesn't sound right; never used "dont"; verbs like avoid are fine
- [PR #165659 (merged)](https://github.com/llvm/llvm-project/pull/165659#discussion_r2485026700) — @vbvictor **[REGULAR]** — Doc wording for std namespace modification

### Renames: header guard, file name, namespace and CMake must follow new name

- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506952483) — @zeyi2 **[REGULAR]** — Rename header guard and file to RandomGeneratorSeedCheck.h
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506953268) — @zeyi2 **[REGULAR]** — Move namespace from cert to bugprone; rename .cpp
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506953767) — @zeyi2 **[REGULAR]** — Redundant include; keep CMakeLists.txt alphabetical
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506957175) — @zeyi2 **[REGULAR]** — File no longer in cert; remove from CMakeLists.txt
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2646640929) — @zeyi2 **[REGULAR]** — Fix compile issue with include path

### When moving a check out of cert, keep aliases for old names so existing configs don't break

- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506958535) — @zeyi2 **[REGULAR]** — Add alias for cert/msc51-cpp too; don't break existing checks; document in release notes
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2645617014) — @zeyi2 **[REGULAR]** — Document alias changes in "New check aliases" section
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2645633677) — @zeyi2 **[REGULAR]** — Only change google-build-namespace, cert-dcl59-cpp, fuchsia-header-anon-namespaces entries
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2645635239) — @zeyi2 **[REGULAR]** — Also update docs of cert-dcl59-cpp and fuchsia alias
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2646816731) — @vbvictor **[REGULAR]** — Should be preserved here (alias)
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#issuecomment-3507517199) — @zeyi2 **[REGULAR]** — Update PR title; don't split into separate lines

### Do not keep stale modifications or unrelated edits from conflict resolution

- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2510276197) — @vbvictor **[REGULAR]** — Looks like merge artifact
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2645613596) — @zeyi2 **[REGULAR]** — Seems unrelated change; clang-format will lint it
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2645750718) — @ThanSin02426 — Happened during conflict resolving

### Naming when a check is about a specific type (std-exception-baseclass vs exception-baseclass)

- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#pullrequestreview-3862981522) — @vbvictor **[REGULAR]** — Prefer bugprone-std-exception-baseclass since only std::exception allowed; but projects may have own hierarchies
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#issuecomment-3970442861) — @IamYJLee — Author discussion of rename
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#pullrequestreview-3868137518) — @zeyi2 **[REGULAR]** — Finish renaming: .cpp/.h/tests/docs

### Renaming a check in a legacy module: keep old registered as alias (hicpp)

- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2858900594) — @zeyi2 **[REGULAR]** — Don't remove check from hicpp module; register alias
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2858965837) — @zeyi2 **[REGULAR]** — Make it an alias; see PRs in issue #157287
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2858978030) — @zeyi2 **[REGULAR]** — Not necessary since hicpp not removed
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2858982251) — @zeyi2 **[REGULAR]** — Shouldn't mention HICPP now
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2858884556) — @zeyi2 **[REGULAR]** — Change link in header comment
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2858992004) — @zeyi2 **[REGULAR]** — Title underline length
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#pullrequestreview-3860755789) — @zeyi2 **[REGULAR]** — Yes right approach; few issues; ask to be assigned related issues
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2860779055) — @vbvictor **[REGULAR]** — Don't touch clangd; not updated in a while

### Moving a check: move files (git mv), do not copy; update header link

- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#pullrequestreview-3873270400) — @localspook **[REGULAR]** — Existing files should be moved, not copied, from hicpp/ to portability/
- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#discussion_r2870558036) — @zeyi2 **[REGULAR]** — Move original file to portability incl. .h and testcases
- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#discussion_r2870559587) — @zeyi2 **[REGULAR]** — Header doc URL portability/no-assembler.html
- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#discussion_r2874540196) — @localspook **[REGULAR]** — File still seems copied instead of moved
- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#issuecomment-3981081743) — @zwuis **[REGULAR]** — See sub-issues in #157287 on how to do the refactor
- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#issuecomment-3982275543) — @akparmar004 — Author will move files and add release note
- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#discussion_r2891126350) — @vbvictor **[REGULAR]** — Need to add Portability module as deps in CMake

### Do not mention legacy standard (HICPP) in new docs

- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#discussion_r2875456245) — @zeyi2 **[REGULAR]** — Should not mention HICPP standard anymore
- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#discussion_r2875993858) — @akparmar004 — Author will update
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2858982251) — @zeyi2 **[REGULAR]** — Better not mention HICPP now

### Deprecation of old check names: consider emitting message; avoid noise for wildcard users

- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#discussion_r2983649044) — @localspook **[REGULAR]** — Nice to emit deprecation message; few read release notes; silent change otherwise
- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#discussion_r3004950010) — @zeyi2 **[REGULAR]** — Author added note in warning
- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#discussion_r3007502722) — @localspook **[REGULAR]** — performance-* users would see the message without mentioning deprecated alias
- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#discussion_r3007569903) — @zeyi2 **[REGULAR]** — Propose universal helper; remove notes for now and add as follow-up
- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#discussion_r3007636599) — @localspook **[REGULAR]** — Reusable deprecation mechanism sounds great; merge without note
- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#discussion_r3007649377) — @zeyi2 **[REGULAR]** — Follow-up PR planned
- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#discussion_r3007660814) — @localspook **[REGULAR]** — Agreed

### Names should not bake in a type (string) if the check may be extended

- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#pullrequestreview-4001567951) — @localspook **[REGULAR]** — Pick name without `string` e.g. performance-prefer-single-char-overloads to allow std::cout << "\n" later

## 2. Belongs in clang-tidy vs static analyzer vs compiler warning (scope/need/duplication of existing checks)


### Do not re-implement behavior already covered by an existing check; extend it or justify the delta

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#issuecomment-1703683392) — @PiotrZSL **[REGULAR]** — Proposed check is exactly what cppcoreguidelines-pro-type-member-init already does, same warnings
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#pullrequestreview-1607880468) — @PiotrZSL **[REGULAR]** — Do not re-implement things covered by other check; add as option or separate check for the uncovered part
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1316248993) — @carlosgalvezp **[REGULAR]** — Give an example where existing check doesn't detect the problem; why not fix it there instead?
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#pullrequestreview-1618165955) — @PiotrZSL **[REGULAR]** — Still not clarified how this differs from existing ones; only examples show the delta
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#issuecomment-1712155320) — @carlosgalvezp **[REGULAR]** — Check set should follow coding guidelines and user experience, not implementation complexity; two near-identical checks confuse users
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1320254959) — @PiotrZSL **[REGULAR]** — First example just extend existing check; second changes POD semantics, needs separate check or option
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#issuecomment-1712097074) — @Xazax-hun — Core Guidelines do not say whether member initializers are required; policy question, check needs a clear basis
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1320236327) — @Xazax-hun — Think about 3rd-party types without ctors; need more than checking a couple of types

### Check for overlap with compiler warnings (-Wunused-variable) and design to complement

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434344605) — @PiotrZSL **[REGULAR]** — Consider changing check so it does not overlap with -Wunused-variable
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#pullrequestreview-1793402670) — @PiotrZSL **[REGULAR]** — Simple check, not bad; main blocker is the name

### Reuse/merge with other existing checks or downstream implementations rather than duplicating

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434335898) — @PiotrZSL **[REGULAR]** — Reviewer has own bugprone-unused-local-non-trivial-variable with configurable types; merge efforts
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434440369) — @rockwotj — Author agrees to merge his check with reviewer's implementation

### Check whether a planned/related check already covers the case

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#pullrequestreview-1689393854) — @PiotrZSL **[REGULAR]** — Redundant double cast handled by upcoming redundant-casting check, no need here
- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#issuecomment-1784120351) — @PiotrZSL **[REGULAR]** — Author ran readability-redundant-casting on LLVM: 431 findings, shows value

### Consider whether a check needing path-sensitive/dataflow analysis belongs in the Clang Static Analyzer instead

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2966275387) — @vbvictor **[REGULAR]** — Lots of manual node traversing/ExecutionVisitor; should this be a CSA check instead?
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2967130286) — @haoNoQ — CSA expert: path sensitivity trivializes traversal and handles heap/ref-passed variables
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2967834256) — @haoNoQ — Path-sensitivity handles more variable kinds than globals
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2967842578) — @haoNoQ — Field/union complexity trivialized by comparing memory addresses
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2970131995) — @vbvictor **[REGULAR]** — Check would benefit from path-sensitive analysis: less boilerplate, fewer FPs
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2978743206) — @HerrCai0907 **[REGULAR]** — Does not look like traditional clang-tidy check; prefer CSA
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2980910592) — @ConcreteCactus — Author agrees CSA is better due to fewer false positives
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2981467209) — @vbvictor **[REGULAR]** — Suggests new branch for CSA checker and close PR; points to checker dev manual
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2981579715) — @ConcreteCactus — Author continues planning CSA version
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2966440767) — @steakhal — Static analyzer maintainer cc's colleague

### Consider existing frameworks (dataflow, ExceptionAnalyzer) instead of hand-rolled traversal

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2021506728) — @PiotrZSL **[REGULAR]** — Look at unchecked-optional or unhandled-exception frameworks; extract reusable utility
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2062494743) — @vbvictor **[REGULAR]** — Points to bugprone-exception-escape and ExceptionAnalyzer.cpp
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2062490010) — @ConcreteCactus — Author weighs dataflow framework pros and cons
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2062645580) — @ConcreteCactus — ExceptionAnalyzer does own recursion; author prefers RecursiveASTVisitor

### Overlap with compiler warnings is acceptable; do not code exclusions for -Wunsequenced

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119176598) — @vbvictor **[REGULAR]** — Okay to duplicate compiler flag functionality; gcc has -Wsequence-point; just mention overlap in docs
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138640484) — @ConcreteCactus — Author removed code excluding -Wunsequenced cases
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119237928) — @EugeneZelenko **[REGULAR]** — Doc wording: similar to -Wunsequenced Clang warning
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1540000444) — @PiotrZSL **[REGULAR]** — (PR84481) Shouldn't check Or/And because compiler warns

### Perf-category checks must actually improve performance; justify with evidence

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#pullrequestreview-3003996273) — @PiotrZSL **[REGULAR]** — Not sure this changes performance; compilers optimize constexpr locals; types that could harm can't be constexpr
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#issuecomment-3057498704) — @carlosgalvezp **[REGULAR]** — Links talk about performance implications
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195895449) — @vbvictor **[REGULAR]** — Message should be about performance

### Check scope: consider whether it is a typedef-silenceable style rule

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#pullrequestreview-3249356153) — @jj-marr — Typedef'd type is a good way of silencing warning; won't warn on typedefs

### Check whether clang-format already offers the transformation (RemoveParentheses)

- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#issuecomment-3315098427) — @localspook **[REGULAR]** — Clang-format has option RemoveParentheses; concern about duplicated functionality; check has semantic info
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#issuecomment-3315110070) — @vbvictor **[REGULAR]** — Maintainer response on clang-format overlap
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#issuecomment-3316635254) — @localspook **[REGULAR]** — Follow-up on overlap discussion

### Check whether a compiler warning already offers it (-Wstrict-prototypes)

- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3342061871) — @vbvictor **[REGULAR]** — Earlier issue suggested -Wstrict-prototypes; would it work for your case?
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3342070529) — @isuckatcs — Author: Clang-only warning; not emitted in C23; tidy should be standalone for portability
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3342083688) — @vbvictor **[REGULAR]** — clang-diagnostic-strict-prototypes can show clang warning in clang-tidy
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3342087669) — @isuckatcs — Flag to force all clang diagnostics; cannot suggest fix-its in type specifier
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3342737576) — @carlosgalvezp **[REGULAR]** — Add -Wstrict-prototypes to ExtraArgs in .clang-tidy with clang-diagnostic-*
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3342838748) — @vbvictor **[REGULAR]** — Good workaround: Checks clang-diagnostic-strict-prototypes plus ExtraArgs
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3342862326) — @localspook **[REGULAR]** — Convenient solution; should be documented
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3342924412) — @isuckatcs — -Wstrict-prototypes silent in C23, but portability wants a warning
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3342977781) — @localspook **[REGULAR]** — -Wpre-c23-compat exists but doesn't cover this
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3343289234) — @isuckatcs — Author prototypes clang-additional-diagnostic-* mechanism
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3343842483) — @carlosgalvezp **[REGULAR]** — Discuss in RFC; not a fan of one more way to do same thing; improve docs; extend warning
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3343845498) — @carlosgalvezp **[REGULAR]** — Extending the compiler warning sounds reasonable
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3344085689) — @isuckatcs — Ask Clang maintainer whether -Wstrict-prototypes can be kept for C23
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3344451523) — @isuckatcs — Author created Discourse RFC
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3344663367) — @localspook **[REGULAR]** — binary literals example discussion

### Bugprone category is for real problems; stylistic/legacy-API checks belong in modernize

- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#pullrequestreview-3250173643) — @vbvictor **[REGULAR]** — Bugprone expected to warn only for real problems; setjmp can be fine; place in modernize
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#issuecomment-3316635996) — @zeyi2 **[REGULAR]** — Author accepts moving to modernize

### Check whether the transformation is covered by another readability check

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#issuecomment-3648779647) — @firewave **[REGULAR]** — Simplifying `if (const int i = func(); i)` could be covered by readability-simplify-boolean-expr
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#issuecomment-3648602651) — @denzor200 **[REGULAR]** — Author: rule duplication concern; options
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#issuecomment-3649839721) — @denzor200 **[REGULAR]** — For-loop localisation is a job for another check (issue #22366)
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#issuecomment-3649862518) — @denzor200 **[REGULAR]** — Author filed issue about simplify-boolean-expr
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#issuecomment-3648594280) — @denzor200 **[REGULAR]** — Simpler C++11 case is a job for another check

### Consider simpler/related transformations or tuning options

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#issuecomment-3627185502) — @firewave **[REGULAR]** — Could this also handle simpler C++11 cases `if (const int i = func())`; tuning options

### A check enforcing a proxy heuristic (class shape) for a real bug (polymorphic delete) will be noisy; map checks to widely accepted guidelines or a well-scoped bug pattern

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3980644993) — @unterumarmung **[REGULAR]** — Declaration-level heuristic, very noisy, warns on valid hierarchies; XY problem; successful checks map to major style guides
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985149790) — @vbvictor **[REGULAR]** — Points to C++ Core Guidelines C.35 as the accepted basis; would be a cppcoreguidelines check
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985160894) — @vbvictor **[REGULAR]** — Also related C.127 guideline
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985509166) — @unterumarmung **[REGULAR]** — C.35 rule 1 already implemented by cppcoreguidelines-virtual-class-destructor; rule 2 opinionated; make it an option or separate check, no autofix
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985648134) — @unterumarmung **[REGULAR]** — CRTP, mixins, `overloaded` helper show noisy; must be opt-in
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985783701) — @LegalizeAdulthood — Inheritance used for polymorphism vs implementation reuse; code smell debate
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3973294279) — @zwuis **[REGULAR]** — Undefined behaviour should be documented
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-4313501052) — @AssortedBits — Work could be repurposed for #184184

### Check for existing guideline-based checks first (cppcoreguidelines-virtual-class-destructor)

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985509166) — @unterumarmung **[REGULAR]** — Existing check implements first rule
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985149790) — @vbvictor **[REGULAR]** — Guideline C.35 enforcement

### If the pattern is a compiler extension, a Clang warning (with fix-it) may be the right home

- [PR #188474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/188474#issuecomment-4126954275) — @zwuis **[REGULAR]** — Better as compiler warning; Clang already has "X is a GNU extension" warnings
- [PR #188474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/188474#issuecomment-4127078133) — @zwuis **[REGULAR]** — Clang diagnostics can also provide fix-its
- [PR #188474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/188474#issuecomment-4126981375) — @serge-sans-paille — Author wants standard alternative plus auto-fix for many Firefox instances
- [PR #188474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/188474#issuecomment-4129745287) — @serge-sans-paille — Author switches to a Clang implementation
- [PR #188474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/188474#issuecomment-4130089865) — @serge-sans-paille — Clang alternative PR #188624

### Do not document behaviors another check owns (throw-keyword-missing)

- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2891077082) — @vbvictor **[REGULAR]** — Enforced by bugprone-throw-keyword-missing

### Prefer sanitizers or existing tooling over a heuristic check that catches only part of a bug class

- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-4826911303) — @vbvictor **[REGULAR]** — Use -fsanitize=unsigned-integer-overflow; check noisy and misses simple cases
- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-4826879970) — @vbvictor **[REGULAR]** — Not useful in current state; flagging all a + b < c too much

## 3. False positives and real-world validation on large codebases


### Validate on a large codebase and report counts in the PR

- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#issuecomment-1784120351) — @PiotrZSL **[REGULAR]** — Reports 431 findings in LLVM with example output and notes

### Think through third-party/unmodifiable types and POD semantic changes (false-positive risk)

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1320236327) — @Xazax-hun — User may have no control over 3rd-party OthersPair; warning would be unactionable
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1320254959) — @PiotrZSL **[REGULAR]** — Adding initializers to POD changes semantics (memset, unions)

### Do not exclude the std namespace wholesale; libc++ and MSVC STL use clang-tidy

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364289684) — @philnik777 — Avoid excluding std wholesale since libc++ and MSVC STL use clang-tidy
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364256244) — @PiotrZSL **[REGULAR]** — Why exclude this? Exclude via isInStdNamespace or specific function if needed
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364660756) — @HerrCai0907 **[REGULAR]** — Author reconsiders: maybe shouldn't exclude this case

### Decide whether code that is "stupid but valid" should still be flagged consistently

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364248721) — @PiotrZSL **[REGULAR]** — Even int*->void*->int* round trip should be detected

### Redundant casting must not fire in template-dependent code that may change per instantiation

- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#discussion_r1450183807) — @HerrCai0907 **[REGULAR]** — Redundant casting should not be diagnosed for template parameters; may break existing code
- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#discussion_r1453762423) — @PiotrZSL **[REGULAR]** — TK_IgnoreUnlessSpelledInSource means instantiations not checked; tests exist
- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#discussion_r1449219910) — @5chmidti **[REGULAR]** — Missing NonTypeTemplateParmDecl case; provides test code

### Run the check on LLVM or another large codebase before final approval

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#pullrequestreview-1986487014) — @PiotrZSL **[REGULAR]** — LGTM; would be good to run on llvm or any other code base
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#issuecomment-2063265811) — @11happy — Author only ran on simple codebases; LLVM takes too long on his PC
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#issuecomment-2063629023) — @5chmidti **[REGULAR]** — Reviewer ran on LLVM for minutes; found macro issue

### Warn about performance impact of suggestions, or exclude non-trivial / large types

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-1975366724) — @HerrCai0907 **[REGULAR]** — initializer_list min/max can reduce performance; ignore non-trivial classes and large objects
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#issuecomment-2053737044) — @PiotrZSL **[REGULAR]** — Check is modernize, not performance; document copy cost and recommend std::ref
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#issuecomment-2038443045) — @sopyb — Author responds to performance feedback
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575265174) — @PiotrZSL **[REGULAR]** — Option documents size in bytes of trivial types above which they are ignored, default 32

### Nice-to-have: run check on bigger project like LLVM

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-2015617672) — @PiotrZSL **[REGULAR]** — Would be nice to run on bigger project like llvm
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#issuecomment-2107996325) — @VReichelt — Crash found later by user in circumstances; #91982

### Run the new check on real-world projects and verify the fix-its compile

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3025377122) — @seanm — Tried on ITK: transformation did not compile; double space after constexpr
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3025411581) — @schenker — Fixits broken: lambda parameter became `int nconstexpr `
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3025631907) — @5chmidti **[REGULAR]** — Author responds to ITK results
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3024666211) — @5chmidti **[REGULAR]** — Ran on all clang/ and clang-tools-extra with no compile errors
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3028085272) — @seanm — pugixml: function made constexpr but contains #if platform branches that are not constexpr
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3028111217) — @seanm — VTK: multiple duplicate `constexpr` inserted in template function declaration
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3029184886) — @seanm — OpenCV: fix-it fails when multiple variables declared in one statement
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3029256833) — @seanm — Function is constexpr on Mac but not on Windows due to #ifdef; platform-dependent FP
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3065932095) — @schenker — Another non-compiling fix-it with friend operator<< in anonymous namespace
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3109441579) — @seanm — VTK retry: `operator constexpr bool()` inserted at wrong location
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3026627159) — @schenker — schenker provides reproducer for wrong lambda fix-it
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3064089259) — @5chmidti **[REGULAR]** — Author fixed erase_if, volatile; still open: VTK, DeclStmt, duplicate constexpr
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3025637240) — @5chmidti **[REGULAR]** — Thanks for testing so fast; reproducing
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3025791502) — @5chmidti **[REGULAR]** — Fixed const removal and updated docs

### Platform-conditional code (#ifdef) can make results differ per platform

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3029256833) — @seanm — constexpr only valid on some platforms
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3028118092) — @5chmidti **[REGULAR]** — Author responds to pugixml #if case

### Cover generic template tests: specialization, template classes, dependent variables

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195905022) — @vbvictor **[REGULAR]** — Add tests: template functions, consteval, template classes, type-dependent variables, multiple vars in one line

### Structured bindings with user-defined get/tuple_size and destructor side effects cause FPs

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616493980) — @denzor200 **[REGULAR]** — Test destructor side effects like std::unique_lock
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616494097) — @denzor200 **[REGULAR]** — We have FP

### Check supports only builtin types to avoid lifetime/side-effect FPs

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#issuecomment-3648615797) — @denzor200 **[REGULAR]** — Check supports only builtin types because handling all types is hard; readability limit option

### Run check on large codebase and report results in PR description

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#issuecomment-3627580601) — @llvmbot — Author tested on llvm codebase (bot summary; mentions AI generation)

### Warning fatigue: consider CRTP, mixins and value-semantics hierarchies as FP sources

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3980644993) — @unterumarmung **[REGULAR]** — Safe by construction hierarchy example with value semantics and unique_ptr<Derived>
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985648134) — @unterumarmung **[REGULAR]** — CRTP, deducing-this and mixin patterns

### Pointer-to-reference style checks need very careful testing on varied codebases

- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#pullrequestreview-3830021717) — @vbvictor **[REGULAR]** — Check could have lots of false positives; needs careful testing on different codebases
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2831491054) — @vbvictor **[REGULAR]** — Test FPs: extern "C", delete p, return p, stored pointer, CXXConstructExpr, sizeof, p==q, lambdas, (*p)->member
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#issuecomment-3936646835) — @hjanuschka — Author expanded FP tests: &P, relational compare, P == 0, !P
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2899017555) — @zwuis **[REGULAR]** — Rather than blacklist, count uses/dereferences of pointer
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r3027646059) — @zwuis **[REGULAR]** — Can we check if all uses of pointer dereference it?
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2899026653) — @zwuis **[REGULAR]** — Test implicit capture
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2839161503) — @zwuis **[REGULAR]** — Tests: sizeof(P), alignas(P), decltype(P)
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2826013087) — @zeyi2 **[REGULAR]** — Handle & (address-of) as pointer usage
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2834695922) — @hjanuschka — Added address-of handling
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2825996422) — @zeyi2 **[REGULAR]** — Use isNullPointerConstant
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2825998330) — @zeyi2 **[REGULAR]** — IgnoreParenImpCasts
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2834690312) — @hjanuschka — Switched null-check detection to Expr::isNullPointerConstant

### Ask for evidence the style is used in real projects

- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-4847030710) — @vbvictor **[REGULAR]** — Check drastically reduces readability; do you know medium/large projects following this style?
- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-4864873381) — @Harald-R — Author reply

## 4. Options and configurability


### Name options by what they hold; use list/include/exclude options and new option style

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434855265) — @PiotrZSL **[REGULAR]** — Maybe IncludeTypes/ExcludeTypes since it's not just one regexp
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434339017) — @PiotrZSL **[REGULAR]** — Config is in deprecated style; use misc-must-use.Types: 'std::future'
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434854251) — @PiotrZSL **[REGULAR]** — Default list as `::std::.*mutex;::std::future`
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1435787381) — @PiotrZSL **[REGULAR]** — Add std::basic_string etc. defaults because std::string is a typedef
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1435878821) — @PiotrZSL **[REGULAR]** — Add ExcludeTypes and a test for it
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#pullrequestreview-1794165151) — @PiotrZSL **[REGULAR]** — Minor tuning of documentation, options, default configuration needed

### Use option parsing/matching helpers rather than ad hoc parsing

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434857562) — @PiotrZSL **[REGULAR]** — Merge matchers with matchesAnyListedName include/exclude; exclude non-trivial in matcher

### Consider a separate option rather than diverging behavior in an existing check

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#pullrequestreview-1607880468) — @PiotrZSL **[REGULAR]** — Put differences under configuration option of existing check, or separate check

### Add options for size thresholds, with documented defaults

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575256223) — @PiotrZSL **[REGULAR]** — Use getTypeSizeInChars().getQuantity()
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575265174) — @PiotrZSL **[REGULAR]** — Document option: integer specifies size in bytes, default 32

### Prefer fixed-width unsigned types for option values

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575604598) — @PiotrZSL **[REGULAR]** — Avoid long/int; use std::uint64_t
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575605007) — @PiotrZSL **[REGULAR]** — Why change into signed? unsigned better
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575605684) — @PiotrZSL **[REGULAR]** — Why long? use std::uint64_t
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1576934727) — @PiotrZSL **[REGULAR]** — -Wsign-compare warning; static_cast to std::uint64_t

### Name boolean options so on/off semantic is unambiguous; avoid conflicting flags

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#issuecomment-2676089634) — @vbvictor **[REGULAR]** — Renamed WarnOnlyOnMultipleLocks to WarnOnSingleLocks; two flags together confusing
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949856053) — @PiotrZSL **[REGULAR]** — Maybe WarnOnlyOnMultipleLocks?
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1953503819) — @vbvictor **[REGULAR]** — New flag WarnOnUsingAndTypedef warns about lock_guard in using/typedef
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1953509149) — @vbvictor **[REGULAR]** — New flag helps users who only want multiple lock_guard fixes
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1978260058) — @vbvictor **[REGULAR]** — Option WarnOnSingleLocks false gives only warnings on consecutive locks
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1986426286) — @vbvictor **[REGULAR]** — Test for option=false in dedicated test file
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1978269919) — @vbvictor **[REGULAR]** — Option for using/typedef so user fixes one alias, not many usages

### Document option dependencies (e.g. check relies on const)

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178064113) — @denzor200 **[REGULAR]** — Docs should recommend running after misc-const-correctness
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178077574) — @5chmidti **[REGULAR]** — Will extend docs to explain const dependency
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178055553) — @denzor200 **[REGULAR]** — Never changes to static constexpr; intended?

### Document options precisely: boolean options default phrase, indent

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119168096) — @vbvictor **[REGULAR]** — Suggestion: Default value is `false`.
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119176158) — @vbvictor **[REGULAR]** — Option text rephrase: when true treat calls with mutable ref or pointer param as write
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138658356) — @vbvictor **[REGULAR]** — Option description with 2 spaces indent
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2142811963) — @EugeneZelenko **[REGULAR]** — Suggested option wording
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2142812969) — @EugeneZelenko **[REGULAR]** — Default is `false`
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2142814405) — @EugeneZelenko **[REGULAR]** — :option: role usage
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2142822704) — @EugeneZelenko **[REGULAR]** — :option: role when true
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2142823732) — @EugeneZelenko **[REGULAR]** — :option: role when false
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138635307) — @ConcreteCactus — Author clarified description

### Make a mapping option for fixes (key=value type list)

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3037299556) — @vbvictor **[REGULAR]** — e.g. int=int32_t;float=float32_t;char=char8_t
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3037227118) — @carlosgalvezp **[REGULAR]** — users can specify mapping of wanted types via option

### Make each warning category separately configurable (WarnOnInts/Floats/Chars) and document each

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2187812476) — @jj-marr — warn on int should also be a config option
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188041793) — @jj-marr — no WarnOnInt option documentation
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188041445) — @jj-marr — Ints should not be linted when WarnOnChars alone enabled
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188041837) — @jj-marr — should be true by default
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188041927) — @jj-marr — should be true by default; maybe C++23+ only
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188655335) — @vbvictor **[REGULAR]** — Create custom matchers for int/float/char and combine by option

### Emit configuration warning in constructor for invalid option combinations

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199458385) — @vbvictor **[REGULAR]** — Give config warning in ctor; see ConstCorrectnessCheck.cpp

### Option default is last sentence in option docs; sentence structure

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199231162) — @EugeneZelenko **[REGULAR]** — Default should be last sentence; 80 chars
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199233068) — @EugeneZelenko **[REGULAR]** — Default should be last sentence
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199233617) — @EugeneZelenko **[REGULAR]** — 80-chars; default last sentence
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180151295) — @EugeneZelenko **[REGULAR]** — Default is `false`
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180151863) — @EugeneZelenko **[REGULAR]** — Default is constexpr
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199232217) — @EugeneZelenko **[REGULAR]** — Example with option enabled heading
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199233322) — @EugeneZelenko **[REGULAR]** — Use :option: role
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199233831) — @EugeneZelenko **[REGULAR]** — Example with WarnOnChars enabled

### Option naming & semantics: describe what the true value does and default

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195869312) — @vbvictor **[REGULAR]** — Rename to WarnInConstexprFuncBeforeCpp23 or similar
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195869862) — @vbvictor **[REGULAR]** — Default value at end of description
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195870281) — @vbvictor **[REGULAR]** — Suggested option text describing true/false
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2286276055) — @vbvictor **[REGULAR]** — When `false`, integer types are not flagged. Default is `true`.
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2399126898) — @vbvictor **[REGULAR]** — Remove standalone "Default is xxx" lines; last sentence
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2327520752) — @EugeneZelenko **[REGULAR]** — Please add default value
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2265071347) — @jj-marr — Author asks about readability checks having default last
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2296796286) — @jj-marr — Author justifies int replacement examples

### Prefer user-specified type lists over size-threshold heuristics (brittle UX)

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#issuecomment-3057505249) — @carlosgalvezp **[REGULAR]** — Size threshold is brittle: adding a field in header changes all clients; prefer user-specified types
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3361644297) — @vbvictor **[REGULAR]** — Without fixits hard for large codebases; need option for replacement types mapping
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3361949921) — @vbvictor **[REGULAR]** — Author planned time/space/compat choices; maintainers discuss
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3362764088) — @vbvictor **[REGULAR]** — long int differs by platform; discussion of auto-fix mapping
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3373746876) — @vbvictor **[REGULAR]** — Go with long int->int64_t unconditionally; platform-dependent fixes unreliable
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3373778409) — @vbvictor **[REGULAR]** — Different fix-its per host machine puzzling; against
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3373885481) — @jj-marr — Author convinced
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3369290802) — @jj-marr — Author autofix proposal
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3362032303) — @jj-marr — Author reply on fixes
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2296807101) — @jj-marr — On embedded systems platform differences cause problems

### Provide configurable function-name list (size;length) and cover free functions

- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-4847030710) — @vbvictor **[REGULAR]** — Custom list of size-functions default size;length; also std::size
- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#discussion_r3493361507) — @EugeneZelenko **[REGULAR]** — Option doc: set to `::std::array,::CustomClass`
- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#discussion_r3493362512) — @EugeneZelenko **[REGULAR]** — Default is empty string meaning nothing ignored
- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#discussion_r3493626233) — @Harald-R — Author changed

## 5. AST matcher idioms, language-mode guards, traversal mode, performance


### Never parse source text manually; use the AST and BinaryOperatorKind

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#pullrequestreview-1924992115) — @PiotrZSL **[REGULAR]** — Manual code parsing is not allowed; check implementable in ~60 lines with AST
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517784965) — @PiotrZSL **[REGULAR]** — Avoid manual parsing
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517786249) — @PiotrZSL **[REGULAR]** — Use BinaryOperatorKind
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517788915) — @PiotrZSL **[REGULAR]** — Manual parsing breaks on function calls with strings containing parens; AST already does the work
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517790425) — @PiotrZSL **[REGULAR]** — No need for getSourceText; operate on AST and use FixItHint::CreateInsertion
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#pullrequestreview-1947062184) — @PiotrZSL **[REGULAR]** — Not bad, few issues left mainly with getOpcode (string compare vs enum)
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1530902970) — @PiotrZSL **[REGULAR]** — Operator priority needs checking; compare getOpcode enum values not strings
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546488754) — @sopyb — (author) restructured away from text handling

### Use parent/child matching to emit one diagnostic per nested sub-expression

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517783830) — @PiotrZSL **[REGULAR]** — Generate multiple warnings via binaryOperator(hasParent(binaryOperator())) and compare priorities

### Use IgnoreImpCasts on operands so implicit conversions do not hide matches

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525146322) — @5chmidti **[REGULAR]** — Add ->IgnoreImpCasts() so 1U + 2 * 3 detected; add mixed-type tests

### Use BeginLoc/EndLoc of BinaryOperator directly

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525143077) — @5chmidti **[REGULAR]** — No need for getLHS/getRHS; BinOp begin/end locs work; declare const

### Use TK_IgnoreUnlessSpelledInSource / getCheckTraversalKind to skip implicit code

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434338158) — @PiotrZSL **[REGULAR]** — Consider excluding implicit code with TK_IgnoreUnlessSpelledInSource
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434855848) — @PiotrZSL **[REGULAR]** — isImplicit isn't needed because getCheckTraversalKind is used
- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#discussion_r1453762423) — @PiotrZSL **[REGULAR]** — TK_IgnoreUnlessSpelledInSource means template instances aren't checked
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1530907243) — @PiotrZSL **[REGULAR]** — Add TK_IgnoreUnlessSpelledInSource to exclude template instances
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1540007376) — @PiotrZSL **[REGULAR]** — Without it multiple warnings for template instances and fix overlap
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1527588342) — @PiotrZSL **[REGULAR]** — Consider TK_IgnoreUnlessSpelledInSource to exclude implicit code

### Restrict check to proper language modes (isLanguageVersionSupported)

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434342366) — @PiotrZSL **[REGULAR]** — Consider restricting check to C++, or disable when C is used
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1313654967) — @EugeneZelenko **[REGULAR]** — LangOpts.CPlusPlus should be enough
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1363985076) — @PiotrZSL **[REGULAR]** — Check could work also in C

### Use canonical-type matchers so typedefs and templates are handled

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364241443) — @PiotrZSL **[REGULAR]** — Won't work behind typedef/template; use hasCanonicalType(pointsTo(voidType()))
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1435787381) — @PiotrZSL **[REGULAR]** — std::string is a typedef of basic_string; matcher would miss it

### Prefer existing matchers (isReferenced) and bind the most precise node

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434556563) — @PiotrZSL **[REGULAR]** — isReferenced is newer; stick to it
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1363983173) — @PiotrZSL **[REGULAR]** — Bind cast to void* rather than parent cast
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364256244) — @PiotrZSL **[REGULAR]** — Use BuiltinBitCastExpr::classof or anyOf(cxxStaticCastExpr, ...) instead of exclusion

### Be careful with implicit constructors/deleted members when matching declarations

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1313713462) — @PiotrZSL **[REGULAR]** — What if the constructor is deleted?
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1320248723) — @PiotrZSL **[REGULAR]** — Implicit ctors not visible in AST until used; hasDefaultConstructor and unless(has(ctor)) unreliable
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1313713593) — @PiotrZSL **[REGULAR]** — Contradictory matchers; be more specific

### Use getExprLoc for diagnostic location

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1366564863) — @PiotrZSL **[REGULAR]** — Consider using CE->getExprLoc()

### Do not rely on isExpansionInSystemHeader in each check; handled generically

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1435878640) — @PiotrZSL **[REGULAR]** — Remove unless(isExpansionInSystemHeader()); handled in generic way for all checks

### Do not add new ASTMatchers casually: needs docs, tests, registration, clang release notes

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364251565) — @PiotrZSL **[REGULAR]** — New matcher needs docs update, unit test, registration for clang-query, clang release notes

### Null-check types from AST accessors

- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#discussion_r1449370032) — @5chmidti **[REGULAR]** — Should these three getType results be checked with isNull?

### Name locals meaningfully (srcType/dstType)

- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#discussion_r1450160663) — @HerrCai0907 **[REGULAR]** — type1/type2 are not good names; use dstType/srcType
- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#discussion_r1454373005) — @5chmidti **[REGULAR]** — Function name areBinaryOperatorOperandsTypesEqual misleading vs what it does

### Use llvm::ArrayRef for parameters

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1313636591) — @Xazax-hun — Take arguments using llvm::ArrayRef for wide container support

### Avoid string/text manipulation to compute fix-it ranges; use Lexer and AST nodes

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-1970089624) — @PiotrZSL **[REGULAR]** — In short, avoid any string parsing/manipulation
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545459224) — @5chmidti **[REGULAR]** — Using strings to compute removal locations is not a good idea; use AST then Lexer
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545537651) — @PiotrZSL **[REGULAR]** — Over-complicated; replace text between args with `,` and wrap with std::min({ ... })
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545536557) — @PiotrZSL **[REGULAR]** — You do not need to parse comments
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1527589153) — @PiotrZSL **[REGULAR]** — The -2 may break with spaces and comments
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-1961509831) — @PiotrZSL **[REGULAR]** — generateReplacement may not produce proper output once whitespace/comments appear
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#issuecomment-2027674864) — @sopyb — Author struggles detecting if a location is in a comment; faulty diagnostics with '(' in comments

### Do not emit diagnostics for operators with existing compiler warnings

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1540000444) — @PiotrZSL **[REGULAR]** — Shouldn't check Or/And, there is compiler warning

### Use unless(isAssignmentOperator()/isComparisonOperator()) matchers

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1545539913) — @PiotrZSL **[REGULAR]** — Use unless(isAssignmentOperator()), unless(isComparisonOperator()), hasAnyOperatorName exclusions
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525169023) — @5chmidti **[REGULAR]** — Should also detect cxxOperatorCallExpr and cxxRewrittenBinaryOperator; restrict to +-*/%

### Factor repeated matchers into shared variables

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536826878) — @5chmidti **[REGULAR]** — Repeating yourself; add const auto CallsStdMax variable
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1539970813) — @PiotrZSL **[REGULAR]** — Remove duplicates with shared MaxMatcher
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1527589056) — @PiotrZSL **[REGULAR]** — Bind both matchers to same name "call"

### Use token ranges / Lexer for end locations

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1540001528) — @PiotrZSL **[REGULAR]** — May not be proper EndLoc; get width of token via Lexer or use token-based range
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536828187) — @5chmidti **[REGULAR]** — Use CharSourceRange::getTokenRange(TopCall->getSourceRange())

### Stream a source range into the diagnostic so the issue is underlined

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1536252412) — @5chmidti **[REGULAR]** — Stream range into diagnostic so operator underlined; easier in clangd

### Move emission into helper rather than filling vectors of results

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1545470093) — @5chmidti **[REGULAR]** — Move emitting diagnostic into function by passing the check, like UseAfterMoveCheck

### Avoid out-arguments; return values/structs

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1530897563) — @PiotrZSL **[REGULAR]** — Use return value instead of in-out argument
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1527587961) — @PiotrZSL **[REGULAR]** — Return struct instead of manipulating out arguments

### Use SourceRange rather than pair of SourceLocations

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1530891990) — @PiotrZSL **[REGULAR]** — use SourceRange instead of pair of source locations
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1536810382) — @5chmidti **[REGULAR]** — Constructing SourceRange from SourceRange; use Diag << Insertion

### Guard null/empty cases and iterator end arithmetic

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545749780) — @PiotrZSL **[REGULAR]** — What if getSubExpr returns nullptr?
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545749706) — @PiotrZSL **[REGULAR]** — Check Call->getNumArgs()==0 just in case
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545750187) — @PiotrZSL **[REGULAR]** — Never use -1 on .end; use std::advance and verify elements
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525220628) — @5chmidti **[REGULAR]** — BinOp never nullptr here, check redundant
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-1970349926) — @PiotrZSL **[REGULAR]** — Check code for missing checks (nullptr, iterators); split code into lambdas/functions

### Use early continue / split large loops into functions

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545749458) — @PiotrZSL **[REGULAR]** — Move dyn_cast to the loop beginning with early continue
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545749524) — @PiotrZSL **[REGULAR]** — Invert if with continue
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545749612) — @PiotrZSL **[REGULAR]** — Split parts of for into functions or lambdas

### Skip cases where the match is inside a macro

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1539978517) — @PiotrZSL **[REGULAR]** — Consider excluding code where TopCall is in macro
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#issuecomment-2063629023) — @5chmidti **[REGULAR]** — Found issue with macros: sink((ARG)) / FUN(ARG) incorrectly diagnosed; EndLoc invalid
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#issuecomment-2072034127) — @11happy — Author fix: return if EndLoc.isInvalid()
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1544235406) — @PiotrZSL **[REGULAR]** — Tests needed with macros like max3(a,b,c)

### Do not use redundant pointer vs reference; skip std::vector<int>::size_type pitfalls

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1527587832) — @PiotrZSL **[REGULAR]** — Not needed; take reference instead of pointer
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1527588870) — @PiotrZSL **[REGULAR]** — May not work for std::vector<int>::size_type

### Do not need includes handling when no new include is needed

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1527588556) — @PiotrZSL **[REGULAR]** — std::min/max already used, no need to check or change includes
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1527662792) — @sopyb — Author: initializer_list overloads need <algorithm> explicitly
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536829184) — @5chmidti **[REGULAR]** — TopCall may be in a header; use createIncludeInsertion with FileID of TopCall

### Simplify with dyn_cast and IgnoreImplicit

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545448909) — @5chmidti **[REGULAR]** — Skip MaterializeTemporaryExpr cast via IgnoreImplicit
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545536522) — @PiotrZSL **[REGULAR]** — Remove TempExpr; use getSubExpr()->IgnoreImplicit()
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546595359) — @5chmidti **[REGULAR]** — Only InitList needs nullptr check
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546611547) — @5chmidti **[REGULAR]** — Simplify using drop_end and SmallVector

### Use Twine / SmallVector / StringRef

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545536280) — @PiotrZSL **[REGULAR]** — use llvm::StringRef instead of const std::string&
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545748595) — @PiotrZSL **[REGULAR]** — use llvm::SmallVector
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545750465) — @PiotrZSL **[REGULAR]** — use Twine to merge strings
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536835504) — @5chmidti **[REGULAR]** — Many modifications to ReplacementText; maybe llvm::Twine
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1539983139) — @PiotrZSL **[REGULAR]** — SmallString with preallocation or reserve

### Template type deduction and explicit template args need casts

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536834520) — @5chmidti **[REGULAR]** — Explicit template arg e.g. std::min<int>(0U, 0.0) requires cast; deduced does not
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1531920133) — @sopyb — Author unsure cast is needed

### Make sure matchers do not leak into lambdas (hasDescendant pitfalls)

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1990418760) — @HerrCai0907 **[REGULAR]** — Common bug of hasDescendant: matches statements inside lambda
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1994084617) — @vbvictor **[REGULAR]** — Author adds lambda tests PositiveLambda

### Resolve typedef/using with hasUnqualifiedDesugaredType rather than matching alias declarations

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1978228841) — @HerrCai0907 **[REGULAR]** — Use hasUnqualifiedDesugaredType to resolve using and typedef
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1990418061) — @HerrCai0907 **[REGULAR]** — What is background of this matcher? Get raw type via hasUnqualifiedDesugaredType
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1994098507) — @vbvictor **[REGULAR]** — Author copied pattern from ReplaceAutoPtrCheck
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949878727) — @PiotrZSL **[REGULAR]** — Add tests with positive using typedefs

### Avoid getQualifiedNameAsString; use isInStdNamespace and name matching

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949867081) — @PiotrZSL **[REGULAR]** — Can this be done without getQualifiedNameAsString? Use isInStdNamespace
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949872308) — @PiotrZSL **[REGULAR]** — Check first decl type, then name
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003412559) — @PiotrZSL **[REGULAR]** — Check isIdentifier or assert on unnamed declarations
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2005061369) — @PiotrZSL **[REGULAR]** — getName already asserts; handle anonymous classes properly instead of crashing
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2006560140) — @vbvictor **[REGULAR]** — Added isLockGuardDecl function

### Prefer clean declarative matchers (equalsBoundNode) over custom matcher for grouping

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003441455) — @PiotrZSL **[REGULAR]** — hasMultiple is useless; use has(declStmt(...)).bind("first") with equalsBoundNode
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003443125) — @PiotrZSL **[REGULAR]** — same for single matcher
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#pullrequestreview-2685762024) — @HerrCai0907 **[REGULAR]** — Matcher for single vs multiple unclear; sub compound statements cases
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003532983) — @vbvictor **[REGULAR]** — Author debates readability of loop vs equalsBoundNode
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2005270654) — @HerrCai0907 **[REGULAR]** — Old version incorrect; try reviewer's matchers
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2006563032) — @vbvictor **[REGULAR]** — New matchers work; old had bug, test added
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003434380) — @PiotrZSL **[REGULAR]** — Builder reuse could leak bindings between matchers
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1978250402) — @HerrCai0907 **[REGULAR]** — Matching too many cases: two independent lock_guards separated by code should not warn

### Exclude system headers where appropriate

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949872008) — @PiotrZSL **[REGULAR]** — Consider excluding system headers

### Take care of Twine lifetimes: never store temporary std::string in a Twine

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575638076) — @PiotrZSL **[REGULAR]** — Twine stores pointer to std::string, temporary destroyed; call .str(); that others do it doesn't mean it's correct
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575682263) — @PiotrZSL **[REGULAR]** — AddressSanitizer reports stack-use-after-scope in Twine
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-2016302187) — @PiotrZSL **[REGULAR]** — Fix sanitizer issue
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575258957) — @PiotrZSL **[REGULAR]** — Assign getAsString to a local to avoid use-after-free

### Canonicalize types before stripping qualifiers/references

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575250373) — @PiotrZSL **[REGULAR]** — Call getCanonicalType before getNonReferenceType for type aliases
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575256909) — @PiotrZSL **[REGULAR]** — getCanonicalType before getUnqualifiedType
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003414254) — @PiotrZSL **[REGULAR]** — try first getCanonicalType then getUnqualifiedType

### Use QualType::isTrivialType

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575254235) — @PiotrZSL **[REGULAR]** — Why not ResultType.isTrivialType(*Match.Context)?

### Run clang-tidy on your own check code (clang-tidy self-check warnings)

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1576955347) — @PiotrZSL **[REGULAR]** — Unchecked optional access warning in the check source
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1576956726) — @PiotrZSL **[REGULAR]** — Invalid case style for variable isResultTypeTrivial
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2216006379) — @EugeneZelenko **[REGULAR]** — Braced initialization? Good idea to run Clang-Tidy
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1576934727) — @PiotrZSL **[REGULAR]** — -Wsign-compare warning in check code

### Prefer small vectors, range-for, continue

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949867533) — @PiotrZSL **[REGULAR]** — use small vector
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949867766) — @PiotrZSL **[REGULAR]** — use small vectors
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949874213) — @PiotrZSL **[REGULAR]** — use range-for
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949875923) — @PiotrZSL **[REGULAR]** — Change switch into two ifs
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949869460) — @PiotrZSL **[REGULAR]** — Refactor to call AddAndClearCurrentGroup once using continue
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003422378) — @PiotrZSL **[REGULAR]** — CurrentLockGuardGroup.append(LockGuards)
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003418861) — @PiotrZSL **[REGULAR]** — Nothing to move; they are pointers
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949864325) — @PiotrZSL **[REGULAR]** — Consider moving constructor to cpp
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575249533) — @PiotrZSL **[REGULAR]** — Move into existing if/else
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575404672) — @sopyb — Author keeps line out of if/else
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575601180) — @PiotrZSL **[REGULAR]** — Move lines instead
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546618384) — @5chmidti **[REGULAR]** — getLocForEndOfToken may be unnecessary; remove and tests still pass
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546626429) — @5chmidti **[REGULAR]** — LanguageOpt should be const&
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546629423) — @5chmidti **[REGULAR]** — Move InnerReplacements where needed
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546731340) — @5chmidti **[REGULAR]** — Simplify removal fixes
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546757211) — @5chmidti **[REGULAR]** — Move fix adding after creating diag
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546759344) — @5chmidti **[REGULAR]** — CreateRemoval has SourceRange overload; no manual token range
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1548115800) — @5chmidti **[REGULAR]** — Rewrite as FixItHints.append(InnerReplacements)
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1548126812) — @5chmidti **[REGULAR]** — Diagnostic has ArrayRef<FixItHint> overload; Diagnostic << Replacement
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1547004150) — @sopyb — Author gets odd fix location with getEndLoc; token placed before last argument
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1547005317) — @sopyb — Debugged Result.Last correct but still wrong output
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1547002886) — @sopyb — Moving replacements to check function lets check fixes vector empty
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546738330) — @5chmidti **[REGULAR]** — Add comment why <= 2 is needed

### Override isLanguageVersionSupported rather than guarding inside matchers

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2025555383) — @vbvictor **[REGULAR]** — Override isLanguageVersionSupported to put LangOpts.CPlusPlus there
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2062493454) — @ConcreteCactus — Author: CPlusPlus includes C? no C-only LangOpt
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2025597689) — @vbvictor **[REGULAR]** — Why require c++11? remove argument
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2040667394) — @ConcreteCactus — Check flags C++11-specific errors; -std default is C++11-or-later
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2040669161) — @vbvictor **[REGULAR]** — Use -std=c++11,c++14 to cover range and avoid FPs

### Match call/binary operator directly; handle overloaded operators

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2021470475) — @PiotrZSL **[REGULAR]** — Matcher runs too often; match callExpr and binaryOperator directly; overloaded operators?
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2040648163) — @ConcreteCactus — Overloaded operators derive from CallExpr
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2062441560) — @ConcreteCactus — Matches binary ops, calls, InitListExpr, CXXConstructExpr, ArraySubscriptExpr directly

### Do not assert on nullptr from dyn_cast; return false

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2025641600) — @vbvictor **[REGULAR]** — If nullptr, do not die on assert, just return false
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2025640436) — @vbvictor **[REGULAR]** — Avoid duplicate casts
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2062495525) — @ConcreteCactus — Removed duplicate casts

### Custom matchers in anonymous namespace

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2025582080) — @vbvictor **[REGULAR]** — Put custom matchers in anonymous namespace
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178039653) — @vbvictor **[REGULAR]** — Regular functions should be outside anon namespace; new check will flag

### Use auto for matchers

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2025599992) — @vbvictor **[REGULAR]** — Usually use auto instead of explicit type for matchers

### Use enum with uint8_t

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2025573728) — @vbvictor **[REGULAR]** — Consider enum AccessKind : uint8_t
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2040648976) — @ConcreteCactus — Flag field so uint8_t

### Check performance of new check on the codebase

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3024666211) — @5chmidti **[REGULAR]** — Author ran on clang/ and clang-tools-extra: no compile errors; shared perf numbers
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178059479) — @5chmidti **[REGULAR]** — Based on const to avoid duplicating const-correctness cost

### Use isConstexprSpecified helper

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178041927) — @vbvictor **[REGULAR]** — Use FDecl->isConstexprSpecified()
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178044563) — @vbvictor **[REGULAR]** — same
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178047656) — @vbvictor **[REGULAR]** — same

### Use range-for with const refs

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178040913) — @vbvictor **[REGULAR]** — Suggests loop with const CXXBaseSpecifier

### Narrow matchers: put predicates inside AST matchers rather than filtering in check()

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2183908847) — @vbvictor **[REGULAR]** — Matchers too wide; put predicates directly inside AST matchers
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#pullrequestreview-2984927233) — @vbvictor **[REGULAR]** — Matchers need some rework
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188655335) — @vbvictor **[REGULAR]** — Custom matchers combined with option conditionals

### Match on types not on type-name strings (AI tendency)

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188651723) — @vbvictor **[REGULAR]** — Type-name approach bloated and error-prone; reuse IntegerTypesCheck logic with builtin kinds
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3051977566) — @vbvictor **[REGULAR]** — AI tends to compare types as raw strings and match like text, not AST; guide it with other checks and AST dump
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2185569122) — @EugeneZelenko **[REGULAR]** — const std::string TypeName = QT.getAsString()

### Unify matchers: single typeLoc matcher with one bind

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199492881) — @vbvictor **[REGULAR]** — Simplify 4 matchers into one; typeLoc(loc(hasType(...))).bind("type"); see ReplaceAutoPtrCheck

### Handle typedefs/using aliases (desugar) deliberately and document

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2194056022) — @vbvictor **[REGULAR]** — For typedefs check underlying type; unqualified desugared for `using MyLong = long`
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199033537) — @jj-marr — Author deliberately omits alias case
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188864521) — @jj-marr — Author: typedefs don't create new type; if works for Google check works here
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199490713) — @jj-marr — Author: system-header alias would also trigger
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199442321) — @vbvictor **[REGULAR]** — clang-tidy suppresses warnings from system headers by default

### Move non-state helper functions to .cpp as static

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188649562) — @vbvictor **[REGULAR]** — If function doesn't need fields move to .cpp with static

### Use assert(BT) rather than conditionals when guaranteed

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199497605) — @vbvictor **[REGULAR]** — assert(BT)

### Early return for empty collections

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188655929) — @vbvictor **[REGULAR]** — if (TypeStrings.empty()) return; no braces

### Use existing matchers (isAnyCharacter, isBuiltinFloatingPoint) rather than reimplementing

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2202965959) — @5chmidti **[REGULAR]** — Use existing isAnyCharacter matcher
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2202964130) — @5chmidti **[REGULAR]** — Why not BT->isBuiltinFloatingPoint() like in check
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2399061236) — @vbvictor **[REGULAR]** — Create AST_MATCHER on BuiltinType rather than casting every time

### Bind all matches to same name to save repetition

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2202960459) — @5chmidti **[REGULAR]** — Bind each match with same name and getNodeAs<ValueDecl>

### Use isInvalid()

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2395957022) — @vbvictor **[REGULAR]** — There is .isInvalid()

### Assert liberally on matcher invariants

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2300877103) — @vbvictor **[REGULAR]** — assert(TL); we expect matchers to work
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195875586) — @vbvictor **[REGULAR]** — assert(Var); constexprVar always valid
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199497605) — @vbvictor **[REGULAR]** — assert(BT)

### Language-version support: constexpr exists since C++11 and C23

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2197950437) — @localspook **[REGULAR]** — isLanguageVersionSupported: LangOpts.CPlusPlus11 || LangOpts.C23

### Put option-dependent conditions inside matchers

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195890103) — @vbvictor **[REGULAR]** — Put logic in ASTMatchers with isStaticLocal, option-dependent hasParent(functionDecl(isConstexpr()))

### Don't wrap in traverse(TK_AsIs...) as it is default

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2326365287) — @zwuis **[REGULAR]** — TK_AsIs is default; write Matcher instead of traverse(TK_AsIs, Matcher)

### Handle deduced class template types (CTAD) as well as AutoType

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2326375887) — @zwuis **[REGULAR]** — Handle `for (S s : arr)` with template CTAD; refer to isUndeducedType

### Do not keep unused variables

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2326377946) — @zwuis **[REGULAR]** — Variable not needed, discard result

### Use mini-inlining and simple helper structure

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2326367206) — @zwuis **[REGULAR]** — Can we inline this function?

### Const SourceRange / avoid redundant initializations

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335224847) — @nicovank **[REGULAR]** — std::string HintString = "" suggestion
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335247477) — @nicovank **[REGULAR]** — SourceRange LoopVarSourceRange
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335225513) — @nicovank **[REGULAR]** — Remove line
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335196609) — @nicovank **[REGULAR]** — Only vector is used below
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335168357) — @nicovank **[REGULAR]** — Accidental revert
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335192666) — @nicovank **[REGULAR]** — This is invalid code (in test)

### Exclude macros with a generic isInMacro matcher inside the matcher

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346174110) — @vbvictor **[REGULAR]** — Place in matchers; custom matcher isInMacro using getBeginLoc().isMacroID()
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2366379966) — @vbvictor **[REGULAR]** — Move whole logic to matchers, check macro there; need generic isInMacro matcher

### Exclude system headers/implicit code (template instances) to avoid conflicting fixes

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2437500475) — @PiotrZSL **[REGULAR]** — Consider excluding system headers or implicit code like template instances; fix conflicts

### Skip expensive calls when not needed; use value_or

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2437505847) — @PiotrZSL **[REGULAR]** — If IgnoreInexpensiveVariables not set, no need to call isExpensiveToCopy; use value_or

### Early return pattern

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346175494) — @vbvictor **[REGULAR]** — Use early return if (!IsMutated)

### Decomposition / structured binding handling

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2437519315) — @PiotrZSL **[REGULAR]** — Catching DecompositionDecl; need to check properly
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346227746) — @vbvictor **[REGULAR]** — Tests: typedef, Generic& G, macros, structured bindings; test everything in unless()
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2437521373) — @PiotrZSL **[REGULAR]** — Missing tests with auto&& and const auto

### Naming of locals: LoopVarTypeSourceRange

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2437509343) — @PiotrZSL **[REGULAR]** — LoopVarTypeSourceRange
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2437511933) — @PiotrZSL **[REGULAR]** — No need for getName; safer without it
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346167949) — @vbvictor **[REGULAR]** — HasReferenceOrPointerType naming
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335377959) — @nicovank **[REGULAR]** — Rename matcher variable HasReferenceOrPointerTypeOrIsAllowed

### Language support: avoid ObjC unless intended; use isLanguageVersionSupported properly

- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2366382400) — @vbvictor **[REGULAR]** — Set isLanguageVersionSupported to CPlusPlus || C99; ObjC semantics may differ
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2379872762) — @localspook **[REGULAR]** — If goal is disable for ObjC, return !LangOpts.ObjC
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2366515166) — @HerrCai0907 **[REGULAR]** — Changing default needs RFC
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2369866012) — @vbvictor **[REGULAR]** — Needs RFC for default language
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2393748964) — @vbvictor **[REGULAR]** — Further discussion in RFC: which language supported by default
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2369734158) — @carlosgalvezp **[REGULAR]** — Check should not specify default; downgrade check_clang_tidy to c++98-or-later
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2369834888) — @vbvictor **[REGULAR]** — Someone needs to do it
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2366512107) — @HerrCai0907 **[REGULAR]** — Check has no standard-related content
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2367227793) — @vbvictor **[REGULAR]** — Then it should run in 98-or-later
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346204338) — @vbvictor **[REGULAR]** — c++11 is default; why c++17?
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346196705) — @vbvictor **[REGULAR]** — Why do you need -std=c++14?
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2383718523) — @flowerhack — Author: C++17 CTAD test; can move to separate file
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2366380853) — @vbvictor **[REGULAR]** — Set c++98-or-later in test RUN since works in any standard

### Use mapAnyOf matcher to simplify

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2601032341) — @zwuis **[REGULAR]** — Could be simplified with mapAnyOf
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616555977) — @denzor200 **[REGULAR]** — Author uses mapAnyOf to remove templated overload
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616442113) — @denzor200 **[REGULAR]** — Author asks how to match without implicitCastExpr
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616657809) — @zwuis **[REGULAR]** — hasCastKind(CK_NoOp) mishandles base class members; use memberExpr(hasObjectExpression(ignoringParenImpCasts(...)))

### Variable shadowing and scoping edge cases (inner scopes, structured bindings)

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2601023965) — @zwuis **[REGULAR]** — Allow same name in inner statements? structured bindings?
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616550591) — @denzor200 **[REGULAR]** — Author: both cases handled; checking
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616550971) — @denzor200 **[REGULAR]** — Structured bindings potential FP
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616493980) — @denzor200 **[REGULAR]** — Add test with structured binding of user type with side effects and custom std::get/tuple_size
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616494097) — @denzor200 **[REGULAR]** — FP in such case

### Express filtering as predicates in registerMatchers (isVirtual, isMain, isExternC) instead of in check()

- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2831413437) — @vbvictor **[REGULAR]** — Predicates inside registerMatchers; existing isVirtual/isMain or AST_MATCHER
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2839158975) — @zwuis **[REGULAR]** — isExternC pre-existing matcher
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2857949551) — @vbvictor **[REGULAR]** — Should be all in matchers
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2867369895) — @CarvedCoder — Author moving into matchers with has(fieldDecl())
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2867639535) — @zwuis **[REGULAR]** — Only isExternC has gone currently
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2839147556) — @zwuis **[REGULAR]** — unless(isVariadic()) seems unnecessary
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2831497111) — @vbvictor **[REGULAR]** — Match function first, then parmVarDecl with hasParameter; no ancestor
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2831514353) — @zwuis **[REGULAR]** — One function may have several diagnosed params; hasParent instead of hasAncestor
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2839149420) — @zwuis **[REGULAR]** — Use assert

### System-header skipping is already default; don't add it again

- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2831409877) — @vbvictor **[REGULAR]** — Already skip system headers by default

### Use field_empty() to check derived class itself adds data

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2867149751) — @zeyi2 **[REGULAR]** — isEmpty() false if base non-empty; use field_empty()

### Run on data members: use has(fieldDecl())

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2867369895) — @CarvedCoder — Using has(fieldDecl())

### Use mapped line/column numbers in tests

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2857953045) — @vbvictor **[REGULAR]** — Use line/column numbers

### Use getCheckTraversalKind instead of manually excluding instantiations

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006621258) — @localspook **[REGULAR]** — Add getCheckTraversalKind returning TK_IgnoreUnlessSpelledInSource; check never visits instantiations

### Do not warn when either type is unresolved/dependent unless proven redundant

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006659905) — @localspook **[REGULAR]** — On unresolvedLookupExpr one type unknown; can we be sure cast is redundant?
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006762492) — @hnrklssn — Author: template test case needs it
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006855068) — @localspook **[REGULAR]** — Makes sense

### Hardcode helper parameters used only once; avoid needless generic matchers

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006859482) — @localspook **[REGULAR]** — AnyCalleeName takes CalleeName param unnecessarily

### Use argumentCountIs and new matchers rather than manual checks

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3029155922) — @zwuis **[REGULAR]** — Use argumentCountIs in registerMatchers
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3029177781) — @zwuis **[REGULAR]** — Create a new matcher
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3030621680) — @hnrklssn — Author applies
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3030624227) — @hnrklssn — Added templateArgumentLocCountIs

### Spell out types when not obvious from initializer

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3024493649) — @localspook **[REGULAR]** — for (const DynTypedNode Parent : ...)

### Comment accuracy

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3024416703) — @localspook **[REGULAR]** — Fix comment: should not warn for `A *a = cast<C>(d)`

### Use static constexpr StringRef arrays

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006614608) — @localspook **[REGULAR]** — static constexpr StringRef FunctionNames[]

### Use llvm_unreachable with message-free form

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006632032) — @localspook **[REGULAR]** — llvm_unreachable("")

## 6. Diagnostic message wording


### Print the offending type in the diagnostic

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434337785) — @PiotrZSL **[REGULAR]** — Print type in this message

### Keep warning text concise; consistent with docs

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517791342) — @PiotrZSL **[REGULAR]** — Wording: `Check for missing parentheses in ...` (doc summary)

### Consider one warning + notes for details

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1313639483) — @Xazax-hun — One warning for ctor and a note per field is an alternative

### Show where the source type originates with a note

- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#discussion_r1449219910) — @5chmidti **[REGULAR]** — Likes that you see where type comes from; missing NTTP case

### Use quotes around code names; make message describe single diagnostic

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536828747) — @5chmidti **[REGULAR]** — Please add ' quotes around std::%0 and %1
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545461345) — @5chmidti **[REGULAR]** — Message should say "do not use nested 'std::%0' calls, use an initializer list instead"

### Diagnostic should explain which operators are involved and suggest action

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1540006748) — @PiotrZSL **[REGULAR]** — Single issue per operator lets message mention operators; "add parentheses to make precedence explicit"
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1545538751) — @PiotrZSL **[REGULAR]** — Suggested message: '%0' has higher precedence than '%1'; add parentheses to explicitly specify the order of operations

### Use "nested" rather than "chained" in naming and docs

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536836272) — @5chmidti **[REGULAR]** — chained sounds like statement after statement; nested better; "an initializer list"

### Don't use "The check"; docs are in check context

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003449414) — @PiotrZSL **[REGULAR]** — Avoid "The check", put empty line after first sentence
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949863050) — @PiotrZSL **[REGULAR]** — No need for "flexible and safer" in first sentence

### Don't append check name in diagnostic text

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2399110978) — @vbvictor **[REGULAR]** — Don't write "[portability-avoid-platform-specific-fundamental-types]" everywhere (AI loves to); long lines

### Diagnostic should offer concrete alternatives; wording like "type alias or fixed-width type"

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199499183) — @vbvictor **[REGULAR]** — Suggests wording: consider using 'char8_t' for text or 'std::byte' for bytes
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199499930) — @vbvictor **[REGULAR]** — Suggests wording: consider using a 'typedef' or fixed-width type instead
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2265267214) — @vbvictor **[REGULAR]** — Prefer "type alias" because `using` is also valid
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2300894252) — @vbvictor **[REGULAR]** — type alias or fixed-width type wording
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2202968555) — @5chmidti **[REGULAR]** — Remove "instead"
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2202981004) — @5chmidti **[REGULAR]** — Wording of standard-defined behavior sentence is off

### Diagnostic should state the real reason (performance), not tautology

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195895449) — @vbvictor **[REGULAR]** — "static to ensure static lifetime" repetitive; message should mention performance

### Don't repeat check name in expected diagnostics in tests

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2399267791) — @vbvictor **[REGULAR]** — CHECK-MESSAGES need not match whole string; strip to "warning: avoid"
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2399159369) — @jj-marr — Author surprised check name need not be included

### Keep diagnostics concise; do not use markdown ** or long text

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346163597) — @vbvictor **[REGULAR]** — Diagnostic too big; no `**`; suggested concise text
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346164919) — @vbvictor **[REGULAR]** — User reads docs if necessary; diagnostic concise
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2389741642) — @flowerhack — Author aware message is odd; precision would require moving code into check
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346179658) — @vbvictor **[REGULAR]** — Doc wording: fixed in one of two ways

### Don't dump big source expressions into the message; pipe range into diagnostic

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006640104) — @localspook **[REGULAR]** — Source expression may be big, spammy; stream source range so it is underlined

### Notes wording must be accurate and consistent in %0 substitutions

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006912351) — @localspook **[REGULAR]** — Are %0 substitutions in two notes intended the same?
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006943297) — @hnrklssn — Author: differ (B * vs B is subtype of A); unsure how to phrase without misleading
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3007015316) — @hnrklssn — Author simplified notes
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3024481360) — @localspook **[REGULAR]** — Neither phrasing ideal
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3024439641) — @localspook **[REGULAR]** — Avoid double space in %select

## 7. Fix-it safety and correctness


### Fix-its should use insertions rather than replacements to avoid conflicts with other checks

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517790425) — @PiotrZSL **[REGULAR]** — Use FixItHint::CreateInsertion; CreateReplacement fixes conflict with other checks

### Use shared fix-it utilities and rebase onto them

- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#pullrequestreview-1824388145) — @PiotrZSL **[REGULAR]** — Changed utils::fixit::needParens to areParensNeededForStatement

### Only document fixes if the check provides them

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1363987475) — @PiotrZSL **[REGULAR]** — Remove "Yes", check does not provide fixes
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434861634) — @PiotrZSL **[REGULAR]** — check does not provide fixes, remove "Yes"

### Preserve comments in fixes or document losing them

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545646877) — @sopyb — Author rewrote as vector of FixItHints to preserve comments
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545537651) — @PiotrZSL **[REGULAR]** — Comments do not need to be preserved

### Use multiple CreateInsertion/CreateRemoval instead of replacing whole range

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525316722) — @PiotrZSL **[REGULAR]** — Do not use CreateReplacement; use multiple CreateInsertion to reduce conflicts between checks
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1543999436) — @sopyb — Author remade with CreateInsertion, CreateReplacement, CreateRemoval
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1539983139) — @PiotrZSL **[REGULAR]** — Worry about conflicts between checks; use bunch of insertions/replacements
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545457047) — @5chmidti **[REGULAR]** — Restructure FixItHint creation so no string positions are needed

### Do not add redundant parentheses; fix-it target examples

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525160632) — @5chmidti **[REGULAR]** — Should not add parens around top-level binary operator
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1530901294) — @PiotrZSL **[REGULAR]** — Last () not needed; + and - same priority
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1530909374) — @PiotrZSL **[REGULAR]** — Target `int x = 1 + (2 * 3) - (4 / 5);`

### Template AST representation across compilers can break fix-it tests

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2215309176) — @ziqingluo-90 — Downstream compiler template AST differs slightly; CHECK-FIXES fails; fix-its missed
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2215358177) — @vbvictor **[REGULAR]** — Requests generated AST and fix-it behavior
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2215374626) — @vbvictor **[REGULAR]** — Different template AST representations seems odd
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2216021823) — @vbvictor **[REGULAR]** — Already fixed on trunk after PR 147793

### Fix-its must produce compilable code; verify on external projects

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3025377122) — @seanm — ITK fix-its not compiling; spacing issue
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3025411581) — @schenker — Fix-it inserted constexpr at wrong location in lambda param

### Handle multiple variables in one DeclStmt (types may differ) or give up on fix

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2323894438) — @HerrCai0907 **[REGULAR]** — int a, *v; different types; check all types same, otherwise give up fix hint
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2417990598) — @5chmidti **[REGULAR]** — Dropped support for multiple declarations, documented limitation
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3092394306) — @5chmidti **[REGULAR]** — Fixed multiple vars declared in one statement
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3387573363) — @5chmidti **[REGULAR]** — Dropped support for declarations of multiple variables in one statement

### Do not insert keyword at wrong location in conversion operators, lambda params, friend functions

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3109441579) — @seanm — operator constexpr bool wrong placement
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3065932095) — @schenker — friend operator fix-it breaks
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3028111217) — @seanm — Duplicate constexpr

### Provide configurable replacement strings for fix-its

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178064113) — @denzor200 **[REGULAR]** — (see options)
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180151863) — @EugeneZelenko **[REGULAR]** — Option default constexpr documentation
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180152632) — @EugeneZelenko **[REGULAR]** — Option static constexpr documentation
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2213942397) — @vbvictor **[REGULAR]** — Option storeOptions StaticConstexprString

### Decide whether to provide an autofix; ambiguity means no fix

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3033938729) — @vbvictor **[REGULAR]** — Chose no autofix because depends on context; user decides
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3034213726) — @jj-marr — Argues float/double fix is unambiguous (IEEE754)
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3037227118) — @carlosgalvezp **[REGULAR]** — Fine without autofix as first iteration; maybe mapping option
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3037299556) — @vbvictor **[REGULAR]** — Universal option: semicolon list of key-value type mappings
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3040356994) — @jj-marr — Author reply on configurable fixes
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188041635) — @jj-marr — Fix should change suffixes too

### Fix-its must not depend on host platform

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3373778409) — @vbvictor **[REGULAR]** — Different fixits per current platform unreliable
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3373746876) — @vbvictor **[REGULAR]** — Prefer unconditional mapping

### Fix-its that "work most of the time" should be fix-notes (--fix-notes), not default fix-its

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346198155) — @vbvictor **[REGULAR]** — If fix-it works most of the time it should be a fix-note applied only with --fix-notes
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#pullrequestreview-3203860237) — @nicovank **[REGULAR]** — Not a fan of fix-its often leading to invalid code; suggesting const when variable is modified always invalid
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2437525487) — @PiotrZSL **[REGULAR]** — Document that fix-notes can break compilation; mention --fix-notes
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2437559217) — @EugeneZelenko **[REGULAR]** — Should --fix-notes be spelled explicitly or just fix-its?

### Do not suggest a fix that contradicts the check's own premise (const when modified)

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#pullrequestreview-3203860237) — @nicovank **[REGULAR]** — Suggesting `const` when variable is modified always produces invalid code, incl. docs example
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335306007) — @nicovank **[REGULAR]** — Is moving copy better/more readable? Leaning no; problem for diagnostic suggestion
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2338046569) — @flowerhack — Author updated example to valid code
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2338177549) — @flowerhack — Author: copy-in-loop is Chromium footgun; moving copy inside makes behavior explicit

### Insert qualifiers instead of rewriting whole type (typedef-safe)

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346157713) — @vbvictor **[REGULAR]** — Typedef: append const in front and & in back, don't rewrite whole type

### No autofix when guideline offers two solutions

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985509166) — @unterumarmung **[REGULAR]** — Two possible solutions; clang-tidy cannot guess; users should think or suppress

### Fix-its must produce valid code; verify applied output (e.g. commas inside macro replacement)

- [PR #188474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/188474#issuecomment-4126382537) — @serge-sans-paille — Fix-it prints __VA_OPT__(,) but applies __VA_OPT__() eating the comma; asks if known issue
- [PR #188474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/188474#issuecomment-4126499410) — @serge-sans-paille — Same question repeated for reviewers

## 8. Macros, templates, system headers, implicit code


### Handle typedefs, templates, implicit casts, function calls in tests/matchers

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517792965) — @PiotrZSL **[REGULAR]** — Missing tests with function calls, strings, implicit casts, overloaded operators
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364241443) — @PiotrZSL **[REGULAR]** — Typedef/template pointers may be missed

### Template and variable-type edge cases: wrapped types, static/global, params, lambda capture

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434341886) — @PiotrZSL **[REGULAR]** — Test shared_ptr<Future>, static/global, params, lambda capture, template Future<T>, refs, pointers
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434868758) — @PiotrZSL **[REGULAR]** — Add test with C++17 structured bindings; maybe exclude them
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434869911) — @PiotrZSL **[REGULAR]** — Add test with unused exception variable

### Test macros with expanded expressions

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1544235406) — @PiotrZSL **[REGULAR]** — Tests with macros like max3, custom_max
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#issuecomment-2063629023) — @5chmidti **[REGULAR]** — Macro test cases show wrong diagnostics

### Template instances should not duplicate diagnostics

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1540007376) — @PiotrZSL **[REGULAR]** — Template instances create multiple warnings and overlapping fixes

### Test true-negatives for the check

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-1971715242) — @5chmidti **[REGULAR]** — Add tests for std::max(1,2); std::max({1,2,3}); std::max({1,2,3}, less_than)
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949878727) — @PiotrZSL **[REGULAR]** — Add tests with positive using typedefs

### Template AST and crashes: fix crash reports promptly

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#issuecomment-2107996325) — @VReichelt — Crash report #91982 in merged min/max check
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2215309176) — @ziqingluo-90 — Downstream template AST difference

### Platform-dependent system header typedefs (uint32_t) should not trigger

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199442321) — @vbvictor **[REGULAR]** — Don't worry about uint32_t; system headers suppressed
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199490713) — @jj-marr — Author questions alias triggering

### Test macros, typedef types, structured bindings and CTAD in tests

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346227746) — @vbvictor **[REGULAR]** — Add tests: typedef, Generic& G, macros, structured bindings
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335436773) — @flowerhack — Author added generics test
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335487190) — @zwuis **[REGULAR]** — CTAD discussion continues
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2389721074) — @flowerhack — Author added requested tests
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2379641969) — @vbvictor **[REGULAR]** — Add alignof((2)) test
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2379804536) — @localspook **[REGULAR]** — Add cxxNullPtrLiteralExpr test

### Generic lambdas and consteval-if tests

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2601029577) — @zwuis **[REGULAR]** — Add tests with generic lambdas
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#pullrequestreview-3555295104) — @zwuis **[REGULAR]** — Add tests with consteval if; for loops
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616552000) — @denzor200 **[REGULAR]** — Author will add C++20 generic lambda and C++14 auto lambda tests

### Add tests with templates, macros and multiple inheritance

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2857955693) — @vbvictor **[REGULAR]** — Add tests with templates, macro, multiple inheritance
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3979791907) — @CarvedCoder — Author added templates/macros/MI tests

### Template tests need -fno-delayed-template-parsing where relevant

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006622037) — @localspook **[REGULAR]** — RUN with -std=c++17-or-later and -fno-delayed-template-parsing

## 9. Tests


### Test mixed/edge variants: c-cast, reinterpret, const_cast, const void*, functional cast

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1363991069) — @PiotrZSL **[REGULAR]** — Add mixed tests with c-cast, reinterpret_cast, const_cast, const void*, functional cast
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364245831) — @PiotrZSL **[REGULAR]** — Why are those not detected? They should be pointed out
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364246173) — @PiotrZSL **[REGULAR]** — This also should be detected
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364246970) — @PiotrZSL **[REGULAR]** — Duplicate test

### Test cases for unusual language constructs and options

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434341886) — @PiotrZSL **[REGULAR]** — List of variants of variable declarations to test
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434868758) — @PiotrZSL **[REGULAR]** — Structured binding test
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434869911) — @PiotrZSL **[REGULAR]** — Exception variable test
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1435878821) — @PiotrZSL **[REGULAR]** — Test for ExcludeTypes

### Use -std=c++17-or-later style RUN lines

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1435878756) — @PiotrZSL **[REGULAR]** — use -std=c++17-or-later

### Add tests with mixed types and function calls

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525146322) — @5chmidti **[REGULAR]** — Add tests for mixed types
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517792965) — @PiotrZSL **[REGULAR]** — Missing tests with function calls, strings, implicit casts
- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#pullrequestreview-1826339063) — @5chmidti **[REGULAR]** — Only one issue found after reviewing tests

### Cover template parameter cases

- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#discussion_r1449219910) — @5chmidti **[REGULAR]** — NTTP test code provided
- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#discussion_r1453762423) — @PiotrZSL **[REGULAR]** — Tests exist at line 93

### Tests should demonstrate planned future cases via TODO/FIXME

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1313641275) — @Xazax-hun — Add TODOs for inheritance, anonymous members, unnamed structs, nested structs
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1320220437) — @Xazax-hun — FIXME comments are lightweight alternative to opening a bug

### New tests must show positive and negative expectations

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#issuecomment-1703683392) — @PiotrZSL **[REGULAR]** — Existing check yields same warnings on same code

### Add more negative tests, such as already parenthesized code

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1545539031) — @PiotrZSL **[REGULAR]** — Add negative tests: int d_negative = 1 + (2 * 3) - (4 / 5);
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#pullrequestreview-1986487014) — @PiotrZSL **[REGULAR]** — Run it on LLVM or other code base
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525146322) — @5chmidti **[REGULAR]** — Add tests for mixed types
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517792965) — @PiotrZSL **[REGULAR]** — (PR84481) tests for function calls, strings, implicit casts
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#pullrequestreview-1972012251) — @5chmidti **[REGULAR]** — Test file contains trailing whitespaces

### Tests and documentation files are mandatory with the check

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-1941562131) — @PiotrZSL **[REGULAR]** — Some comments, and check documentation file is not added
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-1941564040) — @PiotrZSL **[REGULAR]** — Tests are also missing
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-1956565036) — @5chmidti **[REGULAR]** — Add a few more tests (custom initializer_list, templates etc.)

### Test template/overload edge cases

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1539985166) — @PiotrZSL **[REGULAR]** — Add std::min(std::min(4, 5), std::max(2, utils::max(3, 1)));

### Add tests for lambdas and nested scopes

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1994084617) — @vbvictor **[REGULAR]** — PositiveLambda test added
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003555617) — @vbvictor **[REGULAR]** — PositiveNested test
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1986426286) — @vbvictor **[REGULAR]** — Negative test file for option false
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1990418760) — @HerrCai0907 **[REGULAR]** — Handle lambda correctly
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2006563032) — @vbvictor **[REGULAR]** — Test for earlier matcher bug

### Nice-to-have: run check on bigger project like LLVM

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-2015617672) — @PiotrZSL **[REGULAR]** — Would be nice to run on bigger project like llvm

### Use RUN lines with -std=c++11-or-later / c++23-or-later and option configs for variant test files

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188648944) — @vbvictor **[REGULAR]** — Suggests RUN line with -std=c++11-or-later and options config
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188649063) — @vbvictor **[REGULAR]** — -std=c++23-or-later for char8_t etc.
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188649156) — @vbvictor **[REGULAR]** — Another RUN config
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2187799801) — @jj-marr — Line too long needs clang-format off

### Minimized reproducers help; ask reporters for reduced cases

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3026627159) — @schenker — Reproducer provided with exact command
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3029074326) — @seanm — Cannot reduce VTK case

### Test macro/platform variants

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3029256833) — @seanm — #ifdef _WIN32 example

### Cover generic template tests: specialization, template classes, dependent variables

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195905022) — @vbvictor **[REGULAR]** — Add tests: template functions, consteval, template classes, type-dependent variables, multiple declarations
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195897397) — @vbvictor **[REGULAR]** — Write 2 RUN commands: default option and false

### Compare against tests of similar existing check

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199515956) — @vbvictor **[REGULAR]** — Look at replace-auto-ptr.cpp tests and cover cases you haven't; template specialization case

### Use -check-suffix and one file with multiple RUN lines rather than duplicate test files

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2408273412) — @vbvictor **[REGULAR]** — Three new files can go in one main file with multiple RUN commands
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2408396975) — @vbvictor **[REGULAR]** — Use -check-suffix
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2408344231) — @jj-marr — Author unsure about different CHECK-FIXES per file
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2265086738) — @jj-marr — Author: test was already covered but not checking warning; refactor surfaced it
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2265082570) — @jj-marr — Refactor made tests match actual type location

### Check that every test case actually produces CHECK lines you intended

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2265086738) — @jj-marr — Author did not read own test case closely enough

### Multiple RUN lines for std ranges: c++98-or-later and c++17-or-later

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2389385745) — @vbvictor **[REGULAR]** — 2 RUN commands for different standards; --std=c++98..c++14 and c++17-or-later
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2389737808) — @flowerhack — Author confused: multiple RUN designed for different options
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2389738464) — @flowerhack — OK to resolve?

### Simulated std headers in tests: only include what is needed

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2338043901) — @flowerhack — sim_vector depends on sim_initializer_list; included minimal headers
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335296145) — @nicovank **[REGULAR]** — Leftover from previous code
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335297277) — @nicovank **[REGULAR]** — End of sentence missing

### Edge test cases from reviewers

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2437521373) — @PiotrZSL **[REGULAR]** — Missing auto&& and const auto tests

### Add tests for generic lambdas, range-for, consteval if

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2601029577) — @zwuis **[REGULAR]** — Add tests with generic lambdas
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#pullrequestreview-3555295104) — @zwuis **[REGULAR]** — Add tests with consteval if and ranged for
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616552000) — @denzor200 **[REGULAR]** — Author adds tests

### Add tests with templates, macros and multiple inheritance

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2857955693) — @vbvictor **[REGULAR]** — Add tests with templates, macro, multiple inheritance
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3979791907) — @CarvedCoder — Tests added as requested

### Tests: keep test annotation style consistent

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2864885950) — @EugeneZelenko **[REGULAR]** — All cases in this section OK; suggestion

### Template tests need -fno-delayed-template-parsing where relevant

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006622037) — @localspook **[REGULAR]** — RUN line suggestion

### Test the unqualified and CRTP/multiple inheritance cases

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3010923320) — @vbvictor **[REGULAR]** — Add tests with plain cast<>, dyn_cast<> without llvm::
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3010973577) — @vbvictor **[REGULAR]** — Add struct C : B, A& a = cast<C>(a_in), CRTP, multiple inheritance
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3013796838) — @hnrklssn — Left reference case out of scope but test present
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3010943566) — @vbvictor **[REGULAR]** — Omit negative cases

## 10. Documentation (.rst, examples, options docs, list.rst, alias docs, sphinx warnings)


### Documentation first sentence must match release notes; start with "Detects"

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1313654419) — @EugeneZelenko **[REGULAR]** — Synchronize first statement with Release Notes
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434184989) — @EugeneZelenko **[REGULAR]** — Make this statement same as in Release Notes
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364131786) — @PiotrZSL **[REGULAR]** — Suggest first sentence "Detects unsafe or redundant two-step casting operations involving void*"
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364243180) — @PiotrZSL **[REGULAR]** — Do not start with "A check", just "Detects"
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1317875604) — @EugeneZelenko **[REGULAR]** — One sentence is enough

### Explain rationale in docs and add 1-2 examples

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364140941) — @PiotrZSL **[REGULAR]** — Rationale text about void* two-step conversions: obscure code, bypass alignment warnings, UB with multiple inheritance
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364141730) — @PiotrZSL **[REGULAR]** — Add also 1-2 examples
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434861253) — @PiotrZSL **[REGULAR]** — Add straightforward example with std::mutex; document ignored types; show how to catch all non-trivial

### Show "fixed" code alongside problem code in docs

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1320277975) — @carlosgalvezp **[REGULAR]** — Good to show what fixed code would look like

### Docs markup: backticks for code, double back-ticks for literals/option values, bullet lists

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434184445) — @EugeneZelenko **[REGULAR]** — Highlight -Wunused-variable with single back-ticks
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434187183) — @EugeneZelenko **[REGULAR]** — Highlight future2 with double back-ticks
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434568741) — @EugeneZelenko **[REGULAR]** — Use single back-ticks for option names and values
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364243422) — @PiotrZSL **[REGULAR]** — Wrap void* into double backticks
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364243992) — @PiotrZSL **[REGULAR]** — Consider bullet points
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364249181) — @PiotrZSL **[REGULAR]** — Add new line after code-block

### Do not document compiler builtins like __builtin_bit_cast in examples

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1364242863) — @PiotrZSL **[REGULAR]** — Don't put __builtin_bit_cast into example

### Document ignored types and configuration

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434861253) — @PiotrZSL **[REGULAR]** — Point in docs which variables are ignored

### Link relevant coding guideline from check docs

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1313654769) — @EugeneZelenko **[REGULAR]** — Add link to relevant Coding Guidelines

### Document rationale for the check (why parentheses clarify)

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1530924668) — @PiotrZSL **[REGULAR]** — Consider longer description, e.g. rationale text

### Fix typos in docs and messages

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1530909548) — @PiotrZSL **[REGULAR]** — parantheses -> parentheses; mising -> missing
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1536810107) — @5chmidti **[REGULAR]** — clarifiy -> clarifies
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1539149089) — @5chmidti **[REGULAR]** — Only second 'clarify' should be 'clarifies'

### Synchronize docs, release notes and header comment sentence

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525217146) — @5chmidti **[REGULAR]** — Synchronize sentence with release notes and header comment
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1530904247) — @PiotrZSL **[REGULAR]** — Suggested summary sentence

### Keep class description in header short

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1527588192) — @PiotrZSL **[REGULAR]** — No need to keep class description so big
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1545538243) — @PiotrZSL **[REGULAR]** — Add empty line after "priorities."
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536836272) — @5chmidti **[REGULAR]** — "an initializer list" in docs and release notes

### Docs: code-block, tidy examples, explicit headings

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949854256) — @PiotrZSL **[REGULAR]** — `.. code-block:: c++`
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949854807) — @PiotrZSL **[REGULAR]** — std::mutex M;
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949863746) — @PiotrZSL **[REGULAR]** — Release note format `:doc:` entry
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003449414) — @PiotrZSL **[REGULAR]** — Avoid "The check" in docs

### Build docs locally (Sphinx; ninja docs-clang-tools-html) and verify rendering

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138645297) — @vbvictor **[REGULAR]** — Code blocks must start with new line; did you run ninja docs-clang-tools-html?
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138660975) — @ConcreteCactus — Author's ninja can't find target docs-clang-tools-html
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138673105) — @vbvictor **[REGULAR]** — Need Sphinx installed; test docs look correct; Contributing guide link
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138685383) — @vbvictor **[REGULAR]** — Read full guide; fix clang-format and clang-tidy issues; no CI for clang-tidy so run locally
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138714091) — @ConcreteCactus — Author will test docs and formatting and run clang-tidy
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138642168) — @vbvictor **[REGULAR]** — Code block works inside option directive; example avoid-do-while

### Use `.. code-block:: c++` for C++ examples

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119146679) — @vbvictor **[REGULAR]** — use .. code-block:: c++
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119146791) — @vbvictor **[REGULAR]** — ditto
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119146879) — @vbvictor **[REGULAR]** — ditto
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119146961) — @vbvictor **[REGULAR]** — ditto
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138632211) — @ConcreteCactus — Author added code-block outside option
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119238876) — @EugeneZelenko **[REGULAR]** — Doc suggestion
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119239319) — @EugeneZelenko **[REGULAR]** — Doc suggestion
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119239572) — @EugeneZelenko **[REGULAR]** — Doc suggestion
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119240107) — @EugeneZelenko **[REGULAR]** — Doc suggestion

### Do not put long explanations in header/source; put in docs

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2021456428) — @PiotrZSL **[REGULAR]** — This should be in documentation file, not here
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2062417281) — @ConcreteCactus — Author moved comment to doc

### Use compiler flag terminology in check description

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119140396) — @vbvictor **[REGULAR]** — "conflicting" not meaningful; use "unsequenced" as in compiler flag

### Synchronize first sentence with release notes

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119240762) — @EugeneZelenko **[REGULAR]** — Synchronize first statement with Release Notes
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178105570) — @vbvictor **[REGULAR]** — Also sync with first sentence in docs

### Provide a test for downstream compilers

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2217135350) — @ziqingluo-90 — Downstream compiler represents initializer as ParenListExpr (different from upstream) causing test diff

### Alias docs entries for CERT in docs

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2119137007) — @vbvictor **[REGULAR]** — Alias docs like cert/con54-cpp.rst

### State limitations in docs (e.g. multiple declarations unsupported)

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2417990598) — @5chmidti **[REGULAR]** — Noted limitation in docs

### Document why check needs to exist vs similar (google-runtime-int)

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#pullrequestreview-2987975504) — @5chmidti **[REGULAR]** — Have you looked at google-runtime-int?
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3037164772) — @jj-marr — Author: google-runtime-int coupled to Google guidelines, not as strict
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3037249380) — @5chmidti **[REGULAR]** — Reviewer follow-up on google-runtime-int overlap

### Split large documentation sentences, `Finds ... ` summary line pattern

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199230100) — @EugeneZelenko **[REGULAR]** — Finds fundamental types ... suggestion
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199230294) — @EugeneZelenko **[REGULAR]** — Same
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188299728) — @EugeneZelenko **[REGULAR]** — Doc wording suggestion
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180149572) — @EugeneZelenko **[REGULAR]** — Finds functions and variables that can be declared constexpr
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2418023495) — @EugeneZelenko **[REGULAR]** — Finds functions ... ``constexpr``
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2418024366) — @EugeneZelenko **[REGULAR]** — Doc wording for static concatenation

### Remove redundant text in header/class comment

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2184664269) — @vbvictor **[REGULAR]** — Redundant; place only first doc sentence

### Synchronize doc/RN first sentence

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2187774916) — @EugeneZelenko **[REGULAR]** — Synchronize with Release Notes

### Header comment link to docs URL

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2418022971) — @EugeneZelenko **[REGULAR]** — Use docs URL in header comment

### Option docs: avoid excessive code-block examples in options

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2286296911) — @vbvictor **[REGULAR]** — code-block examples in options are excessive; descriptions suffice
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2286285474) — @vbvictor **[REGULAR]** — Doc too big; remove to focus
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2286286593) — @vbvictor **[REGULAR]** — Same as other part
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2286279116) — @vbvictor **[REGULAR]** — Remove duplication
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2356978831) — @jj-marr — Author trimmed docs
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2356959786) — @EugeneZelenko **[REGULAR]** — Statement repeats previous one

### Docs follow other checks style; no "the check" or check name; 80 col

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195856456) — @vbvictor **[REGULAR]** — 80-char limit, don't use "the check" or its name; look at use-scoped-lock docs

### Docs: newline between text and code-block

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195872642) — @vbvictor **[REGULAR]** — newline between text and code-block
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195856817) — @vbvictor **[REGULAR]** — add newline
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195872916) — @vbvictor **[REGULAR]** — Wording for code example intro

### Docs: highlight types with double backticks; sync with release notes

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2265097197) — @EugeneZelenko **[REGULAR]** — highlight types with double back-ticks
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2265097309) — @EugeneZelenko **[REGULAR]** — synchronize with Release Notes
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2327517778) — @EugeneZelenko **[REGULAR]** — synchronize with statement in Release Notes
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2327516513) — @EugeneZelenko **[REGULAR]** — One sentence is enough
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2327518945) — @EugeneZelenko **[REGULAR]** — doc wording
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2327520415) — @EugeneZelenko **[REGULAR]** — doc wording
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195857449) — @vbvictor **[REGULAR]** — Add description same as first sentence of docs
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2195858160) — @vbvictor **[REGULAR]** — Description as first doc sentence
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2250335335) — @EugeneZelenko **[REGULAR]** — :option: role
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199507931) — @vbvictor **[REGULAR]** — Description same as ReleaseNotes

### Alias docs: "The `X` check is an alias, please see" + References section

- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2367251104) — @vbvictor **[REGULAR]** — Alias page wording
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2367252320) — @vbvictor **[REGULAR]** — Add References heading
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2366407513) — @vbvictor **[REGULAR]** — Keep CERT link in both docs
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2365269766) — @zeyi2 **[REGULAR]** — Fix broken external CERT link

### Docs should say what to use instead of the flagged construct

- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2367260615) — @vbvictor **[REGULAR]** — Give a small sentence on what should be used instead
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2367257242) — @vbvictor **[REGULAR]** — Flags setjmp/longjmp in C++ code; exceptions should be used instead
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2367604908) — @vbvictor **[REGULAR]** — One more sentence left: use throw/catch
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#pullrequestreview-3251363466) — @vbvictor **[REGULAR]** — LGTM, only docs should be improved
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2367496915) — @zeyi2 **[REGULAR]** — Docs updated
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2365631949) — @EugeneZelenko **[REGULAR]** — Doc wording: Flags all call expressions involving setjmp() and longjmp()
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2365644256) — @zeyi2 **[REGULAR]** — Updated doc wording
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2367754286) — @zeyi2 **[REGULAR]** — Everything ok now

### Parentheses/semantics phrasing in docs

- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2379645777) — @vbvictor **[REGULAR]** — Wording: removing parentheses will not affect semantics
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2379649561) — @vbvictor **[REGULAR]** — semantics plural?
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2379830599) — @localspook **[REGULAR]** — When modifying code, one often forgets to remove parentheses
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2369422868) — @localspook **[REGULAR]** — New style URL

### Options section heading style

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2383721043) — @EugeneZelenko **[REGULAR]** — Options heading with .. option::
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2383720204) — @EugeneZelenko **[REGULAR]** — Add description for WarnOnlyOnAutoCopies
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2383719710) — @EugeneZelenko **[REGULAR]** — Sync with release notes
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2383719745) — @EugeneZelenko **[REGULAR]** — URL comment
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2337840857) — @EugeneZelenko **[REGULAR]** — Doc wording suggestion
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2337903103) — @flowerhack — Newline added
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2338036913) — @flowerhack — Reworded docs

### Generated-file hygiene: fix scripts that produce leading newline

- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2365632599) — @EugeneZelenko **[REGULAR]** — Is code generated by Python script? fix leading newline in script
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2365632674) — @EugeneZelenko **[REGULAR]** — Remove leading newline
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#discussion_r2366540994) — @HerrCai0907 **[REGULAR]** — Script fix in #160019

### Description of option and default order

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2327520752) — @EugeneZelenko **[REGULAR]** — Default value

### Docs for CERT-corresponding checks must say which CERT rule they correspond to

- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2507014186) — @zeyi2 **[REGULAR]** — Add lines telling reader which CERT standard rule check corresponds to
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2507014442) — @zeyi2 **[REGULAR]** — Same with link to MSC51-CPP rule
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506942464) — @zeyi2 **[REGULAR]** — References section at end of file
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506945622) — @zeyi2 **[REGULAR]** — Add what CERT Standard it corresponds to
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2507717937) — @vbvictor **[REGULAR]** — This check corresponds to CERT C++ Coding Standard rules
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506941315) — @zeyi2 **[REGULAR]** — Should be "Flags all ..."
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506945952) — @zeyi2 **[REGULAR]** — Same for this

### Docs: run doc8 lint; lines under 80 chars

- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3690082431) — @zeyi2 **[REGULAR]** — doc8 errors: D001 line too long; D005 no newline at end of file
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3691093285) — @zeyi2 **[REGULAR]** — Documentation lines must be under 80 characters
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3690160586) — @vbvictor **[REGULAR]** — Explains doc8 error for line 8 exactly 80 chars
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3690168116) — @zeyi2 **[REGULAR]** — Plans to remove allow-long-titles option
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3691091526) — @ThanSin02426 — Author asks about code lint error
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#discussion_r2385818478) — @EugeneZelenko **[REGULAR]** — Follow 80 characters limit
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2645622304) — @zeyi2 **[REGULAR]** — Add new line at EOF
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2646020772) — @EugeneZelenko **[REGULAR]** — Add newline back

### Docs: statement specificity

- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#discussion_r2385814495) — @EugeneZelenko **[REGULAR]** — Statement should be more specific; same in docs
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#discussion_r2385816640) — @EugeneZelenko **[REGULAR]** — From C23 same pointer binds only to functions with no parameters
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#discussion_r2385821861) — @EugeneZelenko **[REGULAR]** — Does it really relate to check?
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#discussion_r2385855285) — @isuckatcs — Author used outdated add_new_check.py

### Doc wording: Finds ... / When true ... Default last

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2600513783) — @EugeneZelenko **[REGULAR]** — Finds variable declarations before if/switch
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2600515183) — @EugeneZelenko **[REGULAR]** — Sync with release notes
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2600515942) — @EugeneZelenko **[REGULAR]** — When `true`, the check will not suggest
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2600517233) — @EugeneZelenko **[REGULAR]** — Put default in last statement
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2600518039) — @EugeneZelenko **[REGULAR]** — With option set to true
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2600518676) — @EugeneZelenko **[REGULAR]** — Add newline
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2600519669) — @EugeneZelenko **[REGULAR]** — Excessive newline
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616547983) — @denzor200 **[REGULAR]** — Author will sync statement with release notes
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2646640929) — @zeyi2 **[REGULAR]** — n/a

### Document undefined behavior caused by the pattern in the check docs

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3973294279) — @zwuis **[REGULAR]** — Undefined behaviour mentioned in issue; add to docs

### Docs: don't repeat labels like "safe:" unnecessarily; one sentence is enough

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2855890338) — @EugeneZelenko **[REGULAR]** — One sentence is enough
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2855893344) — @EugeneZelenko **[REGULAR]** — Is it necessary to repeat `safe:`?

### Docs: use ASCII hyphen not em dash

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2867145209) — @zeyi2 **[REGULAR]** — Use ascii - instead of Unicode em-dash
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2867143401) — @zeyi2 **[REGULAR]** — Check doesn't provide fix-its, list entry without fix mark
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#discussion_r2856471013) — @CarvedCoder — Author forgot to remove leftover

### Aliases in docs: meta refresh + alias sentence

- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2858921867) — @zeyi2 **[REGULAR]** — Add `.. meta:: :http-equiv=refresh` to alias docs; add_new_check.py relies on it
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2858932884) — @zeyi2 **[REGULAR]** — Do not remove original docs; add alias sentence
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2646816864) — @vbvictor **[REGULAR]** — The `google-build-namespaces` check is an alias, please see
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2650283701) — @zeyi2 **[REGULAR]** — Use :doc: with ../misc/ path
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2650284446) — @zeyi2 **[REGULAR]** — Same
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2650284657) — @zeyi2 **[REGULAR]** — Same
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2650300209) — @zeyi2 **[REGULAR]** — Try rst :doc: form
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2646818072) — @vbvictor **[REGULAR]** — Does it support fixes? list.rst alias entry
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2646818687) — @vbvictor **[REGULAR]** — Remove google from name
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2646818823) — @vbvictor **[REGULAR]** — Was previous file removed?
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2653071810) — @vbvictor **[REGULAR]** — Add misc module here
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2862196831) — @IamYJLee — Kept original documentation and updated

### Explain rationale (why bad) with a reference to the rule being enforced

- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2860782809) — @vbvictor **[REGULAR]** — Describe why not having std::exception base class is bad; rule 15.1 rationale
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2862258755) — @IamYJLee — Author proposes doc text on std::exception inheritance

### Docs: fill up to 80 characters

- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2825069445) — @EugeneZelenko **[REGULAR]** — Fill up to 80 characters
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2867627381) — @EugeneZelenko **[REGULAR]** — Use as much of 80 characters as possible

### Diagnostic/docs first statements must match

- [PR #188474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/188474#discussion_r2988539658) — @EugeneZelenko **[REGULAR]** — Make text same as first statement in documentation

### Rewrite doc statement to say why the construct is problematic

- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#discussion_r2891138907) — @vbvictor **[REGULAR]** — Doc suggestion: inline assembly ties to specific CPU architecture and syntax; non-portable
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2891114209) — @vbvictor **[REGULAR]** — Too generic; explain catching all exceptions via single catch and what() access
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2891077082) — @vbvictor **[REGULAR]** — Not what this check is about; throw-keyword-missing covers it
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2915304988) — @IamYJLee — Author addressed
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2891072154) — @vbvictor **[REGULAR]** — Please use lines up to 80 chars
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#pullrequestreview-3880352655) — @zeyi2 **[REGULAR]** — LGTM; add more detailed description to new docs; wait for other reviewers

### Alias doc wording

- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#discussion_r3007483249) — @localspook **[REGULAR]** — The `performance-faster-string-find` check is an alias, please see

### List all supported functions in docs

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3026078753) — @zeyi2 **[REGULAR]** — Add full list of supported functions at end of docs

### Synchronize with first statement in docs

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3010334731) — @EugeneZelenko **[REGULAR]** — Synchronize with first statement in documentation
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3010337840) — @EugeneZelenko **[REGULAR]** — Remove line

### Synchronize first statement; omit "This check"

- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#discussion_r3493884176) — @EugeneZelenko **[REGULAR]** — Sync first statement; "This check" usually omitted
- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#discussion_r3496907032) — @Harald-R — Author aligned statements

## 11. Release notes


### Release notes entry is a single statement synchronized with docs

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434568166) — @EugeneZelenko **[REGULAR]** — Release Notes should contain single statement
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1313654419) — @EugeneZelenko **[REGULAR]** — Synchronize first statement with Release Notes
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434184989) — @EugeneZelenko **[REGULAR]** — Make statement same as in Release Notes
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1320276983) — @carlosgalvezp **[REGULAR]** — Refer to checks as in Release Notes with links

### Check list ordering in release notes

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1545538180) — @PiotrZSL **[REGULAR]** — Put this before readability-use-std-min-max
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536836272) — @5chmidti **[REGULAR]** — Fix wording in release notes too

### Release notes list is alphabetical; check sort order

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2154627030) — @EugeneZelenko **[REGULAR]** — Should be before portability-avoid-pragma-once
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1545538180) — @PiotrZSL **[REGULAR]** — Put before readability-use-std-min-max

### Release notes entry format

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949863746) — @PiotrZSL **[REGULAR]** — Format: - New :doc:`modernize-use-scoped-lock

### New checks go in "New checks" section, sorted

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178087176) — @vbvictor **[REGULAR]** — Should be placed under "New checks" section
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178036824) — @vbvictor **[REGULAR]** — Please fix ordering

### Documentation/release notes are required

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#pullrequestreview-2730014418) — @PiotrZSL **[REGULAR]** — Missing documentation/release notes

### Release notes entry required

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#pullrequestreview-2987546295) — @EugeneZelenko **[REGULAR]** — Please add Release Notes entry
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180148948) — @EugeneZelenko **[REGULAR]** — Suggested entry with :doc: link

### Rebase after release branch cuts clear release notes

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3092417992) — @EugeneZelenko **[REGULAR]** — Rebase from main; Release Notes were cleared after 21 branch
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2226235328) — @EugeneZelenko **[REGULAR]** — Please rebase from main

### Release notes description same as docs first sentence

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199507931) — @vbvictor **[REGULAR]** — This description should be the same as in ReleaseNotes

### Keep release notes alphabetical and dedupe after rebase

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2389745522) — @EugeneZelenko **[REGULAR]** — Keep alphabetical order by check name in this section
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2389978909) — @flowerhack — Author alphabetized
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2391307734) — @EugeneZelenko **[REGULAR]** — Duplicated entry; incorrect merge/rebase?
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2392769233) — @flowerhack — Bad rebase; fixed
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2392853857) — @EugeneZelenko **[REGULAR]** — Please add newline

### Release notes: alphabetical position among check names

- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#discussion_r2385812707) — @EugeneZelenko **[REGULAR]** — Keep alphabetical order by check name
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2646021543) — @EugeneZelenko **[REGULAR]** — Should be before google-readability-casting
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2507720236) — @vbvictor **[REGULAR]** — Doc link entry bugprone-random-generator-seed; has no fixes

### Release notes: new checks vs renamed/aliased entries

- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506958535) — @zeyi2 **[REGULAR]** — Document in ReleaseNotes under New check aliases
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2645617014) — @zeyi2 **[REGULAR]** — Use "New check aliases" section

### Release notes: alias renames go under "New check aliases"

- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#pullrequestreview-3880077621) — @zeyi2 **[REGULAR]** — Add ReleaseNotes entry under `New check aliases`
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2876203996) — @zeyi2 **[REGULAR]** — Follow past-release style: "Renamed :doc:`hicpp-...` to ..."
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2876390698) — @IamYJLee — Author: line triggers doc8 D001 line too long
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2876441367) — @zeyi2 **[REGULAR]** — Keep as is
- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#discussion_r2891141814) — @vbvictor **[REGULAR]** — Should be under "New check aliases", not here
- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#pullrequestreview-3873270400) — @localspook **[REGULAR]** — A release note should be added
- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#discussion_r2874602678) — @localspook **[REGULAR]** — Renamed entry text; old name kept as alias
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#issuecomment-3988633246) — @IamYJLee — Author added entry
- [PR #184030 (merged)](https://github.com/llvm/llvm-project/pull/184030#discussion_r2891532398) — @akparmar004 — Author checks

## 12. LLVM coding standards, clang-format, comments, naming, auto, includes


### Do not include iostream or use `using namespace std`; use llvm::errs()

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525138737) — @5chmidti **[REGULAR]** — Do not include iostream / using namespace std; use llvm::errs() for dev prints

### Remove unused includes

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525136264) — @5chmidti **[REGULAR]** — ASTUtils.h is an unused include
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525136607) — @5chmidti **[REGULAR]** — Preprocessor.h is an unused include

### Newline at end of file

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525151634) — @5chmidti **[REGULAR]** — Missing newline at the end of the file

### Keep within 80 columns

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1435178152) — @EugeneZelenko **[REGULAR]** — Please follow 80-characters limit

### Const-correctness and simple locals

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525152456) — @5chmidti **[REGULAR]** — const SourceRange Range
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517860312) — @EugeneZelenko **[REGULAR]** — const std::string&?
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517861421) — @EugeneZelenko **[REGULAR]** — Redundant initialization

### Separate logical blocks with newlines

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1517859080) — @EugeneZelenko **[REGULAR]** — Please separate with newline

### Do not use needless aliases or braces

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1363980535) — @PiotrZSL **[REGULAR]** — Used only once, no need for alias
- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#discussion_r1434337092) — @PiotrZSL **[REGULAR]** — No need for extra {}
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1363981164) — @PiotrZSL **[REGULAR]** — Better use const auto TT = *Result.Nodes.getNodeAs<QualType>
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1363981947) — @PiotrZSL **[REGULAR]** — << ST works, no getAsString needed
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1363982179) — @PiotrZSL **[REGULAR]** — Warning is default severity, omit it
- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#discussion_r1363979106) — @PiotrZSL **[REGULAR]** — void * -> 'void*' formatting
- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#discussion_r1454373111) — @5chmidti **[REGULAR]** — Unneeded newline

### Remove leftover FIXME from check template

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525241136) — @5chmidti **[REGULAR]** — Left-over FIXME from the check template

### Omit redundant clang:: qualifier inside namespace clang

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#pullrequestreview-1937141693) — @5chmidti **[REGULAR]** — Omit clang:: (e.g. SourceLocation) already inside clang namespace

### const auto, not auto const

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1536810439) — @5chmidti **[REGULAR]** — `auto const` -> `const auto`

### Remove unused variables/params

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1536253693) — @5chmidti **[REGULAR]** — range and EndLoc unused
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1536810507) — @5chmidti **[REGULAR]** — NeedToDiagnose unused

### const-correctness

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1525225020) — @5chmidti **[REGULAR]** — LO can be declared const&
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536831141) — @5chmidti **[REGULAR]** — const QualType ArgType
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536835955) — @5chmidti **[REGULAR]** — const FindArgsResult InnerResult
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545462762) — @5chmidti **[REGULAR]** — const auto *
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545462990) — @5chmidti **[REGULAR]** — const FindArgsResult
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536830950) — @5chmidti **[REGULAR]** — Pass Result by reference, it contains a vector

### Do not return by const value

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545457155) — @5chmidti **[REGULAR]** — Don't return values by const

### No braces for single-statement ifs

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1527587993) — @PiotrZSL **[REGULAR]** — no need for extra {} for single statement ifs
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-1970004222) — @5chmidti **[REGULAR]** — If-statements with single-statement branches should not have braces

### Helper functions go in anonymous namespace / static; no forward decls

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545535743) — @PiotrZSL **[REGULAR]** — No forward declarations; move functions to beginning
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545535757) — @PiotrZSL **[REGULAR]** — Put into anonymous namespace to avoid ODR issues
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536836963) — @5chmidti **[REGULAR]** — Define helpers in cpp as static, not as check members

### Use auto when type on RHS

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536827008) — @5chmidti **[REGULAR]** — Use auto if type already on RHS
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536831966) — @5chmidti **[REGULAR]** — Name comparison against min/max unnecessary
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545462009) — @5chmidti **[REGULAR]** — Add `The` to start of sentence

### Nits on comment placement and trailing whitespace

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546600977) — @5chmidti **[REGULAR]** — Move comment inside else branch
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1536839532) — @5chmidti **[REGULAR]** — Missing newline
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#discussion_r1546780334) — @5chmidti **[REGULAR]** — Stream directly into diagnostic and remove Diag variable
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546601205) — @5chmidti **[REGULAR]** — Use append(...)
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1545750277) — @PiotrZSL **[REGULAR]** — Create local variable for LangOpts
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1531901769) — @sopyb — (author) resolved

### Add short comments for fix-its

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#pullrequestreview-1970349926) — @PiotrZSL **[REGULAR]** — Add 1-line comments where fixes are created

### Use static functions and anonymous namespace per LLVM standard

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r2003408808) — @PiotrZSL **[REGULAR]** — Use static for functions, anonymous namespace for matchers per LLVM coding standard

### Use auto only when type is obvious

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949367817) — @EugeneZelenko **[REGULAR]** — Do not use auto unless type stated in same statement or iterator
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546623692) — @5chmidti **[REGULAR]** — Spell out types not mentioned on RHS

### Wrap lines at 80 columns

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575262642) — @PiotrZSL **[REGULAR]** — wrap all lines on 80 column

### Use 2-space indentation in docs/options

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1576928729) — @PiotrZSL **[REGULAR]** — use 2 spaces instead of 3 for block indent
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1576929951) — @PiotrZSL **[REGULAR]** — same indent, 2 spaces for options
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1575605434) — @PiotrZSL **[REGULAR]** — add 2 spaces at beginning

### Single-statement bodies have no braces; use meaningful function names (not emitDiag)

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#pullrequestreview-2689282520) — @HerrCai0907 **[REGULAR]** — LGTM with nits: remove braces for single statement; prefer different function name than emitDiag
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546738499) — @5chmidti **[REGULAR]** — Single statement for-loop no braces
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546738979) — @5chmidti **[REGULAR]** — Single statement if no braces
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#discussion_r1949869460) — @PiotrZSL **[REGULAR]** — Remove unnecessary {}
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1546986702) — @sopyb — Author: code style can be left for clang-format

### Follow LLVM coding guidelines before asking for a major review; run clang-format and clang-tidy locally

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#pullrequestreview-2885617451) — @vbvictor **[REGULAR]** — Mostly docs comments; large hard-to-review code; follow LLVM coding guidelines before major review
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#discussion_r2138685383) — @vbvictor **[REGULAR]** — Fix clang-format and clang-tidy issues locally

### Include as little as possible; avoid redundant includes

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2213903866) — @vbvictor **[REGULAR]** — Do we need all headers? DeclBase.h part of Decl.h; include as little as possible
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2323883699) — @HerrCai0907 **[REGULAR]** — Counterpoint: clangd adds headers automatically; effort to avoid
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2184665975) — @vbvictor **[REGULAR]** — Probably unused include

### Place reusable helpers in shared utils only if general

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2213926420) — @vbvictor **[REGULAR]** — Could place function in ASTUtils.cpp or TypeUtils.cpp
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2213933369) — @vbvictor **[REGULAR]** — These two also in TypeUtils.cpp
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2418002602) — @5chmidti **[REGULAR]** — Too opinionated for utils; left in check

### Do not use auto when type isn't spelled; use const auto *Method = dyn_cast

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180136407) — @EugeneZelenko **[REGULAR]** — auto should not be used - type not spelled
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180139929) — @EugeneZelenko **[REGULAR]** — auto should not be used
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180138418) — @EugeneZelenko **[REGULAR]** — const auto *Method = llvm::dyn_cast<CXXMethodDecl>
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180142583) — @EugeneZelenko **[REGULAR]** — Type, please
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180144854) — @EugeneZelenko **[REGULAR]** — Type, please; same below
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180141597) — @EugeneZelenko **[REGULAR]** — dyn_cast suggestion
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2180143832) — @EugeneZelenko **[REGULAR]** — dyn_cast suggestion

### Header banner comment line formatting

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2418021335) — @EugeneZelenko **[REGULAR]** — Banner comment exactly 80 chars
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2418022053) — @EugeneZelenko **[REGULAR]** — Banner comment
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188298333) — @EugeneZelenko **[REGULAR]** — File header comment formatting

### Merge lines / formatting

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2184661039) — @vbvictor **[REGULAR]** — Format as one-line
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2185567601) — @EugeneZelenko **[REGULAR]** — Merge with previous line
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2185569872) — @EugeneZelenko **[REGULAR]** — Merge with previous line
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2185568841) — @EugeneZelenko **[REGULAR]** — Next conditional does same?
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2185572998) — @EugeneZelenko **[REGULAR]** — 80 characters limit
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188291215) — @EugeneZelenko **[REGULAR]** — const std::string Replacement
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188298580) — @EugeneZelenko **[REGULAR]** — Remove line

### Remove comments that restate the code

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#pullrequestreview-2985982696) — @vbvictor **[REGULAR]** — Remove unnecessary comments that tell same as code, mostly in registerMatchers
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3043346015) — @jj-marr — Author: unnecessary comments because 98% coded with AI

### Enable linters like misc-const-correctness for checker dir

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188673509) — @vbvictor **[REGULAR]** — Plans RFC for stricter clang-tidy config for checkers dir
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2188665191) — @jj-marr — Author used to linters flagging missed const

### Check lambdas/`const` removal correctness

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3064089259) — @5chmidti **[REGULAR]** — Const removal from lambda param bug remains

### Use the new file header style (no Emacs tags); header comment URL

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2286312306) — @EugeneZelenko **[REGULAR]** — New banner style; Emacs tags no longer needed (#153942)
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2286312884) — @EugeneZelenko **[REGULAR]** — Banner
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2356950889) — @localspook **[REGULAR]** — We've switched to new file header style
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2356953494) — @localspook **[REGULAR]** — Ditto
- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#discussion_r2369463132) — @localspook **[REGULAR]** — Also new style for URL doc comment
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2384378542) — @EugeneZelenko **[REGULAR]** — URL comment suggestion
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2250213218) — @jj-marr — Author forgot refactor

### Use camelCase names per LLVM

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2326369640) — @zwuis **[REGULAR]** — Use camel case per Coding Standards

### Do not exceed 200+ character lines; split lines

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199511499) — @vbvictor **[REGULAR]** — Split line to avoid 200+ char lines

### Place functions outside anonymous namespace

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2199502451) — @vbvictor **[REGULAR]** — Place function outside of anon-namespace
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#discussion_r2178039653) — @vbvictor **[REGULAR]** — Same advice

### Follow clang-format; use clangd+clang-format automatic formatting

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#pullrequestreview-3002883822) — @vbvictor **[REGULAR]** — Correct formatting; use clangd + clang-format per LLVM style

### const types

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2301118780) — @EugeneZelenko **[REGULAR]** — const SourceLocation Loc etc.
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2399076465) — @vbvictor **[REGULAR]** — const std::optional<std::string> Replacement
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2327514646) — @EugeneZelenko **[REGULAR]** — const std::string CanonicalTypeStr
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2327514925) — @EugeneZelenko **[REGULAR]** — Remove line
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2327515646) — @EugeneZelenko **[REGULAR]** — Remove line

### Prefer const members

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2383719563) — @EugeneZelenko **[REGULAR]** — private: const bool IgnoreInexpensiveVariables

### Use camelCase variable names

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2346201120) — @vbvictor **[REGULAR]** — Break line in 2
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335296145) — @nicovank **[REGULAR]** — Remove leftovers

### Use new file header banner and docs URL in header comment

- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#discussion_r2385808094) — @EugeneZelenko **[REGULAR]** — Banner style
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#discussion_r2385808792) — @EugeneZelenko **[REGULAR]** — Banner style
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#discussion_r2385811200) — @EugeneZelenko **[REGULAR]** — URL comment
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2645615998) — @zeyi2 **[REGULAR]** — Change link to misc/anonymous-namespace-in-header.html

### Remove include no longer necessary / deprecated header

- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3689735999) — @zeyi2 **[REGULAR]** — Include ClangTidyModuleRegistry.h no longer necessary (#173231)
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2645929103) — @EugeneZelenko **[REGULAR]** — Header deprecated after #173231
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506952057) — @zeyi2 **[REGULAR]** — Redundant include
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2510236959) — @zeyi2 **[REGULAR]** — Unnecessary include
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2510237432) — @zeyi2 **[REGULAR]** — Same

### Use range-for with const StringRef

- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#discussion_r2385806944) — @EugeneZelenko **[REGULAR]** — for (const StringRef Flag : ...)

### Use StringRef / getName() to avoid string copies

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2601005925) — @zwuis **[REGULAR]** — Use StringRef
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2601008615) — @zwuis **[REGULAR]** — Use NamedDecl::getName() to reduce string copy
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2601009588) — @zwuis **[REGULAR]** — What about init capture?
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2601011843) — @zwuis **[REGULAR]** — Simplified return with isa<BindingDecl, VarDecl>
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616548791) — @denzor200 **[REGULAR]** — Move into lambda capture

### Use StatementMatcher instead of ast_matchers::internal::Matcher

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r3937254938) — @denzor200 **[REGULAR]** — Use StatementMatcher; no need for using clang::ast_matchers::internal::Matcher

### Leave FIXME to move custom matcher to general AST matchers

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2604550524) — @vbvictor **[REGULAR]** — Please leave a FIXME to move this to general AST-MATCHER

### Separate long RUN commands onto lines for readability

- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2507727844) — @vbvictor **[REGULAR]** — Separate RUN command into 2 lines

### Do not pass default options explicitly in tests

- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2507724594) — @vbvictor **[REGULAR]** — DisallowedSeedTypes now default; drop from config

### Revert unrelated clang-format-version-specific edits

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#discussion_r3006934770) — @hnrklssn — Author: removed temporarily due to local clang-format version; will revert

### Remove excessive newline

- [PR #206359 (open)](https://github.com/llvm/llvm-project/pull/206359#discussion_r3488412899) — @zeyi2 **[REGULAR]** — Excessive newline

## 13. PR hygiene (scope, title/description format, one check per PR, rebase, unrelated changes, responsiveness, AI-use disclosure, author understanding of own code)


### Prefer incremental, tracked upstreaming only if each PR stands alone; large multi-PR plan needs a clear spec

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#issuecomment-1709185690) — @adriannistor — Author: first of many PRs; will look like could be in existing check
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#pullrequestreview-1618165955) — @PiotrZSL **[REGULAR]** — Check spec says "requirements exist somewhere"; not stated
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#issuecomment-1716610317) — @adriannistor — Author decides to mature check internally and upstream later in one shape
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#discussion_r1318928101) — @adriannistor — Author tracks TODOs in internal tracker; question of LLVM tracker

### Ping reviewers / labels

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#issuecomment-1703549763) — @EugeneZelenko **[REGULAR]** — Label not assigned automatically; manually mentioned reviewers

### Do not leave maintainers to provide the check's rationale

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#issuecomment-1703683392) — @PiotrZSL **[REGULAR]** — Reviewer must discover duplicate overlap himself

### Rebase and mention changes

- [PR #70595 (merged)](https://github.com/llvm/llvm-project/pull/70595#pullrequestreview-1824388145) — @PiotrZSL **[REGULAR]** — Rebased code after util change

### Merge email privacy

- [PR #76101 (merged)](https://github.com/llvm/llvm-project/pull/76101#pullrequestreview-1795751279) — @PiotrZSL **[REGULAR]** — Change GitHub privacy settings so merge email is not noreply

### Mention related issue (Fixes #...)

- [PR #69465 (merged)](https://github.com/llvm/llvm-project/pull/69465#issuecomment-1768562461) — @llvmbot — Bot summary shows Fixes #68532

### Explain what new check detects in PR description with context

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#issuecomment-1709185690) — @adriannistor — Author admits should have added more context and explanations

### First-time contributors: assign reviewers via ping when lacking permission

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#issuecomment-2002534076) — @sopyb — Cannot assign reviewers, pinged njames93
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#issuecomment-2042766404) — @11happy — Humble reminder to reviewer after silence

### Do not request review while code broken; squash formatting-fix commits

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#issuecomment-2009471419) — @sopyb — Ready for review; squashed "Apply clang-format fixes" commits
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#issuecomment-2028834266) — @sopyb — Asks whether to squash commits

### Respond to review in reasonable time and communicate delays

- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#issuecomment-2009605441) — @11happy — Author delays due to exams
- [PR #84481 (merged)](https://github.com/llvm/llvm-project/pull/84481#issuecomment-2072034127) — @11happy — Apologises for delayed response

### Ping reviewers politely, rebase, and state merge intent

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#issuecomment-2693456499) — @vbvictor **[REGULAR]** — Ping to reviewers
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#issuecomment-2736748880) — @vbvictor **[REGULAR]** — Ping
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#issuecomment-2762666807) — @vbvictor **[REGULAR]** — Ping
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#issuecomment-2785254617) — @vbvictor **[REGULAR]** — Ping, almost there
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#issuecomment-2810705954) — @vbvictor **[REGULAR]** — Ping
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#issuecomment-2854532122) — @vbvictor **[REGULAR]** — Rebased+Ping
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#issuecomment-2939388105) — @vbvictor **[REGULAR]** — Gentle ping
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#issuecomment-2982862250) — @vbvictor **[REGULAR]** — Rebased + ping; would merge at end of month if no more reviews
- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#issuecomment-3007844115) — @vbvictor **[REGULAR]** — Ping, would merge on weekend

### Respond to reviewer feedback; summarize what was fixed

- [PR #126434 (merged)](https://github.com/llvm/llvm-project/pull/126434#issuecomment-2658712229) — @vbvictor **[REGULAR]** — Fixed all comments and improved check with new option
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#issuecomment-2068168918) — @sopyb — Apologises for slow return after environment change
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#issuecomment-2038443045) — @sopyb — Thanks for performance feedback
- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#discussion_r1547018993) — @sopyb — Author thanks for catching bug

### Do not expect reviewers to review large, hard-to-review code before basic cleanup

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#pullrequestreview-2885617451) — @vbvictor **[REGULAR]** — Large new code hard to review; general recommendations before major review

### Fix crashes before asking for re-review; state what was addressed

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2927016227) — @ConcreteCactus — Author fixed crash in ExecutionVisitor; asks re-review

### Close and relocate PR when a different implementation is more suitable

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2981467209) — @vbvictor **[REGULAR]** — Close PR and create branch for CSA checker; can reopen later
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2981579715) — @ConcreteCactus — Author moves to CSA

### Split big PRs into smaller incremental ones

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#pullrequestreview-3030402445) — @vbvictor **[REGULAR]** — Could we break this PR into multiple ones? Also repeated visitor methods
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3092396966) — @5chmidti **[REGULAR]** — Will split it up into per-standard PRs
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3092431158) — @seanm — Split {11},{14,17},{20},{23,26}
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3242879349) — @5chmidti **[REGULAR]** — Will split PR into smaller ones in October
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3387573363) — @5chmidti **[REGULAR]** — Separated C++11 rule-set into new PR #162741 for incremental review

### Respond to reviewers on a reasonable cadence; tell reviewers when away

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3242879349) — @5chmidti **[REGULAR]** — Very little access to machine this month

### Do not claim you addressed all comments unless done; ping to re-review

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3387573363) — @5chmidti **[REGULAR]** — hopefully addressed all outstanding review comments

### Use own "comments for myself" review as TODO list rather than posting noise

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#pullrequestreview-2990761713) — @jj-marr — Author leaves comments for himself on own PR

### Suggest reviewers weigh in before heavy changes

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#pullrequestreview-2984927233) — @vbvictor **[REGULAR]** — You could postpone changes until others share opinions

### Supporting multiple language standards: C23 / Objective-C

- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3387578761) — @seanm — User asks about C23 and Objective-C support
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3387585824) — @5chmidti **[REGULAR]** — Author hasn't added C23 yet
- [PR #146553 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/146553#issuecomment-3387589170) — @seanm — ObjC superset of C

### PR title/description: prefix "[clang-tidy]" and use check name

- [PR #147809 (open)](https://github.com/llvm/llvm-project/pull/147809#issuecomment-3053919900) — @vbvictor **[REGULAR]** — Change PR description: "[clang-tidy]" prefix and check name performance-constexpr-non-static-in-scope

### Link the issue with "Fix GH-nnn" in PR description

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#pullrequestreview-3191262775) — @zwuis **[REGULAR]** — Add `Fix GH-155922` to PR description so issue closes when merged
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#issuecomment-3260132663) — @flowerhack — Author notes addressing GH-155922

### Request re-review on GitHub when ready

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3603783044) — @vbvictor **[REGULAR]** — If PR is ready for review, "request re-review"
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3603790683) — @jj-marr — Not ready; merging ints into one test file
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#issuecomment-3272930200) — @flowerhack — Addressed all comments but one needing clarification
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#discussion_r2335291265) — @flowerhack — Author asks clarification on reviewer's case

### Long-running PRs: communicate availability; avoid scope creep

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3121266334) — @jj-marr — Gentoo broke; no timeline
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3304875541) — @jj-marr — Sorry for delay; day job and vacation
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3341998242) — @jj-marr — Asks reviewer how he feels about PR
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3361949921) — @vbvictor **[REGULAR]** — Dropped plan since PR was over scoped
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3362032303) — @jj-marr — Scope discussion
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#pullrequestreview-3249356153) — @jj-marr — Resolving comment with rationale
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2356977253) — @jj-marr — Wants to get PR over finish line without rewriting literals
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2365914207) — @jj-marr — Resolving conversation

### Do not rewrite code uses outside the PR's scope

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2356977253) — @jj-marr — UTF-8 char/string literals rewriting out of scope

### Do not expect Fix-it for all; PR with different languages

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2265100240) — @jj-marr — Intentionally not linting auto deduction to char

### CI: ask for approval of workflows; unrelated CI failures should be noted and rebased

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#issuecomment-3282547246) — @flowerhack — Author asks approval of CI workflows
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#issuecomment-3315041872) — @zeyi2 **[REGULAR]** — CI failed due to libc issues, unrelated; rebased
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#issuecomment-3319894167) — @llvm-ci — Buildbot detected failure on ppc64le after merge
- [PR #159911 (merged)](https://github.com/llvm/llvm-project/pull/159911#issuecomment-3337000598) — @llvm-ci — Buildbot failure post-merge

### Know who reviews what: EugeneZelenko reviews docs and style; wait for detailed review from others

- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#issuecomment-3398317597) — @EugeneZelenko **[REGULAR]** — Eugene mostly reviews documentation and minor code style; wait for implementation reviewers
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#issuecomment-3398683470) — @EugeneZelenko **[REGULAR]** — All active maintainers are already in reviewers list
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#issuecomment-3398679653) — @flowerhack — Author asks whom to tag
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#issuecomment-3378429938) — @flowerhack — Author pings
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#issuecomment-3398238792) — @flowerhack — Author pings
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#issuecomment-3340883935) — @flowerhack — Author ack
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#issuecomment-3349791865) — @flowerhack — Ready for re-review
- [PR #157213 (open)](https://github.com/llvm/llvm-project/pull/157213#pullrequestreview-3347058772) — @PiotrZSL **[REGULAR]** — Few comments, overall not bad

### Draft PRs: mark as draft when not ready

- [PR #158747 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/158747#issuecomment-3294127849) — @jjmarr-amd — Not actually ready for main yet

### Search for prior discussions/issues before implementing a check

- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3342061871) — @vbvictor **[REGULAR]** — Existing issue discussion #142629 suggested a compiler flag
- [PR #161023 (open)](https://github.com/llvm/llvm-project/pull/161023#issuecomment-3342070529) — @isuckatcs — Author missed that thread

### Do not open a PR with unresolved merge conflicts; CI cannot run

- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3689694258) — @zeyi2 **[REGULAR]** — Please resolve conflicts for the CI to run
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2645749255) — @ThanSin02426 — Author apologises

### Newcomers need pointers; reviewers help with CI errors

- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3689961976) — @ThanSin02426 — Please help me with errors
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3690082431) — @zeyi2 **[REGULAR]** — Reviewer lists exact RST errors
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3691243981) — @ThanSin02426 — Do I have to do something else in this PR?
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2646675734) — @ThanSin02426 — It worked locally

### PR title formatting

- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#issuecomment-3507517199) — @zeyi2 **[REGULAR]** — Update PR title; don't split into separate lines

### Scope: one change at a time, link to parent issue

- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#issuecomment-3506578721) — @llvmbot — Bot summary: addresses sub-issue #157296 of parent issue
- [PR #165659 (merged)](https://github.com/llvm/llvm-project/pull/165659#issuecomment-3466264335) — @llvmbot — Closes #157290
- [PR #167689 (merged)](https://github.com/llvm/llvm-project/pull/167689#issuecomment-3521949101) — @llvmbot — Closes #157292
- [PR #165659 (merged)](https://github.com/llvm/llvm-project/pull/165659#discussion_r2485028840) — @vbvictor **[REGULAR]** — Little drive-by refactoring

### Respect other PRs' conventions: look at sibling rename PRs

- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2506945622) — @zeyi2 **[REGULAR]** — Similar to other PRs; see #166546, #165659
- [PR #159813 (merged)](https://github.com/llvm/llvm-project/pull/159813#discussion_r2367260615) — @vbvictor **[REGULAR]** — Docs should look like #157737
- [PR #167143 (merged)](https://github.com/llvm/llvm-project/pull/167143#discussion_r2507014186) — @zeyi2 **[REGULAR]** — See link for how CERT standard line phrased

### Use buildbot results: respond to post-merge failures

- [PR #167689 (merged)](https://github.com/llvm/llvm-project/pull/167689#issuecomment-3539345154) — @llvm-ci — Buildbot failure after merge (aarch64-sve2-vla)

### Don't touch unrelated areas (clangd) in renaming PRs

- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#discussion_r2860779055) — @vbvictor **[REGULAR]** — Better not to touch anything in clangd

### Do not remove unrelated tests (inheritance check) in rename PR

- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2653076302) — @vbvictor **[REGULAR]** — Unrelated change, why needed?
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2653077920) — @vbvictor **[REGULAR]** — Why inheritance check removed? unrelated
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2653094789) — @zeyi2 **[REGULAR]** — Maybe from incorrect merging
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#discussion_r2650294759) — @ThanSin02426 — Author: changes intentional due to lint line length

### Contributor email privacy: disable "Keep my email addresses private"

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3963709998) — @zwuis **[REGULAR]** — Bot warns private email; see LLVM Developer Policy
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3963716894) — @CarvedCoder — Author echoes warning

### Incorrect rebase leads to differences in diff

- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2868204665) — @EugeneZelenko **[REGULAR]** — Incorrect rebase? same below
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#discussion_r2872641147) — @EugeneZelenko **[REGULAR]** — Difference still appearing
- [PR #182068 (open)](https://github.com/llvm/llvm-project/pull/182068#issuecomment-3939907022) — @zwuis **[REGULAR]** — Did you forget to push this branch?

### Respond to reviewers; hackathon/time delays

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3976513013) — @CarvedCoder — Will make changes today; was at hackathon
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3694677323) — @ThanSin02426 — Author asks for corrections
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3699349077) — @ThanSin02426 — Asks if anything else is missing
- [PR #183474 (merged)](https://github.com/llvm/llvm-project/pull/183474#issuecomment-3964991455) — @IamYJLee — Asks if approach correct; offers to take other related tasks

### Reviewer approvals mention wait for other reviewers

- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#pullrequestreview-3621622245) — @zeyi2 **[REGULAR]** — LGTM but please wait for other reviewers
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3703485765) — @ThanSin02426 — Thanks to reviewers
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3703497142) — @llvm-ci — Post-merge buildbot failure m68k
- [PR #173484 (merged)](https://github.com/llvm/llvm-project/pull/173484#issuecomment-3703971832) — @llvm-ci — Post-merge buildbot failure ppc64le

### Reviewers wanting approach sanity: reviewers outside maintainers comment

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3980644993) — @unterumarmung **[REGULAR]** — Non-maintainer reviewer flags risks maintainers inherit
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3983546785) — @CarvedCoder — Author response

### Broken tooling: report and link a fix PR; mark ready only when ready

- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#issuecomment-4072126068) — @zeyi2 **[REGULAR]** — Sorting script broken; fix PR #186950
- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#issuecomment-4108193989) — @zeyi2 **[REGULAR]** — Ready for review now
- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#issuecomment-4152072623) — @zeyi2 **[REGULAR]** — Friendly ping
- [PR #186946 (merged)](https://github.com/llvm/llvm-project/pull/186946#issuecomment-4152820674) — @llvm-ci — Post-merge sanitizer buildbot failure

### Extend an existing check for related functionality rather than adding a new one (isa support)

- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#issuecomment-4171771542) — @hnrklssn — Author asks whether isa support should expand checker or be separate
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#issuecomment-4172584154) — @localspook **[REGULAR]** — Expand this one; logic can be shared
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#pullrequestreview-4046815801) — @localspook **[REGULAR]** — Some nits, otherwise LGTM
- [PR #189274 (merged)](https://github.com/llvm/llvm-project/pull/189274#issuecomment-4210282805) — @llvm-ci — Post-merge buildbot failure flang windows

### Release-freeze timing: big features won't be reviewed right before release

- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-4826879970) — @vbvictor **[REGULAR]** — Release in 2 weeks; won't review big features; read "making your check robust"
- [PR #206359 (open)](https://github.com/llvm/llvm-project/pull/206359#pullrequestreview-4587996589) — @zeyi2 **[REGULAR]** — LLVM 23.1.x release in ~2 weeks; won't land before release
- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-4833236486) — @Harald-R — Author understands delay

## 14. AI-assisted / LLM-generated patch remarks (any reviewer remark about AI/LLM/Copilot/ChatGPT/generated code, low-effort PRs, reviewer burden)


### Reviewer burden/experience: first-time C++ contributors needing heavy guidance

- [PR #85572 (merged)](https://github.com/llvm/llvm-project/pull/85572#issuecomment-2028833943) — @sopyb — Author: "absolute dumpster fire", first time C++ outside university projects

### AI-assisted authors: strip AI-generated redundant comments and "[check-name]" in tests

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3043346015) — @jj-marr — Author: "coded 98% with AI", still learning to strip useless comments
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3051977566) — @vbvictor **[REGULAR]** — Reviewer: AI simplifies, compares types as raw strings; guide it with other checks and AST dump
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2399110978) — @vbvictor **[REGULAR]** — AI VERY likes writing check name in every CHECK-MESSAGES, long lines
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#pullrequestreview-2985982696) — @vbvictor **[REGULAR]** — Remove comments restating code (typical AI comment style)

### Maintainer asks about adding an AGENTS.md of lessons; answer: not now, better as docs tips

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2399159369) — @jj-marr — Author asks if he should write an AGENTS.md for clang-tidy with these lessons
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2399937705) — @vbvictor **[REGULAR]** — Reviewer: create for yourself, not right time to push upstream; write more tips in Contributing docs

### AI-aware review: AI tends to produce redundant comments and bloated matchers

- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#issuecomment-3043346015) — @jj-marr — Author admits 98% AI
- [PR #146970 (open)](https://github.com/llvm/llvm-project/pull/146970#discussion_r2399110978) — @vbvictor **[REGULAR]** — AI VERY likes writing check names in CHECK lines

### AI-generated check implementation disclosed in PR description

- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#issuecomment-3627580601) — @llvmbot — PR summary says implementation mostly generated by DeepSeek and Cursor AIs; tested on llvm
- [PR #171086 (open)](https://github.com/llvm/llvm-project/pull/171086#discussion_r2616493980) — @denzor200 **[REGULAR]** — Reviewer-requested edge-case tests reveal gaps not found by AI generation

## 15. Closed-unmerged PRs: why rejected or abandoned (per PR: number, title, reason, evidence links)


### PR #65189: Initialized Class Members first-of-many PR — abandoned/closed; duplicates cppcoreguidelines-pro-type-member-init

- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#pullrequestreview-1607880468) — @PiotrZSL **[REGULAR]** — Change request: do not re-implement existing check
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#pullrequestreview-1618165955) — @PiotrZSL **[REGULAR]** — Still no clarification of difference; second case should be separate check
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#issuecomment-1712155320) — @carlosgalvezp **[REGULAR]** — Two near identical checks confusing; check choices driven by guidelines
- [PR #65189 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/65189#issuecomment-1716610317) — @adriannistor — Author withdrew to mature check internally before upstreaming

### PR #112051: performance-expensive-flat-container-operation — closed without human review feedback

- [PR #112051 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/112051#issuecomment-2408161060) — @llvmbot — Only bot summary comment; PR has no review comments, no stated reason for closing

### PR #130421: bugprone-unsequenced-global-accesses — closed: better as Static Analyzer check

- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2966275387) — @vbvictor **[REGULAR]** — Concern: manual traversal suggests CSA
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2967130286) — @haoNoQ — Path-sensitive analysis benefits explained
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2978743206) — @HerrCai0907 **[REGULAR]** — Prefer move to CSA
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2980910592) — @ConcreteCactus — Author agrees; will do CSA
- [PR #130421 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/130421#issuecomment-2981467209) — @vbvictor **[REGULAR]** — Close PR, new branch for CSA

### PR #158747: bugprone-default-lambda-capture — closed-unmerged; author states "Not actually ready for main yet", no review feedback

- [PR #158747 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/158747#issuecomment-3294127849) — @jjmarr-amd — Author states not ready for main
- [PR #158747 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/158747#issuecomment-3294128278) — @llvmbot — Bot summary only; no description (on-behalf-of AMD)

### PR #183384: misc-forbid-non-virtual-base-dtor — closed-unmerged: noisy heuristic; overlaps C.35/cppcoreguidelines-virtual-class-destructor

- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3980644993) — @unterumarmung **[REGULAR]** — Non-maintainer: declaration-level heuristic noisy, XY problem
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985149790) — @vbvictor **[REGULAR]** — Maintainer: better as C.35-based cppcoreguidelines check
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985509166) — @unterumarmung **[REGULAR]** — Option of existing check or separate opt-in check
- [PR #183384 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985648134) — @unterumarmung **[REGULAR]** — Opt-in only; very noisy

### PR #188474: modernize-use-va-opt — closed-unmerged: moved to a Clang diagnostic with fix-it

- [PR #188474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/188474#issuecomment-4126954275) — @zwuis **[REGULAR]** — Reviewer: better as compiler warning
- [PR #188474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/188474#issuecomment-4129745287) — @serge-sans-paille — Author agrees and reimplements in Clang
- [PR #188474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/188474#issuecomment-4130089865) — @serge-sans-paille — Links replacement PR #188624

### PR #206349: bugprone-container-bounds-check-overflow — closed-unmerged: author closed for lack of interest; maintainer doubted usefulness, noise, existing UBSan

- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-4826879970) — @vbvictor **[REGULAR]** — Maintainer: not useful in current state; too generic/noisy
- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-4826911303) — @vbvictor **[REGULAR]** — Use UBSan unsigned-integer-overflow instead
- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-4847030710) — @vbvictor **[REGULAR]** — Readability concern; evidence of real-world usage requested
- [PR #206349 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/206349#issuecomment-6216812385) — @Harald-R — Author: Closing due to lack of interest in this check

## 16. Other

