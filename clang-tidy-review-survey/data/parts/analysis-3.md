# Analysis fragment 3 (shard-3: 30 PRs)

## 1. Check naming, module placement, aliases

### Choose a precise check name; avoid generic names that misdescribe behaviour
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435207971) — @PiotrZSL **[REGULAR]** — Unsure about name: about return argument or just return
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435236491) — @PiotrZSL **[REGULAR]** — Suggests alternative names; settles on avoid-return-with-void-value
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579853430) — @PiotrZSL **[REGULAR]** — Name cppcoreguidelines-avoid-bounds-errors too generic; name after what it does
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#pullrequestreview-1794717128) — @PiotrZSL **[REGULAR]** — Not too bad, think more about check name and warning message

### Name checks by what they act on (lambda-parameter-list), not syntax glyph (parentheses)
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4216288711) — @unterumarmung **[REGULAR]** — Rename to parameter-list; later extend to requires
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4216666134) — @unterumarmung **[REGULAR]** — parentheses -> parameter-list more descriptive
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4217230054) — @localspook **[REGULAR]** — parameter-list clearer; lambda-parameter-list
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4217243456) — @unterumarmung **[REGULAR]** — Yes readability-redundant-lambda-parameter-list

### Rename PRs: keep old name as alias, update HICPP/CERT module registrations and alias docs
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3071394096) — @zeyi2 **[REGULAR]** — Release note: keep hicpp name as alias
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3215005950) — @zeyi2 **[REGULAR]** — HICPPTidyModule include/registration updates to bugprone class
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3215006979) — @zeyi2 **[REGULAR]** — Register bugprone::UnhandledCodePathsCheck from HICPP module
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3215026831) — @zeyi2 **[REGULAR]** — Alias doc link to bugprone page
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3215014604) — @zeyi2 **[REGULAR]** — Remove list.rst entry
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3090553443) — @zeyi2 **[REGULAR]** — Please remove this line in list.rst
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3214975586) — @zeyi2 **[REGULAR]** — Doc cleanup suggestion
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3214975744) — @zeyi2 **[REGULAR]** — Doc cleanup suggestion

### Placement: bugprone/readability/misc/performance; multi-purpose checks go in misc
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2932230602) — @carlosgalvezp **[REGULAR]** — Not a performance check; use readability or misc
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2950106585) — @carlosgalvezp **[REGULAR]** — Performance checks must be purely perf gains, no logic changes
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2950147910) — @vbvictor **[REGULAR]** — Multi-purpose checks go under misc
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2950170610) — @carlosgalvezp **[REGULAR]** — Agrees with misc; asks about running on large codebase
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2150126677) — @PiotrZSL **[REGULAR]** — Readability not performance; compilers optimize
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2150153841) — @vbvictor **[REGULAR]** — Place in misc; helps different users
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2160178709) — @denzor200 **[REGULAR]** — Author moved check into misc
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2948945192) — @denzor200 **[REGULAR]** — Author argues for performance section

### Check name should match the terminology used in message/docs (bool vs boolean)
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#pullrequestreview-2932293451) — @PiotrZSL **[REGULAR]** — Change 'boolean' -> 'bool' to match check name; fix name and StrictMode

### Check name should be descriptive of action (use-/prefer-) so users understand it
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#pullrequestreview-3029870780) — @vbvictor **[REGULAR]** — Need more verbose check name; suggests llvm-use-new-mlir-op-builder etc
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2228424205) — @vbvictor **[REGULAR]** — Rename files to use UseNew prefix
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2211950593) — @EugeneZelenko **[REGULAR]** — Doc title should match check name

### Doc title underline must match check name length
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187297698) — @EugeneZelenko **[REGULAR]** — Make same length as check name

### Module placement: readability vs other; discuss in review
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#issuecomment-3033771231) — @vbvictor **[REGULAR]** — This check should be in readability
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#issuecomment-3037237205) — @carlosgalvezp **[REGULAR]** — +1 to moving to readability

### New module requires RFC; prefer existing module, plugins, or out-of-tree checks for niche domains
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3080011085) — @vbvictor **[REGULAR]** — Go through RFC before new module; plugins or project-local checks instead
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3080317575) — @carlosgalvezp **[REGULAR]** — New module unnecessary unless more checks; use llvm or plugins
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3080277694) — @jpienaar — Author considered llvm module instead
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3080661760) — @jpienaar — Author: temporary check, 6-9 months lifetime, no more planned

### Module choice: readability for style cleanups; modernize only for new-standard features
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-2507407255) — @carlosgalvezp **[REGULAR]** — readability; modernize is for using new features from newer standards

### Check name should not be too generic; describe what is suspicious
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#pullrequestreview-3132741243) — @PiotrZSL **[REGULAR]** — Name too generic; suggests bugprone-suspicious-cast-to-struct-pointer
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3197129265) — @EugeneZelenko **[REGULAR]** — At least name should be generic now
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#pullrequestreview-3872784139) — @zwuis **[REGULAR]** — Naming ideas: cast-to-unrelated-pointer(-to-struct)

### When renaming a CERT/hicpp check, keep it as an alias and document the alias relationship
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#discussion_r2335677623) — @carlosgalvezp **[REGULAR]** — Link to CERT guidelines worth keeping; automatic jump to modernize page separate issue
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#discussion_r2342262134) — @vbvictor **[REGULAR]** — Alias doc wording: "The `cert-dcl50-cpp` check is an alias, please see"
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#discussion_r2336515985) — @vbvictor **[REGULAR]** — Do alias doc in current PR same as hicpp
- [PR #166571 (merged)](https://github.com/llvm/llvm-project/pull/166571#discussion_r2495733976) — @localspook **[REGULAR]** — Alias doc wording suggestion
- [PR #166571 (merged)](https://github.com/llvm/llvm-project/pull/166571#discussion_r2497693433) — @localspook **[REGULAR]** — Alias doc wording suggestion (repeated)
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#discussion_r2335691513) — @carlosgalvezp **[REGULAR]** — See hicpp-use-equals-default alias doc as example

### Move/rename tests into the new module directory when renaming a check
- [PR #166571 (merged)](https://github.com/llvm/llvm-project/pull/166571#discussion_r2495736677) — @localspook **[REGULAR]** — Test file should be renamed and moved into bugprone directory
- [PR #166571 (merged)](https://github.com/llvm/llvm-project/pull/166571#discussion_r2495780265) — @vbvictor **[REGULAR]** — Agree, missed that
- [PR #166571 (merged)](https://github.com/llvm/llvm-project/pull/166571#discussion_r2495785058) — @vbvictor **[REGULAR]** — May have missed more; double-check
- [PR #166571 (merged)](https://github.com/llvm/llvm-project/pull/166571#discussion_r2496695959) — @zeyi2 **[REGULAR]** — Checked every merged commit; all moved tests correctly
- [PR #166571 (merged)](https://github.com/llvm/llvm-project/pull/166571#discussion_r2496697525) — @zeyi2 **[REGULAR]** — Thanks, missed that one
- [PR #164061 (merged)](https://github.com/llvm/llvm-project/pull/164061#discussion_r2442510007) — @localspook **[REGULAR]** — Stray duplicated line; did rename_check.py do that?
- [PR #164061 (merged)](https://github.com/llvm/llvm-project/pull/164061#discussion_r2442602611) — @vbvictor **[REGULAR]** — rename_check.py didn't; bad rebase

### Omit "avoid" in bugprone-/readability- names; avoid double negation in names
- [PR #166571 (merged)](https://github.com/llvm/llvm-project/pull/166571#pullrequestreview-3423237505) — @vbvictor **[REGULAR]** — Omit "avoid" in bugprone names; concise name
- [PR #164061 (merged)](https://github.com/llvm/llvm-project/pull/164061#issuecomment-3453637381) — @vbvictor **[REGULAR]** — Not 100% happy with name; asks for ideas
- [PR #164061 (merged)](https://github.com/llvm/llvm-project/pull/164061#issuecomment-3454143675) — @HerrCai0907 **[REGULAR]** — Suggests nothrow-copy-constructible-exception-object
- [PR #164061 (merged)](https://github.com/llvm/llvm-project/pull/164061#issuecomment-3458842150) — @vbvictor **[REGULAR]** — nothrow name gives false feeling; alternatives
- [PR #164061 (merged)](https://github.com/llvm/llvm-project/pull/164061#issuecomment-3459416664) — @HerrCai0907 **[REGULAR]** — Double negation (not-nothrow) hard to understand; avoid
- [PR #164061 (merged)](https://github.com/llvm/llvm-project/pull/164061#issuecomment-3478068080) — @vbvictor **[REGULAR]** — Agreed; renamed to exception-copy-constructor-throws

### Pick a generic check name in the right module when the idea could expand (modernize-use-X)
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3664098459) — @vbvictor **[REGULAR]** — Rename to modernize-use-string-view; generic name covers future cases; issue 29059
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3665395234) — @zwuis **[REGULAR]** — Notes someone suggested modernize-use-span
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#pullrequestreview-3587038514) — @zwuis **[REGULAR]** — Prefers misc-use-string-view; multiple reasons
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3665575543) — @vbvictor **[REGULAR]** — misc is "no better category"; modernize better here
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3664156028) — @irishrover — Author moves check back to modernize

### Doc title underline and name must match renamed check
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637415277) — @vbvictor **[REGULAR]** — Heading must be modernize-use-string-view

### Test file naming with std-version suffix
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637410465) — @vbvictor **[REGULAR]** — Use c++17-or-later file and separate -cxx20 file

## 2. Belongs in clang-tidy vs static analyzer vs compiler warning (scope/need/duplication of existing checks)

### Justify the need: is the issue real-world common? Gather data
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#issuecomment-2585401719) — @carlosgalvezp **[REGULAR]** — Is this issue common in real projects? Why deviate from standard move ctor signature?
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#pullrequestreview-1704499311) — @PiotrZSL **[REGULAR]** — Likes idea, but needs a lot of work

### Prefer generalizing narrow checks (e.g. all special member signatures) / put in bugprone; avoid overlap with existing checks
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#issuecomment-2585401719) — @carlosgalvezp **[REGULAR]** — Suggests generalizing to all 5 special member functions incl. ref-qual and noexcept
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#issuecomment-2585720767) — @HerrCai0907 **[REGULAR]** — Prefers bugprone and warning on all incorrect special-member signatures
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#issuecomment-2588426240) — @5chmidti **[REGULAR]** — Making generic sounds good; mentions google-explicit-constructor/hicpp-explicit-conversions overlap
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#issuecomment-2992221858) — @5chmidti **[REGULAR]** — Other checks already capture some of these; detect actual perf issue instead

### Detect the actual problem site, not a declaration pattern that merely might cause it
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#pullrequestreview-2545837109) — @PiotrZSL **[REGULAR]** — Best flag copy-ctor calls with rvalue where a move ctor exists; finds real perf issues

### Check what compiler warnings already cover and document it (e.g. C -Wpedantic)
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435253017) — @PiotrZSL **[REGULAR]** — Add doc note that in C this is detected by -Wpedantic

### If a check implements a guideline, implement what the guideline says, not a contested fix (CppCoreGuidelines [] vs at())
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2077634628) — @carlosgalvezp **[REGULAR]** — Guideline doesn't require at(); at() banned in many codebases
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2077780851) — @cor3ntin — Fix-it concerning; `at` just shifts detection; better advice: assert, ASan, algorithms
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2159881389) — @carlosgalvezp **[REGULAR]** — Check should NOT require at(); only warn on operator[]; fixes opt-in
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2161308931) — @carlosgalvezp **[REGULAR]** — Guidelines have multiple solutions; at() can do more harm than good
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2160095057) — @HerrCai0907 **[REGULAR]** — Projects without exceptions should disable check; maybe auto-disable when exceptions off

### Consider a static-analyzer implementation when AST matching cannot express path-based patterns
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2647083093) — @steakhal — AST impl can't catch loop case; analyzer-based impl would (loop unrolled)
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2646771259) — @kazutakahirata — Asks if loop-repeated lookups are caught
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2660924754) — @steakhal — Difficult to do with ExprSequence alone; mutation detection hard
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1938802457) — @PiotrZSL **[REGULAR]** — Better use ExprSequence like bugprone-use-after-move

### Reuse shared utilities for STL algorithm lists / range handling
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837784699) — @vbvictor **[REGULAR]** — Put algorithm list in utils; one source of truth; reuse in modernize-use-ranges
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2860867693) — @vbvictor **[REGULAR]** — UseRangesCheck has range logic; reuse or create utils in another patch

### Separate checks vs options: unrelated code paths in check() mean separate checks
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4216242010) — @vbvictor **[REGULAR]** — Existing redundant-parentheses; separate check for requires; options if one check
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4216351104) — @vbvictor **[REGULAR]** — Two separate matcher paths => two checks; easier to turn off a check
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4216232086) — @zwuis **[REGULAR]** — Links related issue discussion

### Compose with existing checks instead of handling (void) in this check
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3061004812) — @unterumarmung **[REGULAR]** — Should not reject (void); still useless
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3061032406) — @OmarAzizi — Author rejected (void) because parens not empty
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3061077942) — @localspook **[REGULAR]** — Combine with modernize-redundant-void-arg; not critical
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3061104063) — @unterumarmung **[REGULAR]** — Can be added later

### Lifetime/escape-analysis checks may belong in Clang's lifetime safety analysis
- [PR #203757 (open)](https://github.com/llvm/llvm-project/pull/203757#issuecomment-4701639514) — @vbvictor **[REGULAR]** — Should be part of lifetime safety analysis; doesn't model lambda captures/threads
- [PR #203757 (open)](https://github.com/llvm/llvm-project/pull/203757#issuecomment-4701821236) — @vgvassilev — Worth considering lowering to Clang proper?
- [PR #203757 (open)](https://github.com/llvm/llvm-project/pull/203757#issuecomment-4701978759) — @voyager-jhk — Author: Clang proper ideal; analysis doesn't model escapes yet
- [PR #203757 (open)](https://github.com/llvm/llvm-project/pull/203757#issuecomment-4702446028) — @firewave **[REGULAR]** — CC lifetime developer
- [PR #203757 (open)](https://github.com/llvm/llvm-project/pull/203757#issuecomment-4702474000) — @NeKon69 — Lambda captures are modelled; threads not yet
- [PR #203757 (open)](https://github.com/llvm/llvm-project/pull/203757#issuecomment-4702504854) — @vbvictor **[REGULAR]** — Container-of-function indirections unsupported; thread modelling solves half
- [PR #203757 (open)](https://github.com/llvm/llvm-project/pull/203757#pullrequestreview-4497528204) — @usx95 — Can do systematically via LifetimeSafety with lifetime_capture_by annotations
- [PR #203757 (open)](https://github.com/llvm/llvm-project/pull/203757#issuecomment-4701510361) — @firewave **[REGULAR]** — CC lifetime-involved dev though not a regular diagnostic

### Check overlap: gate behind existing semantic checks (readability-implicit-bool-conversion)
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2950106585) — @carlosgalvezp **[REGULAR]** — Mentions readability-implicit-bool-conversion as analogy

### Temporary/project-specific migration checks may not belong upstream
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3080011085) — @vbvictor **[REGULAR]** — MLIR not widely known in C++ community; use plugins or dedicated dir like libcxx
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3080661760) — @jpienaar — Expected lifetime 6-9 months then removed

### Overlap with existing preprocessor checks: compare with readability-avoid-unconditional-preprocessor-if / redundant-preprocessor
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2188669732) — @vbvictor **[REGULAR]** — Looks at similar checks for isLanguageVersionSupported precedent

### Subjective style choices should be configurable
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#issuecomment-3037237205) — @carlosgalvezp **[REGULAR]** — Highly debatable/subjective; perhaps configurable; asks about mixed `defined` conditions

### Transformation direction must improve readability (don't rewrite to a worse form)
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-2507415438) — @carlosgalvezp **[REGULAR]** — Transformed `last(s.size()-n)` less readable; do opposite transformation
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-2508165715) — @pkasting — Agrees last(size()-n) worse than subspan(n)
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-2507494865) — @hjanuschka — Author removes that transformation

### Prefer improving existing check over duplicating; justify new clang-tidy check vs CSA
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3185093318) — @carlosgalvezp **[REGULAR]** — Why not improve existing check instead of duplicating?
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3185188517) — @vbvictor **[REGULAR]** — Path-sensitive checks in CSA, AST-based in clang-tidy; CSA often disabled in CI
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3187770945) — @balazske — Check not path-sensitive so belongs in clang-tidy
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3189443037) — @NagyDonat **[REGULAR]** — Follow-up removes alpha.core.CastToStruct from Static Analyzer; rewrite more effective
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3190805710) — @carlosgalvezp **[REGULAR]** — Clarification accepted: it's a move

### Guideline-agnostic checks should not cite single guideline in docs but may link to it
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#discussion_r2335681370) — @carlosgalvezp **[REGULAR]** — CERT references odd in guideline-agnostic check; link fits CERT docs
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#discussion_r2336491446) — @vbvictor **[REGULAR]** — Such references exist in many current checks
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#discussion_r2336495432) — @vbvictor **[REGULAR]** — Place CERT link in both docs

### Real-world validation of semantics: library string classes (StringRef, Chromium strings, custom types)
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#pullrequestreview-3574681323) — @EugeneZelenko **[REGULAR]** — How about custom classes like StringRef?
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3656731723) — @vbvictor **[REGULAR]** — Add option for custom pre-C++17 string_view class (boost)
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3657257162) — @irishrover — One option not enough; looks more like a map

### Search for existing/in-flight PRs and issue assignments before starting
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#issuecomment-3664430022) — @zwuis **[REGULAR]** — There is already a PR working on it (#170986)
- [PR #182005 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/182005#issuecomment-3920659238) — @vbvictor **[REGULAR]** — Same check already WIP in PR 171086
- [PR #182005 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/182005#issuecomment-3920906660) — @hjanuschka — Author closes in favor of PR that handles safety cases
- [PR #182005 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/182005#issuecomment-3935797137) — @denzor200 **[REGULAR]** — Other author: not as simple a checker as expected
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#issuecomment-3946141094) — @zwuis **[REGULAR]** — PR 168691 does similar things
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#issuecomment-3964217276) — @zwuis **[REGULAR]** — Better enhance 168691 with fix-its than new check
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#issuecomment-3950598170) — @ThanSin02426 — Author explains difference: destination buffer vs format parsing
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#issuecomment-3966447267) — @ThanSin02426 — Author puts PR on hold until 168691 merges

### Generalize narrow checks (types configurable) rather than single-project checks
- [PR #179882 (open)](https://github.com/llvm/llvm-project/pull/179882#issuecomment-3860578909) — @vbvictor **[REGULAR]** — Make a generalized check with configurable types; SourceLocation, builtins by value
- [PR #179882 (open)](https://github.com/llvm/llvm-project/pull/179882#issuecomment-4028775643) — @jpienaar — Author changed it; unsure where to put it
- [PR #179882 (open)](https://github.com/llvm/llvm-project/pull/179882#issuecomment-4091445353) — @jpienaar — Kept in llvm module for now to get feedback

## 3. False positives and real-world validation on large codebases

### Run the check on large real codebases and report results/false-positive counts
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#issuecomment-1868461410) — @PiotrZSL **[REGULAR]** — Ran on llvm-project: thousands of hits, mostly gtest macros; suggests IgnoreMacros and StrictMode
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2630042640) — @kazutakahirata — Tried on LLVM codebase; finds many real issues
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2633705291) — @steakhal — Ran on cppcheck: 88 reports with triage results
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2631874259) — @firewave **[REGULAR]** — Ran on Cppcheck: several false positives and awkward-to-fix cases
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2634648055) — @nicovank **[REGULAR]** — Simple case should not warn; reference invalidation harder to catch

### Consider whether a warning is actually actionable / the suggested fix improves readability
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2634648055) — @nicovank **[REGULAR]** — Equally readable to take reference before each branch; shouldn't warn
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2647823123) — @firewave **[REGULAR]** — Agree initial implementation, file separate tickets for extra patterns

### Avoid overly broad name-matching regex defaults for user types
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1938540613) — @firewave **[REGULAR]** — Regex would match my_mmap; limit to std namespace
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1938563928) — @firewave **[REGULAR]** — Suggests `set$|map$`; would still match Settings/UseTest
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1938576033) — @firewave **[REGULAR]** — Specify classes explicitly; wary of llvm::/boost:: matches; may hurt performance
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1938583188) — @steakhal — Author: want user containers to work out of box; users can override regex
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579855723) — @PiotrZSL **[REGULAR]** — Consider option to exclude classes if detection is automatic
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579837894) — @PiotrZSL **[REGULAR]** — Verify callee has `.at` with same args/qualifiers; works for all containers

### Avoid fixes/warnings that change semantics for key-value containers (std::map operator[] inserts)
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579846269) — @PiotrZSL **[REGULAR]** — someMap[key]=10 -> at() changes behavior
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#pullrequestreview-2109214479) — @HerrCai0907 **[REGULAR]** — map `[]` inserts, `at` doesn't; restrict to index containers
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1624050153) — @manuel-pietsch — Authors: unordered_map and flat_map excluded too?

### Template instantiation behaviour must be decided and tested
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1624050315) — @manuel-pietsch — Template param with/without at(): warn, not warn, or name class? open question

### Profile check cost with --enable-check-profile
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2629484585) — @firewave **[REGULAR]** — Asked to run with --enable-check-profile to see how heavy it is
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2631603772) — @steakhal — Posted profile on heavy TU SemaExpr.cpp
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2631683165) — @firewave **[REGULAR]** — Everything under 5% acceptable; top three entries should get tickets

### Respect the signature stated by the standard / common usage; anecdotal evidence weak
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#issuecomment-2585752170) — @dodicidodici — Author: anecdotal, seen in private codebase, not very common

### Run on several OSS projects (cppcheck, LLVM, curl, abseil) and post a table of results
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#issuecomment-3939055967) — @zeyi2 **[REGULAR]** — Author ran on cppcheck and clang; table with warnings/errors/crash
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#issuecomment-3979619884) — @zeyi2 **[REGULAR]** — Integration test results across abseil, cppcheck, curl

### Fix-it correctness found by self-review: wrong end iterator for execution-policy overloads
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2834371577) — @zeyi2 **[REGULAR]** — std::find(std::execution::seq,...) gives wrong fix-it (b instead of e)
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#pullrequestreview-3833394471) — @zeyi2 **[REGULAR]** — Invalid fix-it for if (int* it2 = std::find(...)) noted
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2841488227) — @zeyi2 **[REGULAR]** — Handles C++17 execution policies; first arg type ends with _policy

### Document deliberately excluded cases and rationale (ranges::search_n returns subrange)
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837875882) — @zeyi2 **[REGULAR]** — Exclude search_n on purpose: ranges version returns subrange; `if (result)` valid
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837783519) — @vbvictor **[REGULAR]** — Ranges algorithms should equal iterator algorithms; search_n for ranges exists

### Run the new check over LLVM/LLDB and report real findings
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#issuecomment-4414365413) — @localspook **[REGULAR]** — Have you run the check over the LLVM codebase?
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#issuecomment-4414450069) — @zeyi2 **[REGULAR]** — Tested on Clang codebase; no warnings
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#issuecomment-4414528028) — @kastiglione — Ran on lldb; found over 20 bugs
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#issuecomment-4415700753) — @kastiglione — Running against llvm surfaced a bug in formatv("{{ID=..")

### Check semantics must match the real library (formatv spacing, escapes, `}}`)
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3206507606) — @zwuis **[REGULAR]** — Surprised `}}` isn't an escape sequence unlike std::format
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3215438275) — @localspook **[REGULAR]** — Does formatv allow `{  0   :x}`? add tests
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3215474436) — @kastiglione — Author: formatv accepts spacing; update tests
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3198358908) — @kastiglione — Author: std::format validation at compile time; reuse unlikely
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3198938452) — @zwuis **[REGULAR]** — std::format ignores unused arguments; reuse something
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3202409098) — @kastiglione — Yes some validation reusable
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3192634832) — @EugeneZelenko **[REGULAR]** — Could validation code be reused if similar to std::format?

### Test replacement fields with no args and multiple unused args
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3212144715) — @localspook **[REGULAR]** — Loop so all unused arguments diagnosed
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3212148061) — @localspook **[REGULAR]** — Add test with replacement fields but no args
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3214251151) — @localspook **[REGULAR]** — Outermost if can be removed
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3214254462) — @localspook **[REGULAR]** — Simplify with SmallBitVector

### Run on large codebase (llvm-project) and attach results; investigate false positives
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2950170610) — @carlosgalvezp **[REGULAR]** — Asked if run on llvm-project for FPs
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2954060651) — @denzor200 **[REGULAR]** — Posted full run log; no FP at first sight
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2206109628) — @denzor200 **[REGULAR]** — Author found false positive in llvm AArch64LegalizerInfo.cpp
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#issuecomment-2729734197) — @firewave **[REGULAR]** — Post-merge: FPs in templates, enums seen on real code
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#issuecomment-2757569780) — @firewave **[REGULAR]** — Warnings correct; exposed real behavior change

### Code patterns that are valid and should not warn (e.g. unary plus cast)
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1966797289) — @firewave **[REGULAR]** — Magic pattern `+v` should not trigger warning
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1966858954) — @carlosgalvezp **[REGULAR]** — Valid pattern; tool should not warn; mention in docs
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1962560944) — @HerrCai0907 **[REGULAR]** — Real projects define u8/i8 as integers in logging

### Know real-world impact (pre-existing codebases using type aliases)
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1962573190) — @HerrCai0907 **[REGULAR]** — Unary plus is magic and relies on knowledge of spec

### Test mixed/complex input like `#if defined(a) && defined(b)`
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#issuecomment-3037237205) — @carlosgalvezp **[REGULAR]** — Asks behaviour for `defined(foo) && defined(bar)`
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#issuecomment-3038691266) — @localspook **[REGULAR]** — Author explains rewrite won't produce invalid syntax
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187430206) — @vbvictor **[REGULAR]** — Add tests: spaces around parens, nested defined, multiple words
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2188156067) — @localspook **[REGULAR]** — Some of those are invalid syntax; added tests for rest

### Do not break builds: link deps; verify with buildbots
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3119808772) — @ronlieb — Buildbot failures after landing; asks for revert and fix
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3121867999) — @mgorny — Gentoo: 944 test failures after landing
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3122028885) — @mgorny — Confirmed PR 150769 fixes link issue

### Expect system-header false positives; verify with --system-headers and test
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2276081254) — @balazske — Author added ignored-function option for FPs from xmmintrin.h
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2276570988) — @carlosgalvezp **[REGULAR]** — Skip warnings in system headers; try rebasing on patch 151035
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2276772149) — @vbvictor **[REGULAR]** — Warnings only with --system-headers; use unless(isExpansionInSystemHeader())

### Ignore char/u8 byte-buffer types by default to avoid FPs
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2285570444) — @PiotrZSL **[REGULAR]** — char*/u8* buffers produce huge number of false positives
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#pullrequestreview-3132741243) — @PiotrZSL **[REGULAR]** — Ignore char/u8* by default; support typedefs
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3210504631) — @balazske — Author: ignore all char-sized types like void*

### Run on LLVM trunk and inspect results; ignore overloaded/virtual cases that break call sites
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3678031059) — @irishrover — Author posts patch from running on LLVM trunk
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#pullrequestreview-3601352343) — @vbvictor **[REGULAR]** — Real LLVM run shows drawback: overloaded getArcana returns; need options
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3678548716) — @irishrover — Author: ignore overloaded functions like virtual
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3678595185) — @vbvictor **[REGULAR]** — Not always overloaded; other pattern in LLVM
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3678885772) — @irishrover — Suppress by wrapping in std::string(...)
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3651841216) — @irishrover — Added checks for virtual/override methods to ignore
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2626611684) — @zwuis **[REGULAR]** — isVirtual() enough; isOverride unneeded

### Test real-world downstream codebases (Chromium) and keep mocks mimicking it
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2642144171) — @irishrover — Applied to Chromium: types differ from basic_string<...>
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2645007712) — @vbvictor **[REGULAR]** — Add separate test with mocks mimicking Chromium stdlib behavior
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#pullrequestreview-3610161896) — @vbvictor **[REGULAR]** — Changes requested about Chromium strings; reviewer time limited

### Fix may not compile at call sites: document the limitation and how to fix
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2642166307) — @irishrover — Godbolt shows no viable conversion error at call site
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702324688) — @vbvictor **[REGULAR]** — Doc: fixed code may not compile; preferably convert receiver
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702324850) — @vbvictor **[REGULAR]** — Please show how can it be fixed
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2640890285) — @vbvictor **[REGULAR]** — What are cases where code incorrect? Cover in tests

### Dangling reference/UB when fix-it returns view of temporary
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637938662) — @denzor200 **[REGULAR]** — `return std::string()` as string_view looks like UB
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637953804) — @irishrover — Compiler errors on local temporary; empty case not UB
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3681240988) — @vbvictor **[REGULAR]** — Explicit construction cannot be string_view; TODO and document suppression
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702390843) — @irishrover — Explicit std::string("") should not be fixed; runtime error
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2705819148) — @vbvictor **[REGULAR]** — Any explicit std::string("") return means check shouldn't fire
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2620233154) — @vbvictor **[REGULAR]** — Not all returns are literals: mixed returns must not warn

### Think about false positives from mutation of by-reference parameters
- [PR #179882 (open)](https://github.com/llvm/llvm-project/pull/179882#issuecomment-3860578909) — @vbvictor **[REGULAR]** — op = newOp() inside function makes by-value suggestion misleading

### Safety cases a check must handle: lifetime extension, dangling refs, structured bindings, name conflicts
- [PR #182005 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/182005#issuecomment-3920906660) — @hjanuschka — Competing PR handles lifetime extension, dangling reference prevention, structured bindings, name conflicts

## 4. Options and configurability

### Add options only when needed; document them well; or remove
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376432855) — @PiotrZSL **[REGULAR]** — Option may not be needed or should be described better
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1377001581) — @daltairwalter — Author considers removing DiagnosticLevel if clang-tidy has similar concept

### Provide IgnoreMacros and StrictMode style options; follow existing option naming (StrictMode semantic)
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#issuecomment-1868370709) — @PiotrZSL **[REGULAR]** — Issues in gtest; add IgnoreMacros option like other checks
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#issuecomment-1871334789) — @PiotrZSL **[REGULAR]** — StrictMode: true detects more, false less; common naming across checks
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#issuecomment-1868461410) — @PiotrZSL **[REGULAR]** — Both IgnoreMacros and StrictMode(false) could be needed

### Make risky fix-its opt-in via an option; default warn only
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2077634628) — @carlosgalvezp **[REGULAR]** — Make fix-it opt-in via option
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2159881389) — @carlosgalvezp **[REGULAR]** — Fix opt-in; warn by default

### Prefer simple option formats and document defaults correctly
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1589712388) — @5chmidti **[REGULAR]** — Use simpler `a;b;c` list format in CheckOptions
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1589697782) — @5chmidti **[REGULAR]** — Doc `extra` wrong: giving option replaces default absl::StrFormat
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1938535606) — @EugeneZelenko **[REGULAR]** — Use single back-ticks for option names/values; default doc
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1938535635) — @EugeneZelenko **[REGULAR]** — Doc defaults formatting for option list
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1442292612) — @PiotrZSL **[REGULAR]** — Option values use single backtick: `false` not ``false``
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376374394) — @EugeneZelenko **[REGULAR]** — See other docs for option examples

### Provide option for extra std-like algorithms (llvm::find), default stl only; document default empty string
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837795261) — @vbvictor **[REGULAR]** — Make option to add other std-like algorithms; default long list of stl
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2841213103) — @zeyi2 **[REGULAR]** — Author added ExtraAlgorithms
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2841536605) — @EugeneZelenko **[REGULAR]** — Doc wording for range-based algorithms
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2841540830) — @EugeneZelenko **[REGULAR]** — Please also add default is empty string
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2841479021) — @zeyi2 **[REGULAR]** — Heuristic for custom algorithms for accurate fix-its
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r3065576436) — @vbvictor **[REGULAR]** — Option name should spell it's for iterator algorithms
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r3178198786) — @zeyi2 **[REGULAR]** — Option also heuristically detects range-based algorithms

### Parse list options with utils::options::parseStringList; use const StringRef members; fully-qualified names
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3211922625) — @localspook **[REGULAR]** — const StringRef AdditionalFunctions
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3211955949) — @localspook **[REGULAR]** — There is utils::options::parseStringList
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3211990854) — @localspook **[REGULAR]** — Functions can be std::vector directly
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3214259564) — @localspook **[REGULAR]** — Reorder to avoid extra vector; functions should be fully qualified
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3215094086) — @kastiglione — Should `::` be added to user functions?
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3215402488) — @localspook **[REGULAR]** — Don't silently rewrite what user wrote; mix OK; motivation for qualifying
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3215460618) — @kastiglione — Author's hasAnyName understanding
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3215979989) — @localspook **[REGULAR]** — hasAnyName uses unqualified matching only if all names unqualified
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3216172717) — @kastiglione — Author concedes

### Document option syntax; default; option values in single backticks
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3192664896) — @EugeneZelenko **[REGULAR]** — Option description not language constructs; single backticks
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3192668329) — @EugeneZelenko **[REGULAR]** — Example wording
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3192670453) — @EugeneZelenko **[REGULAR]** — Default is empty string
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3192674272) — @EugeneZelenko **[REGULAR]** — YAML format not described for individual options
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3206480737) — @EugeneZelenko **[REGULAR]** — Option values in single back-ticks

### StrictMode semantics: true = more findings; name options accordingly
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2120802414) — @vbvictor **[REGULAR]** — Use generic name StrictMode; default true
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2120803922) — @vbvictor **[REGULAR]** — StrictMode default should be true
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2150134713) — @PiotrZSL **[REGULAR]** — StrictMode should give more findings when true; rename or invert
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2950147910) — @vbvictor **[REGULAR]** — Off-by-default StrictMode excludes side-effect fix-its

### IgnoreMacros option for warnings on macro code
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2146997204) — @vbvictor **[REGULAR]** — Don't warn on macros; unfixable if from third-party; add IgnoreMacros
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2148841620) — @denzor200 **[REGULAR]** — Author introduces IgnoreMacros
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2190948137) — @5chmidti **[REGULAR]** — Add tests where IgnoreMacros used

### Let user choose cast type for fix-its; sane default
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961781757) — @carlosgalvezp **[REGULAR]** — Implicit promotions banned in MISRA; use static_cast<int> or option for type
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1963467121) — @carlosgalvezp **[REGULAR]** — Let user decide type; default unsigned int; some guidelines require std::int32_t
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1966859111) — @carlosgalvezp **[REGULAR]** — Cast to int best compromise; add option later if needed
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1967046397) — @HerrCai0907 **[REGULAR]** — Option already added
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1966798143) — @firewave **[REGULAR]** — Suggest int; keep coding-guideline agnostic; <cstdint> include is intrusive
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1963451550) — @whisperity **[REGULAR]** — int vs unsigned int pitfalls when sizeof(char)==sizeof(int)
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1963533759) — @HerrCai0907 **[REGULAR]** — Cast unsigned char to unsigned int, signed to int

### Avoid options that let users silence UB; prefer NOLINT with justification
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2274332222) — @carlosgalvezp **[REGULAR]** — Remove option; easily abused; use big NOLINT with comment
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2274496580) — @vbvictor **[REGULAR]** — Other options make sense: types in many places; function names unique

### Option documented with default value and semicolon-list syntax
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2273850597) — @EugeneZelenko **[REGULAR]** — Please add default value; same for other options
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2273851815) — @EugeneZelenko **[REGULAR]** — Wording for semicolon-separated list option
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2282551790) — @EugeneZelenko **[REGULAR]** — Describe `;` separated pairs with example
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2359735830) — @EugeneZelenko **[REGULAR]** — Default value of the option is an empty string

### Warn on malformed option values (odd-sized pair list)
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2836168321) — @zwuis **[REGULAR]** — Emit warning if list size odd; see PR 173669

### Regex-based options: precompile regexes, document matching semantics
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2284635026) — @steakhal — Reuse regex objects; or single regex for quick bail out
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2284642650) — @steakhal — struct prefix not accepted; surprising to users
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2285533048) — @balazske — Author will document; S1 matches inside string
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2285547814) — @balazske — Author: can pre-construct Regex objects
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3191716992) — @balazske — Single option of type pairs; more flexible
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3213785361) — @balazske — Ignore list will match type names as written, whole-word regex

### Don't have two near-identical options; one StrictMode/UnsafeMode
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2777595046) — @vbvictor **[REGULAR]** — 2 options overwhelming; what precise difference?
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2815632171) — @denzor200 **[REGULAR]** — Author: different purposes
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2835794139) — @zwuis **[REGULAR]** — Option for fix-its adding parens: could always add parens, remove option
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875346944) — @5chmidti **[REGULAR]** — +1; adding parens better choice

### Option docs concise
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524773766) — @localspook **[REGULAR]** — More concise wording for option
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524775590) — @localspook **[REGULAR]** — Option wording suggestion for macros

### Options for custom types: use full class names and a map rather than long if chains
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702279419) — @vbvictor **[REGULAR]** — Support any string/string_view class via full-class-name map
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2705709400) — @vbvictor **[REGULAR]** — Use static StringMap lookup for readability
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2678846732) — @irishrover — StringSwitch doesn't fit
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2678536070) — @zeyi2 **[REGULAR]** — StringSwitch question; later withdrawn
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3666889964) — @irishrover — Author TODO: rename and add options in next PR
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3663888644) — @irishrover — Author proposes merging first, options in follow-ups
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3664098459) — @vbvictor **[REGULAR]** — Reviewer agrees to land minimal version

### Option docs: defaults last sentence; table format; no excessive default values
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2639247406) — @vbvictor **[REGULAR]** — Default should be last sentence
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2639255438) — @vbvictor **[REGULAR]** — Trim default list to to_string family; omit braces
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2638336418) — @EugeneZelenko **[REGULAR]** — Regex example wording
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2638336822) — @EugeneZelenko **[REGULAR]** — Default wording
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2678742550) — @EugeneZelenko **[REGULAR]** — Default wording suggestion
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2678742867) — @EugeneZelenko **[REGULAR]** — Default map wording
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2678761263) — @EugeneZelenko **[REGULAR]** — Value is hard to read; replace with table
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2678771987) — @EugeneZelenko **[REGULAR]** — Replace default text with two-column table
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2679156907) — @EugeneZelenko **[REGULAR]** — Table suggestion for map option
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2679157025) — @EugeneZelenko **[REGULAR]** — Please convert default to table
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2649568774) — @zwuis **[REGULAR]** — Duplicate default value

### Option docs: qualified vs unqualified name matching must be documented
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637946340) — @denzor200 **[REGULAR]** — Qualified function name e.g. namespace::Function
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637946572) — @denzor200 **[REGULAR]** — Against only function name
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637964202) — @irishrover — Docs say qualified name can also be matched
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637946171) — @denzor200 **[REGULAR]** — `every function with suffix`?

### Offer an option for custom function families (e.g., other printf functions)
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2841814622) — @EugeneZelenko **[REGULAR]** — Add option to specify custom functions in the family

### Option docs show default
- [PR #179882 (open)](https://github.com/llvm/llvm-project/pull/179882#discussion_r2961692903) — @EugeneZelenko **[REGULAR]** — Option doc default ``::mlir::Op``

## 5. AST matcher idioms, language-mode guards, traversal mode, performance

### Ignore implicit code with TK_IgnoreUnlessSpelledInSource; implement getCheckTraversalKind
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435208799) — @PiotrZSL **[REGULAR]** — Ignore implicit code with TK_IgnoreUnlessSpelledInSource
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579844550) — @PiotrZSL **[REGULAR]** — Ignore implicit code with TK_IgnoreUnlessSpelledInSource
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r1912736882) — @PiotrZSL **[REGULAR]** — Exclude implicit code for speed; also consider system code
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r1913507508) — @PiotrZSL **[REGULAR]** — Use TK_IgnoreUnlessSpelledInSource or isUserProvided; isExpansionInSystemHeader for system headers
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r2159277716) — @5chmidti **[REGULAR]** — Move traversal kind selection into getCheckTraversalKind

### Override isLanguageVersionSupported; limit C++-only checks
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579553326) — @EugeneZelenko **[REGULAR]** — Please add isLanguageVersionSupported
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435252639) — @PiotrZSL **[REGULAR]** — Limit check to C++ only; look at other checks

### Use precise matchers (hasOverloadedOperatorName, cxxOperatorCallExpr) not hasName/callExpr
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579840404) — @PiotrZSL **[REGULAR]** — Use hasOverloadedOperatorName and cxxOperatorCallExpr

### Check LangOptions (e.g. exceptions enabled) before warning
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579844123) — @PiotrZSL **[REGULAR]** — Verify exceptions enabled via LangOptions; maybe attach fix to note

### Handle type aliases/typedefs with canonical types in matchers
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1442289854) — @PiotrZSL **[REGULAR]** — Test `using VOID = void`; may need hasCanonicalType

### Use ExprSequence / existing utilities for ordering analysis
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1938802457) — @PiotrZSL **[REGULAR]** — Use ExprSequence like bugprone-use-after-move
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1938965333) — @steakhal — Author: predicate used to sort findings for determinism and notes

### Check performance impact; exclude system headers
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r1912736882) — @PiotrZSL **[REGULAR]** — Exclude implicit and system code for speed

### Match std algorithms with isInStdNamespace; handle CPO/niebloids; add comment on matcher
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837785873) — @vbvictor **[REGULAR]** — std:: in names; double check with isInStdNamespace
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837789261) — @vbvictor **[REGULAR]** — What does cpo mean?
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837885340) — @zeyi2 **[REGULAR]** — CPO = Customization Point Object
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837890231) — @vbvictor **[REGULAR]** — Known as niebloids; comment full CPO name

### Use assert / llvm_unreachable for exhaustive binding dispatch
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837788817) — @vbvictor **[REGULAR]** — assert; assert matched algoCall or cpo
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837791276) — @vbvictor **[REGULAR]** — if/else-if/llvm_unreachable

### Push conditions into matchers (hasAncestor, optionally(hasParent), getNumParams)
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837791596) — @vbvictor **[REGULAR]** — Check getNumParams()==0 in matchers
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2854534806) — @zwuis **[REGULAR]** — Use AST matcher with optionally(hasParent(...)) for condition var
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2907787347) — @vbvictor **[REGULAR]** — Use hasAncestor(ignoringParen(unaryOperator !)) so getParentLogicalNot unnecessary
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r3065648489) — @vbvictor **[REGULAR]** — Use optionally(hasParent) in matchers and bail
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2836426115) — @zeyi2 **[REGULAR]** — Author: getParents maybe; improve later

### Compare canonical types to see types distinct
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2860876005) — @vbvictor **[REGULAR]** — Compare canonical types

### Check isIdentifier() before getName on possibly unnamed decls
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2860883932) — @vbvictor **[REGULAR]** — Could it be unnamed? check isIdentifier()

### Use isa<DeclRefExpr, MemberExpr>
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2854585794) — @zwuis **[REGULAR]** — isa<DeclRefExpr,MemberExpr>(InnerRange)

### Use optional return value to encode tri-state results
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2841439679) — @zeyi2 **[REGULAR]** — Author: optional gives 3 states: no warning, warning only, fix-its

### Move parameter count/generic-lambda conditions into custom AST matchers; merge related matchers
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3035623293) — @5chmidti **[REGULAR]** — Move these into matchers
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4187336670) — @OmarAzizi — Author moved checks to custom matchers and added TK_IgnoreUnlessSpelledInSource
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3036391158) — @localspook **[REGULAR]** — Merge matchers into one hasRedundantParens
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3054443190) — @unterumarmung **[REGULAR]** — Shouldn't this be an AST matcher?
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3054624706) — @OmarAzizi — Moved into matcher
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3059629646) — @vbvictor **[REGULAR]** — Make a custom AST_MATCHER
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3042855600) — @localspook **[REGULAR]** — Redundant isGenericLambda conditions

### Set TK_IgnoreUnlessSpelledInSource
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3035639646) — @5chmidti **[REGULAR]** — Make traversal kind IgnoreUnlessSpelledInSource
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3473891781) — @zwuis **[REGULAR]** — Set traversal kind to TK_IgnoreUnlessSpelledInSource instead

### Use FunctionTypeLoc for paren locations instead of manual lexing
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3036015057) — @localspook **[REGULAR]** — getFunctionTypeLoc gives getLParenLoc/getRParenLoc
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3042769181) — @localspook **[REGULAR]** — Reuse RParenLoc already known

### Use lexer utils (findNextTokenSkippingComments) and factor out optional checks
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3059641691) — @vbvictor **[REGULAR]** — Use lexer::utils::findNextTokenSkippingComments
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3048536382) — @localspook **[REGULAR]** — Factor out `if (!NextTok) return;`
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3048522891) — @localspook **[REGULAR]** — Simplify: !CPlusPlus23 && NextTok not l_brace
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3060069083) — @localspook **[REGULAR]** — Macro-start check can be removed; only parameter list matters

### Semantics of attributes before/after parens: don't warn when attribute follows parens
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3043488272) — @localspook **[REGULAR]** — Attributes after parens have different semantics; examples
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3047275424) — @OmarAzizi — Author couldn't compile test with real attributes
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3047753963) — @localspook **[REGULAR]** — Test with empty attributes [[]]
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3048352439) — @OmarAzizi — Added 4 tests with [[]]

### assert on matcher bindings; argumentCountAtLeast; avoid redundant ast_matchers:: qualifier
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3193176426) — @zwuis **[REGULAR]** — assert(Call); use argumentCountAtLeast
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3193179100) — @zwuis **[REGULAR]** — Use assert; expect matcher works
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3206516595) — @zwuis **[REGULAR]** — Redundant ast_matchers::
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3210753055) — @kastiglione — Author: needed to disambiguate isTemplateInstantiation; other checks do too

### TK_IgnoreUnlessSpelledInSource can hide variadic-template instantiation diagnostics
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3193210161) — @zwuis **[REGULAR]** — Can we set traversal kind to TK_IgnoreUnlessSpelledInSource?
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3217143921) — @zwuis **[REGULAR]** — Traversal kind prevents matching in template instantiations; example

### Use templateArgumentCountIs, hasArgument(1, anyOf()), hasTemplateArgument(Loc) in matchers
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3304961495) — @zwuis **[REGULAR]** — Use hasArgument(1, anyOf(...))
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3304977466) — @zwuis **[REGULAR]** — Use templateArgumentCountIs matcher
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3473906990) — @zwuis **[REGULAR]** — Use hasTemplateArgument/hasTemplateArgumentLoc to filter element types
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3305044128) — @zwuis **[REGULAR]** — Make it an AST matcher; use equalsBoundNode
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3473854361) — @zwuis **[REGULAR]** — Duplicate of funcHasSingleArrayDeleteBody; compose matchers
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3473819476) — @zwuis **[REGULAR]** — Add anonymous namespaces around matchers

### assert on matcher bindings
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3304968504) — @zwuis **[REGULAR]** — Use assert; check() only called if matcher matches

### Reuse helpers from similar existing check (bugprone-smart-ptr-array-mismatch) instead of copy-paste
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344368275) — @unterumarmung **[REGULAR]** — Reuse functionality from bugprone-smart-ptr-array-mismatch, not copy
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344355297) — @unterumarmung **[REGULAR]** — Function does too much; use TemplateSpecializationTypeLoc as bugprone does
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3432163715) — @Styx-T — Author asks about extracting duplicated helper into ASTUtils.h

### Use getCheckTraversalKind explicitly
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2150123109) — @PiotrZSL **[REGULAR]** — Add getCheckTraversalKind to explicitly state expectation

### Avoid getParents (slow) — prefer matchers; hasParent vs hasAncestor with implicit casts
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2150112824) — @PiotrZSL **[REGULAR]** — getParents is slow; could be a matcher
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2132735854) — @vbvictor **[REGULAR]** — Does hasParent suffice vs ancestor search?
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2148838907) — @denzor200 **[REGULAR]** — hasParent can't work: parent is ImplicitCastExpr
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2148839352) — @denzor200 **[REGULAR]** — Fixed hasAncestor corner case ignoring implicit casts
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2190867269) — @5chmidti **[REGULAR]** — Check node type; IgnoreImplicit; cleaner and cheaper

### Use getDesugaredType/canonical types for type checks
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2205844189) — @5chmidti **[REGULAR]** — Use getDesugaredType e.g. container value_types
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961678095) — @PiotrZSL **[REGULAR]** — Use isSpecificBuiltinType(SChar/UChar)

### Support C where applicable (language mode)
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2120839353) — @vbvictor **[REGULAR]** — Could this check also be for pure C?

### Match spelled operator tokens (bitor vs bar): replace based on spelling vs opcode
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2190889973) — @5chmidti **[REGULAR]** — Replace based on operator not text
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2191842976) — @denzor200 **[REGULAR]** — Author: `|` and `bitor` need different replacements

### Use NamedDecl with %select rather than getNameAsString in diag
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2150103593) — @PiotrZSL **[REGULAR]** — Return NamedDecl and use %select; getNameAsString may fail

### Declare supported language versions precisely (C, C++ , ObjC) in isLanguageVersionSupported
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2183030880) — @EugeneZelenko **[REGULAR]** — Please add isLanguageVersionSupported
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187297163) — @EugeneZelenko **[REGULAR]** — Language versions should be those where syntax is valid
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187310223) — @localspook **[REGULAR]** — No LangOptions member for "any C mode"
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187352050) — @localspook **[REGULAR]** — Should it just return true?
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187424650) — @vbvictor **[REGULAR]** — `return true` would match ObjC; current one correct
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2188218875) — @localspook **[REGULAR]** — Author asks to extend to ObjC and return true
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2188669732) — @vbvictor **[REGULAR]** — Similar checks return true; go with true

### Guard language-dependent features (C23/C++23 elifdef) with LangOptions
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2188670209) — @vbvictor **[REGULAR]** — Check C23 || CPlusPlus23 for elifdef

### Test across all standards using check_clang_tidy -std list
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187414049) — @vbvictor **[REGULAR]** — Can list multiple standards in one line
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187419383) — @vbvictor **[REGULAR]** — c17 missing in std list

### RewriteRule/Transformer: macro rewrites need EditGenerator to warn without fixing
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2217784497) — @jpienaar — Macro case matches but rewrite not attempted; noopEdit flags it
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2226579991) — @vbvictor **[REGULAR]** — Skip rewrite in macros in v1
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2227793642) — @jpienaar — Redo as EditGenerator so macros only warned

### Limit check to the language standard it needs via isLanguageVersionSupported
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1863231217) — @carlosgalvezp **[REGULAR]** — Limit this check to C++20
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1863720857) — @EugeneZelenko **[REGULAR]** — Please add isLanguageVersionSupported
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864212931) — @5chmidti **[REGULAR]** — Do it in isLanguageVersionSupported, not in registerMatchers (see TypeTraitsCheck)
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2823041250) — @EugeneZelenko **[REGULAR]** — Doc: "This check is enabled for C++20 or later"
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2913335939) — @vbvictor **[REGULAR]** — Test file name `c++20-or-later`

### Explain and evaluate TK_IgnoreUnlessSpelledInSource impact on templates
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#pullrequestreview-2470883935) — @5chmidti **[REGULAR]** — Work with uninstantiated templates and use TK_TraversUnlessSpelledInSource; matcher example
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#pullrequestreview-2480154274) — @HerrCai0907 **[REGULAR]** — Try setting traversal mode to avoid implicit cast noise
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-2519524012) — @hjanuschka — Author: tried it, breaks template cases
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#pullrequestreview-2485996089) — @5chmidti **[REGULAR]** — Explains what the traversal kind does and performance/readability impact
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#pullrequestreview-2516489481) — @5chmidti **[REGULAR]** — Could implement with unless-spelled mode; adds matchers; follow-up OK; correctness improvements for instantiations
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-2560173824) — @5chmidti **[REGULAR]** — Need dependent-case matchers (cxxDependentScopeMemberExpr) when skipping instantiations

### Do not use recursive visitors for patterns a matcher can express; avoid false positives
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1867218499) — @5chmidti **[REGULAR]** — Visitor overkill and false positives; check in matcher

### Bind and compare subexpressions to the same object (equalsBoundNode / areStatementsIdentical)
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1874052338) — @5chmidti **[REGULAR]** — Constrain on-object to span; avoid other.size() - n
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1880731443) — @5chmidti **[REGULAR]** — Use utils::areStatementsIdentical; examples in other checks

### Put cheap matchers first (argumentCountIs)
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1881137958) — @5chmidti **[REGULAR]** — argumentCountIs should be first in cxxMemberCallExpr matcher

### Don't redo what the matcher type guarantees (Call is already CXXMemberCallExpr)
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1867220333) — @5chmidti **[REGULAR]** — Call is already a CXXMemberCallExpr
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1867220998) — @5chmidti **[REGULAR]** — Same as above

### Merge duplicate branches and bind to same name
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1881150054) — @5chmidti **[REGULAR]** — Two ifs identical except which function; bind to same name and compare args
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1874056364) — @5chmidti **[REGULAR]** — Can't enter LastCall inside FirstCall; return at end

### Consider alternative idioms (size via std::size/ranges::size)
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1870295038) — @5chmidti **[REGULAR]** — Size could be taken via std::ranges::size

### Use assert for invariants
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1870427500) — @HerrCai0907 **[REGULAR]** — Can be assert
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2913343962) — @vbvictor **[REGULAR]** — use assert()

### Check pattern variants (subspan(size()-n, n))
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2863706928) — @zeyi2 **[REGULAR]** — Can we also support subspan(s.size()-n, n)?
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2823236727) — @hjanuschka — Author: size_bytes() isn't equivalent for non-byte types

### Run in C++ too, or explicitly limit to C via LangOpts; document it
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2274326005) — @carlosgalvezp **[REGULAR]** — Check should also be active in C++; include C++ tests
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2276041093) — @balazske — Author: in C++ C-style cast discouraged; other check
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2278883943) — @vbvictor **[REGULAR]** — Add Limitations that check doesn't run on C++, like const-correctness
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2285560687) — @PiotrZSL **[REGULAR]** — If limiting to C, check Cplusplus flag
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2285558899) — @PiotrZSL **[REGULAR]** — No point to mention, check is for C
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2333223537) — @NagyDonat **[REGULAR]** — Reasoning belongs in a source comment, not docs
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2333705538) — @NagyDonat **[REGULAR]** — Remove from docs; keep reasoning as source comment
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2333690645) — @balazske — Author: Limitations section has no useful content
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2333874558) — @balazske — Check runs on any non-C++ code; ObjC unsure

### Put filtering conditions inside AST matchers for readability and speed
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2274421420) — @vbvictor **[REGULAR]** — Should be placed inside AST matchers for readability and speedup
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2869516175) — @zwuis **[REGULAR]** — Could use unless(equalsBoundNode(...)) in matchers
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2285552391) — @PiotrZSL **[REGULAR]** — Existing matcher in utils/Matchers.h
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2293245429) — @balazske — Author: pairs must be matched pair-wise

### Use assert for guaranteed bindings; remove unused bindings
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2274451998) — @vbvictor **[REGULAR]** — Both expected to match; assert
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2836164086) — @zwuis **[REGULAR]** — Unused binding; ditto ToPointee

### Consider traversal kind explicitly (TK_IgnoreUnlessSpelledInSource)
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#pullrequestreview-3132741243) — @PiotrZSL **[REGULAR]** — Consider TK_IgnoreUnlessSpelledInSource explicitly
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3211123023) — @balazske — Author: CStyleCastExpr never implicit; unneeded?

### Use getCanonicalType (faster) when typedefs don't matter
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2536915308) — @zwuis **[REGULAR]** — What about getCanonicalType()?
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2626386662) — @zwuis **[REGULAR]** — We don't care about typedefs; getCanonicalType faster
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2547230232) — @denzor200 **[REGULAR]** — Author needs to understand Desugared vs Canonical type
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2700757526) — @denzor200 **[REGULAR]** — Author removed getDesugaredType calls after redesign

### Move logic into matchers; avoid getParents; avoid isBooleanBitwise helper
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2540236095) — @zwuis **[REGULAR]** — Write matchers to remove assignsToBoolean
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2536995401) — @zwuis **[REGULAR]** — Can we do this check in check()?
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2543950367) — @zwuis **[REGULAR]** — Add unless(hasParent(binaryOperator(...))) to matcher
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2548372642) — @zwuis **[REGULAR]** — Bind root; do compound assignment check in check()
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2651414288) — @denzor200 **[REGULAR]** — Get rid of getParents; match stmt(ignoreParens(binaryOperator()))
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2700760057) — @denzor200 **[REGULAR]** — Removed isBooleanBitwise; matcher provides it
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2543681288) — @denzor200 **[REGULAR]** — TK_IgnoreUnlessSpelledInSource can't match implicitCastExpr; need rework
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2543670993) — @denzor200 **[REGULAR]** — Can't move compound assignment check; recursive traversal
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2547305280) — @denzor200 **[REGULAR]** — Question about excluding comma operator

### Match full canonical type; use getCanonicalType/getUnqualifiedDesugaredType
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2626507299) — @zwuis **[REGULAR]** — Use getCanonicalType: faster, don't care about typedefs
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628744645) — @vbvictor **[REGULAR]** — Apply hasType only in hasReturnValue; hasCanonicalType
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2645007712) — @vbvictor **[REGULAR]** — Use getUnqualifiedDesugaredType producing basic_string<...>
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628742930) — @vbvictor **[REGULAR]** — Can `Type == "wchar_t"` be used?
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637132318) — @irishrover — == not enough; various string types
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637257342) — @irishrover — Type is long string with basic_string_view forms

### Handle redeclarations via redecls()
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2626530780) — @zwuis **[REGULAR]** — Use Decl::redecls(); functions can be redeclared after definition
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2631394410) — @irishrover — Message once; fix-hints for each redecl

### Use dedicated matchers (cxxConversionDecl) instead of hand-checks
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637414758) — @vbvictor **[REGULAR]** — Use cxxConversionDecl matcher

### Recurse into nested statements for return analysis; reuse util patterns
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2653608251) — @vbvictor **[REGULAR]** — Need recursive traversal; use logic like allDeclRef

### Template handling: set TK_IgnoreUnlessSpelledInSource; drop isTemplateInstantiation
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#pullrequestreview-3587038514) — @zwuis **[REGULAR]** — Template instantiation test; consider traversal kind
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637421352) — @vbvictor **[REGULAR]** — Override getCheckTraversalKind; remove isTemplateInstantiation matchers
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628700868) — @vbvictor **[REGULAR]** — Avoid messages and fixes on template strings; if constexpr

### Lambdas inside matched function: return in lambda must not count
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2620251566) — @vbvictor **[REGULAR]** — Does lambda return match?
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2624298963) — @irishrover — Author: lambda not matched; TODO added
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628870965) — @vbvictor **[REGULAR]** — Test lambda with unsafe returns and outer safe literal

### If constexpr branches with local string returns
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628872574) — @vbvictor **[REGULAR]** — Dangerous case: if constexpr with local std::string

### Skip no-op replacements (empty return type range)
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637419673) — @vbvictor **[REGULAR]** — Check getReturnTypeSourceRange not empty
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2705814854) — @vbvictor **[REGULAR]** — Current implementation produces fixes {} -> {}

### Check applies to C: avoid isLanguageVersionSupported restriction that excludes C; match std:: and global names
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2839886778) — @zeyi2 **[REGULAR]** — sprintf in standard C library; check should support C
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2847904455) — @EugeneZelenko **[REGULAR]** — This check should be valid for C
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2848139288) — @ThanSin02426 — Author removed override; defaulting to all modes
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2848188518) — @EugeneZelenko **[REGULAR]** — Need to add isLanguageVersionSupported
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2848290051) — @ThanSin02426 — No generic C flag in LangOptions; return true option
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2848364282) — @EugeneZelenko **[REGULAR]** — Method usually inlined; applicable to ObjC?
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2848414443) — @ThanSin02426 — Author: valid in ObjC and ObjC++
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2839933588) — @zeyi2 **[REGULAR]** — hasAnyName("::sprintf","::std::sprintf") to match std::
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2839996366) — @ThanSin02426 — Author updated matcher

## 6. Diagnostic message wording

### Diagnostics start lowercase, no trailing period
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1709035847) — @PiotrZSL **[REGULAR]** — Warnings should start with lower caps
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579847882) — @PiotrZSL **[REGULAR]** — Keep diagnostic lower case, no period at end

### Diagnostic should describe the problem precisely
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435208595) — @PiotrZSL **[REGULAR]** — Message should say void expression returned, not void type
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435247881) — @PiotrZSL **[REGULAR]** — Consider "return statement within a void function should not have a specified return value"
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r2159282954) — @5chmidti **[REGULAR]** — Wording suggestion for clarity of why check fires
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#pullrequestreview-1794717128) — @PiotrZSL **[REGULAR]** — Think about check name and warning message

### Avoid unnecessary custom diagnostics/noise
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376439543) — @PiotrZSL **[REGULAR]** — Not needed for check to work; remove custom diagnostic
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#pullrequestreview-2227313625) — @PiotrZSL **[REGULAR]** — Remove unnecessary diagnostics; harder to see what is part of check
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1709571369) — @daltairwalter — Author disagrees: diagnostics critical for check

### Use notes/underline source range to make diagnostic precise
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1589445886) — @5chmidti **[REGULAR]** — Stream getSourceRange() into diagnostic so function name is underlined
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579844123) — @PiotrZSL **[REGULAR]** — Raise note pointing to operator[] and at definitions
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582364809) — @SimplyDanny **[REGULAR]** — Wording suggestion for "unable to use" message
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582364890) — @SimplyDanny **[REGULAR]** — Wording suggestion for "use 'x' instead of 'y'"
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582202602) — @PiotrZSL **[REGULAR]** — `<< OldFunction;` should suffice
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582207077) — @mikecrowe — Author: OldFunction includes template args, producing over-specific messages
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582777580) — @mikecrowe — getIdentifier() quotes name; lit tests rely on it

### Diagnostic wording for standard algorithm used as bool
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837796855) — @vbvictor **[REGULAR]** — Message: "result of standard algorithm used as 'bool'; did ..."

### Diagnostic: short; tests may omit full message text
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3059659534) — @vbvictor **[REGULAR]** — Omit writing full diagnostic to make lines smaller

### Use diagnostic format specifiers (%s, %plural)
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3193197465) — @zwuis **[REGULAR]** — Can we use "s" format?
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3198310360) — @kastiglione — Author also used %plural

### clang-tidy diagnostics are warnings and notes (never errors); avoid redundant prefix in message
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#issuecomment-4393598593) — @kastiglione — Author asks if any diagnostic should be error
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#pullrequestreview-4249744507) — @zwuis **[REGULAR]** — clang-tidy checks always emit warnings and notes
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3206548658) — @zwuis **[REGULAR]** — Test diagnostic shows `warning: formatv() format` context
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3210789565) — @kastiglione — Removed explicit formatv() from message

### Diagnostic should name exact operator and variable to use
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2120889092) — @vbvictor **[REGULAR]** — Message should say which operator to use; unambiguous for users reading only warnings
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961082063) — @carlosgalvezp **[REGULAR]** — Remove the opening parenthesis in message
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1963451550) — @whisperity **[REGULAR]** — Prefer `unsigned int` over `unsigned` in warning

### Warnings on macros can confuse users
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2146997204) — @vbvictor **[REGULAR]** — Strange warning on macro; user can't fix

### Put the fix in the diagnostic text so users need not parse replacement
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2185874543) — @5chmidti **[REGULAR]** — Add "more concisely using 'ifdef'" to diagnostic
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187438508) — @vbvictor **[REGULAR]** — Message suggestion: "preprocessor condition can be written more concisely using '#%0'"

### Diagnostic should spell the expected form exactly
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2217471098) — @vbvictor **[REGULAR]** — Message: use 'OpType::create(builder, ...)' instead of 'builder.create<OpType>(...)'
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2227614884) — @PiotrZSL **[REGULAR]** — Test message should be 'OpType::create(builder, ...)'

### Put names from code in quotes inside diagnostics
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864218450) — @5chmidti **[REGULAR]** — Names from code in `'` inside diagnostics
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864218871) — @5chmidti **[REGULAR]** — Escape function/class names with `'`

### Use %0 placeholder for the replacement name
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1881150054) — @5chmidti **[REGULAR]** — Diag "prefer 'span::%0()' over 'subspan()'"

### Do not mention later access in message if cast alone triggers it
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#pullrequestreview-3117396571) — @vbvictor **[REGULAR]** — Message about field access misleading when no access occurs
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2285610929) — @PiotrZSL **[REGULAR]** — Don't know if only cast or access; no point mentioning access
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2290994845) — @balazske — Author: problem only when pointer used for read/write
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2333270262) — @NagyDonat **[REGULAR]** — "can lead to" already implies; no reason to speak about access

### Message: spell the preferred type and reason
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2620258081) — @vbvictor **[REGULAR]** — Message wording split suggestion
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2626516778) — @zwuis **[REGULAR]** — What is output of `<< MatchedDecl`?

## 7. Fix-it safety and correctness

### Do not rewrite via string manipulation; use tokens/source locations
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579842424) — @PiotrZSL **[REGULAR]** — Do not operate on strings; single space breaks code

### Fixes must not remove macros or touch configuration-dependent macro code
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1587835724) — @PiotrZSL **[REGULAR]** — For macros like this there should be no fixes
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1587836869) — @PiotrZSL **[REGULAR]** — No fix should be here either
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1587969348) — @PiotrZSL **[REGULAR]** — Macro can be config dependent; removing macros not good; fix in separate PR
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1587862632) — @mikecrowe — Author: PRId64 macro conversion is required behaviour for common case

### Fixes must preserve program behaviour
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579846269) — @PiotrZSL **[REGULAR]** — Rewriting map[key] to at() changes behaviour
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579844123) — @PiotrZSL **[REGULAR]** — Fix may not be perfect; attach to note
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#issuecomment-1868461410) — @PiotrZSL **[REGULAR]** — Only check returns directly in compound statements in non-strict mode to reduce impact

### Fix-it that may not compile in some template instantiations needs thought
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1624050315) — @manuel-pietsch — Template with/without at(): fix would break other instantiation

### Suppress fix-it when expression has side effects or end can't be determined; comment why
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r3324622327) — @vbvictor **[REGULAR]** — Add comment why fixit is suppressed
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2841439679) — @zeyi2 **[REGULAR]** — Empty string: not safe fix-its (side effects), warning only

### Provide clean fix-its for negation (`!it` -> `it == end`)
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2841507094) — @zeyi2 **[REGULAR]** — Helper identifies negation to provide cleaner fix-its

### Fix-it must preserve comments: remove each paren individually
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3054122956) — @unterumarmung **[REGULAR]** — Don't remove comment; remove each paren individually
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#pullrequestreview-4078027642) — @unterumarmung **[REGULAR]** — Add tests with comments before/after/between parens; fix-its still produced
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3036393220) — @localspook **[REGULAR]** — Use FixItHint::CreateRemoval({LParenLoc,RParenLoc})

### No fix-it when parens contain non-empty/macro tokens
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3054424300) — @localspook **[REGULAR]** — `[] (void) {}` may produce broken fix-it; add test
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3054453229) — @unterumarmung **[REGULAR]** — `[] (MACRO) {}` should not get fixit even if empty
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3054461408) — @unterumarmung **[REGULAR]** — Macros for LParen and RParen separately and combined

### Fix-it must produce valid code (return type matches)
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344188664) — @unterumarmung **[REGULAR]** — Fix-it results in invalid code; return type mismatch

### Fix-it must preserve comments around rewritten template arguments
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#pullrequestreview-4413260395) — @unterumarmung **[REGULAR]** — Comments before/after template arg; `A[] /*after*/`

### Fix-it safety: nested constructor contexts rewriting outer declaration
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344263835) — @unterumarmung **[REGULAR]** — Nested temporaries may rewrite outer declaration's TypeLoc

### Fix-its must not change evaluation order or side effects; gate with option
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2950106585) — @carlosgalvezp **[REGULAR]** — RHS side effects may be skipped by short-circuiting
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2950131475) — @denzor200 **[REGULAR]** — Author: check recognizes side effects
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2148896566) — @EugeneZelenko **[REGULAR]** — Doc wording for option enabling more fix-its

### Fix-it in templates problematic; omit when type comes from template
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#issuecomment-2729734197) — @firewave **[REGULAR]** — Fix-it problematic with templated type; omit

### Provide fix-its where simple (unary plus) but make them explicit casts
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961666351) — @PiotrZSL **[REGULAR]** — Could auto-fix by inserting `+`
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961781757) — @carlosgalvezp **[REGULAR]** — Unary plus obscure; use static_cast<int>
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961684421) — @PiotrZSL **[REGULAR]** — Doc alternative `std::cout << +v;`

### Do not apply fix when insert location is macro
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2146998488) — @vbvictor **[REGULAR]** — isInvalid() || isMacroID() return

### Prefer minimal text replacement over re-lexing, but consider macros
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864220101) — @5chmidti **[REGULAR]** — Replace parts directly instead of lexer; macro issue; fine as is

### Fix-it with parens: ensure precedence-safe output; don't corrupt comments in fix
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2835794139) — @zwuis **[REGULAR]** — Fix-its for a &= b | c; add parens; operator equivalence
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875371043) — @5chmidti **[REGULAR]** — Comment `/*this is an a*/` gets mangled by fix
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875346944) — @5chmidti **[REGULAR]** — Parens better choice

### Fix must not change ABI/API semantic silently: document replacement impacts
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2640894694) — @vbvictor **[REGULAR]** — Write hint as regular documented behaviour not hint
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702268468) — @vbvictor **[REGULAR]** — Doc rewrite: constructed std::string from literal
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702274566) — @vbvictor **[REGULAR]** — To prevent diagnostic wrap literal with std::string(...)

## 8. Macros, templates, system headers, implicit code

### Test and handle macros: name, arguments, whole call behind macro
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582203826) — @PiotrZSL **[REGULAR]** — Add tests with macros, when part of call is behind macro
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582229384) — @mikecrowe — Author added tests; check sees through macro for call and argument
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1587969348) — @PiotrZSL **[REGULAR]** — Add also test where everything is under macro
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579842423) — @PiotrZSL **[REGULAR]** — May not work with macros
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579858850) — @PiotrZSL **[REGULAR]** — Tests: operator behind macro, argument behind macro, object behind macro
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#issuecomment-1868370709) — @PiotrZSL **[REGULAR]** — gtest macros produce many hits; add IgnoreMacros

### Handle implicit code and system headers
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r1913507508) — @PiotrZSL **[REGULAR]** — Use isExpansionInSystemHeader / TK_IgnoreUnlessSpelledInSource

### Test templates, derived classes, typedef'd types
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579858850) — @PiotrZSL **[REGULAR]** — Tests for derived std::map, typedef std::array, template parameters
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r1912737977) — @PiotrZSL **[REGULAR]** — Test with inherited constructors and template classes
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376432280) — @PiotrZSL **[REGULAR]** — Add tests with templates, operators, classes, fixes

### Test macros and templates
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2907738919) — @vbvictor **[REGULAR]** — Tests with macros like FIND_IN and templates
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2993909635) — @zeyi2 **[REGULAR]** — Author added tests

### Macro-wrapped parens tests
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3054461408) — @unterumarmung **[REGULAR]** — Macros for LParen/RParen separate and combined

### Do not warn/fix in macro expansions you cannot control
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2146997204) — @vbvictor **[REGULAR]** — Macro from 3rd party lib: unfixable warnings
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2148841985) — @denzor200 **[REGULAR]** — Author: macro operator test future-proofing; use IDENT(a |) b

### Document limitations: templates not matched
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-3039347685) — @vbvictor **[REGULAR]** — Add Limitations section: template functions not matched
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2188901110) — @EugeneZelenko **[REGULAR]** — Suggests Limitations heading
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2189045980) — @vbvictor **[REGULAR]** — Bitwise operators inside templates aren't matched

### Test template instances
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961688518) — @PiotrZSL **[REGULAR]** — Add tests with template instances for char and ostream

### Test macros, templates with dependent params, multi-line expressions
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2217470187) — @vbvictor **[REGULAR]** — Add tests inside macros, dependent templates, and multi-line builder.create
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2217784497) — @jpienaar — Macro case matches but not rewritten

### Test macros wrapping arguments or constants
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864220194) — @5chmidti **[REGULAR]** — Add tests with macros involved

### Test macros and templates (including lambdas capturing in templates)
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524991309) — @localspook **[REGULAR]** — Template lambda captured test name
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524991620) — @localspook **[REGULAR]** — Test dummy call suggestion
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2835795621) — @zwuis **[REGULAR]** — Uncomment macro/template test lines to track behavior changes

### Test macros and conditional-compilation return types
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628716315) — @vbvictor **[REGULAR]** — Test `#define my_string std::string`
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637941016) — @denzor200 **[REGULAR]** — Add case where entire function declaration inside macro
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637941912) — @denzor200 **[REGULAR]** — #ifdef selects Handle vs std::string return type
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2620233154) — @vbvictor **[REGULAR]** — Tests with function templates, macros, lambdas

## 9. Tests

### Cover templates, operators, classes, fixes, macros in tests
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376432280) — @PiotrZSL **[REGULAR]** — Add tests with templates, operators, classes, fixes
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579858850) — @PiotrZSL **[REGULAR]** — Long list of required tests: std::map, macros, derived classes, typedefs, templates
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582203826) — @PiotrZSL **[REGULAR]** — Add few tests with macros
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r1912737977) — @PiotrZSL **[REGULAR]** — Test inherited constructors and templates

### Test negative cases (e.g. plain `return;`) and aliases of types
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435212476) — @PiotrZSL **[REGULAR]** — Add tests with normal returns "return;"
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1442289854) — @PiotrZSL **[REGULAR]** — Add test with `using VOID = void`

### Add tests proving no-fix cases for macros and custom option configs
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1587835724) — @PiotrZSL **[REGULAR]** — Macro cases should have no fixes
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1589712388) — @5chmidti **[REGULAR]** — Custom-config test should use simpler option format

### Authors unsure how to write tests: look at existing check tests
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1377000735) — @daltairwalter — Author asks for tools/resources to turn local testing into test cases

### Test message that depends on getIdentifier quoting is brittle; lit tests will flag changes
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1585175899) — @mikecrowe — Author: if behaviour changes, lit tests fail so fine

### Test with the -std spec convention (`-std=c++20-or-later`), split tests per standard
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2907738911) — @vbvictor **[REGULAR]** — Use -std=c++20-or-later per convention; test c++98-or-later
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#issuecomment-4133904208) — @zeyi2 **[REGULAR]** — Split two test files into 5 per standard

### Reuse existing mock headers or create shared one for mocks
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837793794) — @vbvictor **[REGULAR]** — Maybe header with all mock algorithms exists; if not create
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2854744630) — @zwuis **[REGULAR]** — Looked for FP/FN in fake_std.h mock

### Include proper headers in tests (cstddef, cstdint)
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#issuecomment-3980309092) — @EugeneZelenko **[REGULAR]** — Both files should include cstddef and cstdint; include cleaner complains

### Test comments should be clear
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2873230495) — @zwuis **[REGULAR]** — Comment confusing; fix syntax illustration

### One test file with -check-suffixes and #if guards when behaviour differs per standard
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3037505520) — @localspook **[REGULAR]** — Put tests in one file with ifdef and -check-suffixes
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3039457137) — @OmarAzizi — Merged three files into one with suffixes
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3036639005) — @zeyi2 **[REGULAR]** — -std=c++17-or-later?
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3037440351) — @OmarAzizi — Author kept separate files like trailing-comma

### Remove regex wildcards in CHECK-FIXES after #133756
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3035988853) — @localspook **[REGULAR]** — Regexes unnecessary after #133756

### Test file layout: simple cases first; remove obvious comments
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3048525360) — @localspook **[REGULAR]** — Move function to bottom; simple tests first
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3059653992) — @vbvictor **[REGULAR]** — Remove redundant comments
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3059661669) — @vbvictor **[REGULAR]** — Obvious comments

### Use exact column numbers in CHECK-MESSAGES
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3474090013) — @zwuis **[REGULAR]** — Use exact column number to catch location changes

### Use #include <memory> mock header; paths handled by check_clang_tidy
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3474078945) — @zwuis **[REGULAR]** — Mock header paths handled by %check_clang_tidy

### Fix formatting in test file
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3300810292) — @zeyi2 **[REGULAR]** — Please fix formatting in this test file
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3304040726) — @EugeneZelenko **[REGULAR]** — Please add newline

### Test template instances where type or stream comes from template
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961688518) — @PiotrZSL **[REGULAR]** — Tests where unsigned char comes from template and ostream from template

### Test negative/valid-pattern cases
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961673453) — @PiotrZSL **[REGULAR]** — Detect simple case; matchers for variable assigned int

### Tests for each option, incl. IgnoreMacros
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2190948137) — @5chmidti **[REGULAR]** — Please add tests where you use IgnoreMacros
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2191882728) — @denzor200 **[REGULAR]** — Author: requested test becomes obsolete in future

### Use Inputs/Headers/std rather than local fake headers
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2913366586) — @vbvictor **[REGULAR]** — Separate header under Inputs/Headers/std; no manual -I

### Test macros, templates with dependent params, multi-line expressions
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2217470187) — @vbvictor **[REGULAR]** — Add tests: macros, templates, multi-line

### Test edge syntax variants (invalid syntax cases, spacing)
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187430206) — @vbvictor **[REGULAR]** — Add tests for spaces, nested defined, multiple words

### Tests: macros and templates
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864220194) — @5chmidti **[REGULAR]** — Add tests with macros (F(obj,n), N) and templates

### Tests: types with different element sizes (byte spans) and unused test definitions
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1891659044) — @denzor200 **[REGULAR]** — Add test_span_of_bytes using size_bytes
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2863675995) — @zeyi2 **[REGULAR]** — ZERO and TWO defined but unused; add tests
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2913374499) — @vbvictor **[REGULAR]** — Test `::size` also

### Missing newline at end of test/docs files
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1863723717) — @EugeneZelenko **[REGULAR]** — Missing newline
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1867228661) — @5chmidti **[REGULAR]** — Missing newline
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1881047524) — @EugeneZelenko **[REGULAR]** — Please add newline

### Verify line and column numbers in CHECK-MESSAGES
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2869519914) — @zwuis **[REGULAR]** — Please verify line and column numbers as well

### C++ tests with C-style and reinterpret_cast when check runs in C++
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2274326005) — @carlosgalvezp **[REGULAR]** — Include C++ tests using C-style cast and reinterpret_cast

### Uncomment tests marking current limitations so behaviour changes are visible
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2835795621) — @zwuis **[REGULAR]** — Please uncomment it so we don't miss behaviour changes
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875361971) — @5chmidti **[REGULAR]** — Please uncomment these so we track behavior changes
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875363816) — @5chmidti **[REGULAR]** — Please uncomment these as well
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875374716) — @5chmidti **[REGULAR]** — +1 uncommenting in this file

### Merge small test files with same RUN line
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2550049922) — @vbvictor **[REGULAR]** — Merge small test cases with same RUN into one big file
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875360566) — @5chmidti **[REGULAR]** — Merge with existing not-only-bool-operand test

### Every test file needs CHECK-MESSAGES lines
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875354096) — @5chmidti **[REGULAR]** — Please add CHECK-MESSAGES lines

### Tests: avoid trailing text; test names clear
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524991309) — @localspook **[REGULAR]** — Rename test function

### Match full diagnostic text in tests; avoid `{{.*}}`
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2620217186) — @vbvictor **[REGULAR]** — Match full meaningful messages, not {{.*}}; verify wstring_view wording
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2620218194) — @vbvictor **[REGULAR]** — Match full lines in fixes too
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628665529) — @vbvictor **[REGULAR]** — No check messages?

### Reuse existing mock headers (string, string_view); fix them if lacking features
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2620261075) — @vbvictor **[REGULAR]** — Reuse already present mock-header with string and string_view
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628410481) — @irishrover — Author: mock headers lack u/U/L prefix support
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628625726) — @vbvictor **[REGULAR]** — Adjust headers to handle prefixes
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2649570960) — @zwuis **[REGULAR]** — Move it to mock header for reuse

### Test every char type and literal flavor (wchar_t, u8, raw strings, s/sv suffix literals)
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628661044) — @vbvictor **[REGULAR]** — Add tests with u8 before merging
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628705164) — @vbvictor **[REGULAR]** — Add good cases with wstring_view and u8
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628712880) — @vbvictor **[REGULAR]** — Add test with R"(raw string)"
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2626496357) — @zwuis **[REGULAR]** — Add tests with these types

### Test trailing return, const/ref returns, attributes, conversion operators, init-list returns
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628828845) — @vbvictor **[REGULAR]** — Many return-type forms to test
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2649572360) — @zwuis **[REGULAR]** — Trailing return type, not deduced

### Test multiple declarations / templated aliases
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2620233154) — @vbvictor **[REGULAR]** — Function with multiple declarations
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2705733059) — @vbvictor **[REGULAR]** — Typedef with template alias test
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702294034) — @vbvictor **[REGULAR]** — Switch with explicit std::string returns

### Remove unused code and keep EOF newline
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2649571251) — @zwuis **[REGULAR]** — Unused code in test
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2649573140) — @zwuis **[REGULAR]** — Add newline at EOF
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2678532670) — @zeyi2 **[REGULAR]** — Excessive newline
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702275916) — @vbvictor **[REGULAR]** — Test RUN line std spec
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2616651824) — @EugeneZelenko **[REGULAR]** — Excessive new line

### Add dedicated C test file for checks that run in C
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2848139288) — @ThanSin02426 — Author asks about dedicated .c test

### Trailing newline at EOF in tests
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2839876732) — @zeyi2 **[REGULAR]** — Add newline at EOF

## 10. Documentation (.rst, examples, options docs, list.rst, alias docs, sphinx warnings)

### Synchronize first sentence of .rst docs, release notes, and class doxygen
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376371818) — @EugeneZelenko **[REGULAR]** — Synchronize first statement with Release Notes; omit `This check`; 80 chars
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435667135) — @PiotrZSL **[REGULAR]** — Synchronize class description, release note and first sentence in documentation
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579847155) — @PiotrZSL **[REGULAR]** — First line short description, synced with release notes and doxygen
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582203421) — @PiotrZSL **[REGULAR]** — Synchronize with release notes
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r1912476337) — @EugeneZelenko **[REGULAR]** — Synchronize first statement with Release Notes
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1939586296) — @EugeneZelenko **[REGULAR]** — Synchronize with statement in Release Notes

### Follow existing doc layout for code blocks/options examples
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376374004) — @EugeneZelenko **[REGULAR]** — See other documentation for code block examples
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579555029) — @EugeneZelenko **[REGULAR]** — Options section usually at end of documentation
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582365650) — @SimplyDanny **[REGULAR]** — Doc wording suggestion
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1587851172) — @mikecrowe — Newline in doc example inconsistent

### Use double backticks for code constructs, single for option names/values
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579554420) — @EugeneZelenko **[REGULAR]** — Use double back-ticks for language constructs; same in docs
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1442292612) — @PiotrZSL **[REGULAR]** — Option values in single backticks
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1938535606) — @EugeneZelenko **[REGULAR]** — Single back-ticks for option names and values

### Document with explanatory motivation and what compiler warns
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435251238) — @PiotrZSL **[REGULAR]** — Suggest explanatory doc text about void functions
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435253017) — @PiotrZSL **[REGULAR]** — Add -Wpedantic info to docs

### Update list.rst correctly: no "Yes" fixit column if no fixes
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435210411) — @PiotrZSL **[REGULAR]** — Remove "Yes" as no fixes are provided

### Docs must explain option semantics precisely
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1589697782) — @5chmidti **[REGULAR]** — Doc says extra but option replaces default
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1590009395) — @mikecrowe — Author fixes docs, also same mistake in use-std-print

### Docs should be 80 columns and lint-clean
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376371818) — @EugeneZelenko **[REGULAR]** — Please follow 80 characters limit
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r2159290967) — @5chmidti **[REGULAR]** — Missing newline at end of file

### Docs: don't include sentences other checks lack; 2-space indent
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r3065680137) — @vbvictor **[REGULAR]** — Don't need this sentence; other checks lack it
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r3065681179) — @vbvictor **[REGULAR]** — Use 2-space indent

### Docs: Boolean capitalization, list formatting
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2834576159) — @EugeneZelenko **[REGULAR]** — Finds instances where result of algorithm used in Boolean
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2834578197) — @EugeneZelenko **[REGULAR]** — Algorithm names in double backticks
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2834579250) — @EugeneZelenko **[REGULAR]** — Rephrase using result in Boolean context
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2834579893) — @EugeneZelenko **[REGULAR]** — always-true wording
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2834581664) — @EugeneZelenko **[REGULAR]** — List items with double backticks

### Docs/Release Notes entries required
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#pullrequestreview-4232762220) — @EugeneZelenko **[REGULAR]** — Please add entry to Release Notes
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3206483872) — @EugeneZelenko **[REGULAR]** — Synchronize with first statement in docs

### Docs: state language requirement; doc title format
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3300807022) — @zeyi2 **[REGULAR]** — The check requires C++17 or later
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3300807596) — @zeyi2 **[REGULAR]** — Please fix formatting

### Doc examples: use real characters (`'a'`) rather than control chars
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961447593) — @whisperity **[REGULAR]** — Use 'a' instead of '\t'

### Doc examples: use C++ casts and explain implicit promotion
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961081343) — @carlosgalvezp **[REGULAR]** — Use static_cast in docs
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1967337994) — @carlosgalvezp **[REGULAR]** — Explain implicit promotion to int even for unsigned

### Docs: first sentence short, newline after first sentence, 80 columns
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2120806483) — @vbvictor **[REGULAR]** — Place newline after first sentence; wording suggestion
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2120836726) — @vbvictor **[REGULAR]** — Lines no more than 80 characters
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2121503729) — @EugeneZelenko **[REGULAR]** — Synchronize first statement with Release Notes
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1960744995) — @EugeneZelenko **[REGULAR]** — Synchronize with Release Notes
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961446404) — @whisperity **[REGULAR]** — Clearer wording of rationale

### Docs: add Limitations section
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2188901110) — @EugeneZelenko **[REGULAR]** — Limitations heading
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2190938839) — @5chmidti **[REGULAR]** — Fix explanation sentence of warnings
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2190940577) — @5chmidti **[REGULAR]** — Please fix this sentence

### Docs must explain why the new form is preferred (deprecation rationale)
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2217471450) — @vbvictor **[REGULAR]** — Write why user should prefer new form; old deprecated?
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2226665247) — @EugeneZelenko **[REGULAR]** — Doc wording suggestion about old/to-be-deprecated form

### Docs first statement must match Release Notes / header comment
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2183032189) — @EugeneZelenko **[REGULAR]** — Make first statement as in Release Notes
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187408932) — @vbvictor **[REGULAR]** — Header comment same as in ReleaseNotes
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2211948713) — @EugeneZelenko **[REGULAR]** — Make statement same as in Release Notes
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2217469410) — @vbvictor **[REGULAR]** — Header should sync with ReleaseNotes and docs

### Doc tables: column width must match content, Sphinx rst formatting
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1863723320) — @EugeneZelenko **[REGULAR]** — Columns width
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1866779135) — @EugeneZelenko **[REGULAR]** — Enlarge first column to fit
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1868269498) — @EugeneZelenko **[REGULAR]** — Reduce first column by 4, add 2 to second
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1871551370) — @EugeneZelenko **[REGULAR]** — Second column needs two more characters
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2823036460) — @EugeneZelenko **[REGULAR]** — Reduce column width to match content
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1867228398) — @5chmidti **[REGULAR]** — Missing newline in docs
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1868262610) — @hjanuschka — Author: rst formatting is tough

### Doc toctree/list entries must not duplicate the module prefix
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-2518533471) — @carlosgalvezp **[REGULAR]** — Duplicated `readability` in doc reference broke docs CI

### Doc first sentence sync with Release Notes
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1866778033) — @EugeneZelenko **[REGULAR]** — Synchronize first statement with Release Notes

### Docs: drop unneeded sentences
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2913339059) — @vbvictor **[REGULAR]** — No need for this sentence

### Docs: state undefined behaviour plainly, no compiler-specific detail
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2274328320) — @carlosgalvezp **[REGULAR]** — Simply state UB without compiler specifics

### Docs: use double backticks for language constructs; sync first sentence
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2273847493) — @EugeneZelenko **[REGULAR]** — Doc first sentence suggestion
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2273849384) — @EugeneZelenko **[REGULAR]** — Double back-ticks for language constructs
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2273970273) — @balazske — Author: `struct` not meant as keyword so code style not needed
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2282550654) — @EugeneZelenko **[REGULAR]** — Wording suggestion for C++ casts section

### Docs: avoid obscure jargon (currying) for non-native readers
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#discussion_r2335679989) — @carlosgalvezp **[REGULAR]** — Don't know what currying means; remove
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#discussion_r2336512813) — @vbvictor **[REGULAR]** — Explains currying; not widely used in C++

### Docs: suggest alternatives in documentation not in the warning
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#discussion_r2334571282) — @vbvictor **[REGULAR]** — Enhanced docs to give alternatives here and not in warning

### Docs: heading underline length must match title
- [PR #164061 (merged)](https://github.com/llvm/llvm-project/pull/164061#discussion_r2442510855) — @localspook **[REGULAR]** — Underline suggestion to match title length

### Docs examples: before/after not diagnostic text; correct terminology (braces vs parens)
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2777613539) — @EugeneZelenko **[REGULAR]** — Diagnostic shouldn't be part of example; before/after better
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2777592188) — @vbvictor **[REGULAR]** — Braces are {}; meant parens
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524771165) — @localspook **[REGULAR]** — Example comment wording

### Docs: state rationale only where expected; don't list positive examples; keep docs maintainable
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637415424) — @vbvictor **[REGULAR]** — Typically rationale omitted in check docs
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2640905109) — @vbvictor **[REGULAR]** — Don't state positive examples; hard to keep in sync
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637650480) — @irishrover — Author: "for performance" explains switch
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2643902206) — @irishrover — Updated docs
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2643902832) — @irishrover — Removed

### Docs: code-block 2-space indent, concise examples
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637415639) — @vbvictor **[REGULAR]** — Use 2-indent for code-block
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637416727) — @vbvictor **[REGULAR]** — Shorter and easier to read
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637416428) — @vbvictor **[REGULAR]** — Wording suggestion
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702262153) — @vbvictor **[REGULAR]** — Heading Suppressing diagnostic
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702276382) — @vbvictor **[REGULAR]** — Bullet example wording

### Docs: wording and 80 column fill
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2617296232) — @EugeneZelenko **[REGULAR]** — Use as much of 80-char limit as possible
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2617603354) — @zeyi2 **[REGULAR]** — Line longer than 80 chars
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2720541860) — @zeyi2 **[REGULAR]** — "allocating memory on the heap"?
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2720536647) — @zeyi2 **[REGULAR]** — Typo: receiver
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2720537730) — @zeyi2 **[REGULAR]** — Typo: explicit
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702324688) — @vbvictor **[REGULAR]** — Compile caveat wording

### Docs: sync first statement with Release Notes
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2616651290) — @EugeneZelenko **[REGULAR]** — Synchronize with Release Notes
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637416200) — @vbvictor **[REGULAR]** — Rewording first sentence
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2617251215) — @EugeneZelenko **[REGULAR]** — First sentence wording and double backticks
- [PR #179882 (open)](https://github.com/llvm/llvm-project/pull/179882#discussion_r2769913834) — @EugeneZelenko **[REGULAR]** — Synchronize first statement with Release Notes

### Docs wrapped at 80 chars
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2839880944) — @zeyi2 **[REGULAR]** — 80 chars limit in docs

### Docs: explain why pattern is bad; avoid deprecated doc style; look at reference PR
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#discussion_r2635180634) — @zeyi2 **[REGULAR]** — Deprecated style; add paragraph on why anonymous namespaces in headers bad

### Docs: do not delete existing docs when renaming; keep alias docs
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#discussion_r2635166957) — @zeyi2 **[REGULAR]** — Should not remove existing documentation; see PR 171058

### Docs: remove stray doc lines
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2841817496) — @EugeneZelenko **[REGULAR]** — Remove suggested lines

## 11. Release notes

### Release notes: omit "This check", keep synced, correct section
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1939758572) — @EugeneZelenko **[REGULAR]** — `This check` should be omitted
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435250100) — @PiotrZSL **[REGULAR]** — Simplify release note: "Finds return statements with void values..."
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435667135) — @PiotrZSL **[REGULAR]** — Synchronize release note with docs and class
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376371818) — @EugeneZelenko **[REGULAR]** — Synchronize first statement with Release Notes; This check omitted
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579554420) — @EugeneZelenko **[REGULAR]** — Double back-ticks in release notes
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2660972465) — @EugeneZelenko **[REGULAR]** — Reminder: fix docs and Release Notes wording
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1957160780) — @steakhal — Author dropped wording per request

### Release notes first sentence matches docs
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2834582400) — @EugeneZelenko **[REGULAR]** — Release note wording suggestion

### Release notes: sync with doc first statement
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3035098958) — @EugeneZelenko **[REGULAR]** — Synchronize with first statement in documentation
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4186378435) — @OmarAzizi — Author acknowledges

### Release notes: alphabetical order; 80 chars; split long :doc: lines
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3069097413) — @zeyi2 **[REGULAR]** — Maintain alphabetical order; place before hicpp-no-assembler
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3071391218) — @zeyi2 **[REGULAR]** — Split to two lines; 80 char limit (was 94)
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3071394955) — @zeyi2 **[REGULAR]** — Remove extra line
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3069152058) — @raindelight — Author fixed
- [PR #191625 (merged)](https://github.com/llvm/llvm-project/pull/191625#discussion_r3081507775) — @raindelight — All done

### Release notes entry is mandatory for new check
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#pullrequestreview-4232762220) — @EugeneZelenko **[REGULAR]** — Please add entry to Release Notes
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3206483872) — @EugeneZelenko **[REGULAR]** — Sync with docs

### Release notes sync
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3304034943) — @EugeneZelenko **[REGULAR]** — Synchronize with first statement in docs

### Release notes: language constructs in double backticks; keep alphabetical order
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1960744589) — @EugeneZelenko **[REGULAR]** — Language construct in double backticks
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1961861437) — @EugeneZelenko **[REGULAR]** — Release note wording ``ostream``
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2160202301) — @EugeneZelenko **[REGULAR]** — Keep alphabetical order by check name
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2132346920) — @EugeneZelenko **[REGULAR]** — Boolean capitalization wording suggestion

### Release notes: keep alphabetical order by check name
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2211948265) — @EugeneZelenko **[REGULAR]** — Keep alphabetical order
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2211948409) — @EugeneZelenko **[REGULAR]** — Release note wording suggestion

### Check ReleaseNotes freshness after branch creation; do not merge until cleaned
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2211951226) — @EugeneZelenko **[REGULAR]** — Release Notes not cleared after 21 branch created
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2212484735) — @vbvictor **[REGULAR]** — Shouldn't merge anything before release notes update
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2213276775) — @jpienaar — Author discusses reverting notes
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2213350775) — @jpienaar — Points to cleanup PR 149306
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2213361250) — @vbvictor **[REGULAR]** — That must be the patch needed

### Release notes entry in New checks section with correct format
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1863721539) — @EugeneZelenko **[REGULAR]** — Wrong section and format; see New checks section

### Release notes first sentence matches docs; backtick rules
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2273846765) — @EugeneZelenko **[REGULAR]** — Release note suggestion

### list.rst: avoid unintentional edits
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524779140) — @localspook **[REGULAR]** — Looks like an unintentional change?

### Release notes: double backticks for constructs, match docs
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2616651067) — @EugeneZelenko **[REGULAR]** — Release note wording suggestion
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2617250993) — @EugeneZelenko **[REGULAR]** — Double back-ticks for language constructs

### Release notes: aliases go to "New check aliases", not duplicated
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#discussion_r2635159190) — @zeyi2 **[REGULAR]** — Not necessary; New check aliases section documents these changes

## 12. LLVM coding standards, clang-format, comments, naming, auto, includes

### Avoid `auto` unless type is spelled in the same statement or is an iterator; use `const auto *` for pointers
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376359974) — @EugeneZelenko **[REGULAR]** — Do not use auto unless type spelled explicitly or iterator; same elsewhere
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376367270) — @EugeneZelenko **[REGULAR]** — `const auto *`; same in other places
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579551676) — @EugeneZelenko **[REGULAR]** — Do not use auto - type is not spelled explicitly
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2211947356) — @EugeneZelenko **[REGULAR]** — No auto unless explicit type, iterator or lambda

### Follow LLVM naming: variables/members start uppercase; avoid short names like x/f
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376428701) — @PiotrZSL **[REGULAR]** — Variables and members should start with uppercase
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579840757) — @PiotrZSL **[REGULAR]** — Use more proper names than x/f

### Remove excessive newlines / separate blocks consistently; run clang-format
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376374971) — @EugeneZelenko **[REGULAR]** — Excessive newline in test
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579548994) — @EugeneZelenko **[REGULAR]** — Excessive newline
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579549531) — @EugeneZelenko **[REGULAR]** — Please separate with newline
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1435248133) — @PiotrZSL **[REGULAR]** — Format this line to match length of line 7
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r2159290967) — @5chmidti **[REGULAR]** — Nit: missing newline at end of file
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1960744183) — @EugeneZelenko **[REGULAR]** — Should be merged into previous line
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1960745602) — @EugeneZelenko **[REGULAR]** — Excessive newline
- [PR #127720 (merged)](https://github.com/llvm/llvm-project/pull/127720#discussion_r1962577056) — @EugeneZelenko **[REGULAR]** — Excessive newline
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2947448942) — @EugeneZelenko **[REGULAR]** — Please run Clang-Format over code

### Prefer StringRef/SmallString over std::string/const char*/std::stringstream; avoid expensive constructs
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376425675) — @PiotrZSL **[REGULAR]** — Use getName() and return StringRef instead of std::string
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376426266) — @PiotrZSL **[REGULAR]** — Use StringRef instead of const char*
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376427651) — @PiotrZSL **[REGULAR]** — Avoid std::stringstream, expensive; merge strings or use SmallString
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582203346) — @PiotrZSL **[REGULAR]** — Avoid constructing StringRef multiple times
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#discussion_r1579842424) — @PiotrZSL **[REGULAR]** — Do not operate on strings, use tokens/source locations; a single space breaks code

### Use LLVM idioms: iterators/range-for, fewer nested if/else/return, extract lambdas into functions
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376436025) — @PiotrZSL **[REGULAR]** — Use iterators
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376438608) — @PiotrZSL **[REGULAR]** — Use iterators or range-for
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376438267) — @PiotrZSL **[REGULAR]** — Reduce amount of code blocks and if/else/return
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376435369) — @PiotrZSL **[REGULAR]** — Extract this lambda to a separate function

### Make helper methods private or file-local non-members; keep class interface minimal
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376433913) — @PiotrZSL **[REGULAR]** — Make methods private; non-class helpers go in .cpp

### Move constructor/storeOptions to .cpp to speed up compilation
- [PR #76249 (merged)](https://github.com/llvm/llvm-project/pull/76249#discussion_r1442291384) — @PiotrZSL **[REGULAR]** — Consider moving constructor and storeOptions into .cpp

### Avoid duplicate/unneeded includes
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582193685) — @EugeneZelenko **[REGULAR]** — Header included twice

### Use `const` for local variables (project style) and `getSourceRange()` instead of begin/end pairs
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r1912476002) — @EugeneZelenko **[REGULAR]** — Suggests `const SourceLocation EndLoc`
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r1916828361) — @EugeneZelenko **[REGULAR]** — Suggests `const SourceRange ExplicitTokenRange`
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#discussion_r1938535296) — @EugeneZelenko **[REGULAR]** — Suggests `const unsigned LookupHash`
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1582202772) — @PiotrZSL **[REGULAR]** — getBeginLoc/getEndLoc could be getSourceRange()
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1589444262) — @5chmidti **[REGULAR]** — Diag variable not needed; call diag directly

### Reuse existing utils (LexerUtils etc.) instead of hand-rolled token/lexer code
- [PR #122599 (open)](https://github.com/llvm/llvm-project/pull/122599#discussion_r2159275967) — @5chmidti **[REGULAR]** — Existing utils in LexerUtils.h should replace custom code

### Follow LLVM coding standard, C++17, remove noise before review
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#pullrequestreview-1704499311) — @PiotrZSL **[REGULAR]** — Todo: update to LLVM coding standard, C++17, remove custom diagnostics, more tests, docs

### Potential null deref: check getIdentifier() for nullptr
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#discussion_r1376434918) — @PiotrZSL **[REGULAR]** — getIdentifier may return nullptr; may crash
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#issuecomment-2122401376) — @kadircet — Merged check later crashes on certain code patterns (issue 92896)

### Use `static` instead of anonymous namespaces for functions (llvm-prefer-static-over-anonymous-namespace)
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2873329787) — @zwuis **[REGULAR]** — Use static instead of anon namespaces; CI didn't catch
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2873407225) — @vbvictor **[REGULAR]** — Check's AllowVariableDeclarations is off by default
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2873412402) — @vbvictor **[REGULAR]** — Too noisy to be default

### Pass minimal parameters (Context, const ASTContext&), not full MatchResult
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2860834839) — @vbvictor **[REGULAR]** — Pass Context rather than MatchResult
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2860853173) — @vbvictor **[REGULAR]** — If using single field of struct, pass the field
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2860870471) — @vbvictor **[REGULAR]** — ditto Context
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2907763342) — @vbvictor **[REGULAR]** — const ASTContext&?

### Declare variables near usage; extract helpers instead of 100+ line check()
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2837798178) — @vbvictor **[REGULAR]** — Extract helpers; 100+ line check hard to understand
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2907771448) — @vbvictor **[REGULAR]** — Declare closer to usage
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2907772285) — @vbvictor **[REGULAR]** — Declare closer to usage
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r3324609532) — @vbvictor **[REGULAR]** — Place declarations closer to usages

### Combine conditions in one `if`
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r3065658134) — @vbvictor **[REGULAR]** — Write as one if with && and ||

### Alphabetical order in module
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2907738878) — @vbvictor **[REGULAR]** — Out of alphabetical order; after misplaced-widening-cast

### Move anonymous namespace inside clang::tidy::<module> to drop qualifiers
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3035991499) — @localspook **[REGULAR]** — Move anon namespace inside readability

### Fix clang-tidy complaints incl. const correctness; newline at EOF
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#pullrequestreview-4058630846) — @EugeneZelenko **[REGULAR]** — Address Clang-Tidy complaints
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3035747114) — @EugeneZelenko **[REGULAR]** — Please add newline
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3035759885) — @OmarAzizi — Author: const warnings already addressed

### Use full type instead of auto; const optional; verbose names; one if
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3059631430) — @vbvictor **[REGULAR]** — Use full type instead of auto
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3059643907) — @vbvictor **[REGULAR]** — Place under one if
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3059648748) — @vbvictor **[REGULAR]** — More verbose name NextAfterParenTok
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3048529693) — @localspook **[REGULAR]** — const std::optional<Token>

### Header doc link; avoid llvm:: qualifiers; use const structured bindings
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3192648272) — @EugeneZelenko **[REGULAR]** — Missing documentation link in header
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3192637536) — @EugeneZelenko **[REGULAR]** — const auto [Entry, Rest]
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3192638729) — @EugeneZelenko **[REGULAR]** — const auto [Name, IdxStr]
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3211981487) — @localspook **[REGULAR]** — clang-tidy code avoids llvm:: qualifiers
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3214165304) — @kastiglione — Author dropped explicit llvm::
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3193680767) — @zeyi2 **[REGULAR]** — No need to include header; clang-tidy relies on transitive includes
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3215447040) — @localspook **[REGULAR]** — Simplify with find_first_of
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3216907883) — @localspook **[REGULAR]** — Stale comment after find_first_of
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3216443679) — @zeyi2 **[REGULAR]** — Nit suggestion removal

### Header banner / doc link / first paragraph in class comment
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3300812450) — @zeyi2 **[REGULAR]** — Header banner
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3300814773) — @zeyi2 **[REGULAR]** — Excessive newline
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344136427) — @unterumarmung **[REGULAR]** — Class comment should contain first paragraph of user docs; link

### Name lambdas/variables properly (LLVM naming)
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3304992363) — @zwuis **[REGULAR]** — Lambda naming per CodingStandards

### Merge nested ifs; use while(true)
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344240577) — @unterumarmung **[REGULAR]** — while (true)
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344293521) — @unterumarmung **[REGULAR]** — These can be merged
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344307823) — @unterumarmung **[REGULAR]** — Merge into if
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344309087) — @unterumarmung **[REGULAR]** — Merge into one if

### Use `static` for file-local functions; anonymous namespaces only for class declarations
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2120773680) — @vbvictor **[REGULAR]** — Use static for visibility restriction; anon namespaces only for classes

### No braces around single-statement ifs; declare variables at first use; one declaration per statement
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2120853346) — @vbvictor **[REGULAR]** — No parentheses/braces for single stmt ifs
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2120854335) — @vbvictor **[REGULAR]** — Other places too; could be a clang-tidy check
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2146998379) — @vbvictor **[REGULAR]** — Declare variables where needed, first use
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2190885562) — @5chmidti **[REGULAR]** — Don't declare two vars in one statement

### Avoid C-style casts; use explicit compound statements
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2190873347) — @5chmidti **[REGULAR]** — Don't use C-style casts, use static_cast; use ifs with compound statements

### Extract helpers to keep check() readable
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#pullrequestreview-2887827177) — @vbvictor **[REGULAR]** — Extract helper functions to cover noise of many returns

### Use StringRef/Twine/isInvalid idioms; avoid unneeded std::string conversion
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2132761599) — @vbvictor **[REGULAR]** — Use llvm::Twine for concatenation of small strings
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2146986309) — @vbvictor **[REGULAR]** — Use isInvalid() instead of !isValid()
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2160860314) — @vbvictor **[REGULAR]** — Return StringRef from translate, not std::string
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2146998153) — @vbvictor **[REGULAR]** — translate() could return std::string to avoid conversions

### Use `auto` only when explicit type is written
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2120864040) — @vbvictor **[REGULAR]** — Use auto only when explicit type is written

### Fix typos in identifiers
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2160831415) — @vbvictor **[REGULAR]** — `Delc` -> `Decl` everywhere

### Avoid RAII-for-diag patterns; use straightforward lambdas
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2160526964) — @HerrCai0907 **[REGULAR]** — Unsure RAII for diag is good pattern

### Simplify std::optional comparisons
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2148012580) — @denzor200 **[REGULAR]** — Author simplifies `ParentOpcode == BO_LAnd`

### Remove unneeded/leftover includes or blank lines in tests
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2176038683) — @EugeneZelenko **[REGULAR]** — Suggestion to remove line in test file
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2176038862) — @EugeneZelenko **[REGULAR]** — Suggestion to remove line in C test file

### Use `const` for new-code locals; const correctness expected in new checks
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2183027648) — @EugeneZelenko **[REGULAR]** — Should be const; same for other variables
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2183804064) — @vbvictor **[REGULAR]** — Generally follow const correctness at least for new checks
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2211947356) — @EugeneZelenko **[REGULAR]** — Avoid auto unless type stated; const?
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2213530842) — @EugeneZelenko **[REGULAR]** — Suggests const; variable naming not LLVM style

### Run clang-tidy and clang-format on your own check; LLVM naming style
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2213530842) — @EugeneZelenko **[REGULAR]** — Please run Clang-Tidy on your files; names don't follow LLVM style
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2213563825) — @vbvictor **[REGULAR]** — Are NOLINTs necessary? No clang-tidy warnings expected
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2211945142) — @EugeneZelenko **[REGULAR]** — Should be single line; see other checks

### Include the standard file header (copyright/license banner); header comment must match filename
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2211949174) — @EugeneZelenko **[REGULAR]** — Missing copyrights header
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2228428510) — @vbvictor **[REGULAR]** — Header comment filename must match renamed file

### Prefer std::array<StringLiteral,N> over raw arrays/ArrayRef when exact size matters
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2187437438) — @vbvictor **[REGULAR]** — Maybe ArrayRef or SmallVector
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2188141131) — @localspook **[REGULAR]** — Neither encodes exactly 2; std::array alternative
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2188154516) — @vbvictor **[REGULAR]** — std::array<StringLiteral,2> better; avoid-c-arrays check exists

### No braces on single-statement ifs (LLVM style)
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2188670209) — @vbvictor **[REGULAR]** — Suggestion removes braces; RemoveBracesLLVM option would catch it

### Name classes/files after the check name; alphabetize registrations
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2228424205) — @vbvictor **[REGULAR]** — Rename MLIROpBuilderCheck.cpp -> UseNewMLIROpBuilderCheck.cpp, alphabetical in CMake
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2228426242) — @vbvictor **[REGULAR]** — Rename .h and alphabetical order in module
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2228427234) — @vbvictor **[REGULAR]** — Make in alphabetical order by check name
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#discussion_r2217468911) — @vbvictor **[REGULAR]** — Place in alphabetic order by check name in module
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#pullrequestreview-3051528176) — @vbvictor **[REGULAR]** — Rename all files/classes to UseNewMLIROpBuilder; format alphabetically

### Add new library deps (e.g. clangTransformer) to CMake LINK_LIBS
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3122000975) — @mgorny — Missing clangTransformer link caused segfaults in dylib builds

### Alphabetical order in CMakeLists / module registration
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1863716201) — @EugeneZelenko **[REGULAR]** — Keep alphabetical order

### File header comment must match filename and format
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1863717489) — @EugeneZelenko **[REGULAR]** — Suggested header line
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1863719483) — @EugeneZelenko **[REGULAR]** — Suggested header line
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2823095595) — @EugeneZelenko **[REGULAR]** — Header comment suggestion
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2823098717) — @EugeneZelenko **[REGULAR]** — Header comment suggestion
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2823102206) — @EugeneZelenko **[REGULAR]** — Missing link to documentation in header; see other headers
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r2913351663) — @vbvictor **[REGULAR]** — Only the necessary doxygen needed; rest is rst docs and could be removed

### Do not use `auto` when type is simple/important; no braces on single-expr ifs; merge nested ifs; const
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1863718931) — @EugeneZelenko **[REGULAR]** — Please use type rather than auto
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864217021) — @5chmidti **[REGULAR]** — Simple single-expr if bodies don't use braces in LLVM
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864217188) — @5chmidti **[REGULAR]** — Merge each pair of matching ifs to reduce nesting
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864217265) — @5chmidti **[REGULAR]** — Please add const
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864217305) — @5chmidti **[REGULAR]** — Please add const

### Use llvm::Twine instead of std::string concatenation
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1870296881) — @5chmidti **[REGULAR]** — Use twine instead of adding std::strings
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1881140422) — @5chmidti **[REGULAR]** — Please use llvm::Twine

### Declare variables near use; remove unused includes
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1893312824) — @5chmidti **[REGULAR]** — Move variable down to just before use
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1893313593) — @5chmidti **[REGULAR]** — Remove unused include

### Do not remove unrelated content by mistake (docs of other check)
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864218685) — @5chmidti **[REGULAR]** — You removed this by mistake, from another check

### Use new file header banner style and docs link
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2369450879) — @localspook **[REGULAR]** — New style header line
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2369452033) — @localspook **[REGULAR]** — ditto
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#discussion_r2369453089) — @localspook **[REGULAR]** — Doc link in header

### Don't loop where body runs at most once; use `if`, any_of, is_contained, isa_and_nonnull
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524721736) — @localspook **[REGULAR]** — Loop with return executes at most once; use if
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2525230012) — @denzor200 **[REGULAR]** — Author: any_of same complexity (later simplified)
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2528279532) — @denzor200 **[REGULAR]** — Author simplified with any_of
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2536899017) — @zwuis **[REGULAR]** — Use isa_and_nonnull<ParenExpr>
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2536942140) — @zwuis **[REGULAR]** — Use llvm::is_contained(make_first_range(...))
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2537014357) — @zwuis **[REGULAR]** — Return IgnoreImpCasts expr with isa<DeclRefExpr, MemberExpr>

### Use std::array of pairs rather than C arrays for tables
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524736389) — @localspook **[REGULAR]** — constexpr std::array<std::pair<StringRef,StringRef>,8>
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2536928452) — @zwuis **[REGULAR]** — C-style array also ok; no preference
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2543675424) — @denzor200 **[REGULAR]** — See modernize-avoid-c-arrays

### Don't qualify names with llvm:: where unnecessary
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524740436) — @localspook **[REGULAR]** — Typically don't qualify names with llvm::

### File header banner and doc link; trailing newline
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524737888) — @EugeneZelenko **[REGULAR]** — Header banner suggestion
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524738761) — @EugeneZelenko **[REGULAR]** — Header banner suggestion
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524739357) — @EugeneZelenko **[REGULAR]** — Doc link in header
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524740281) — @EugeneZelenko **[REGULAR]** — Please add newline
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524742917) — @EugeneZelenko **[REGULAR]** — Please add newline in C test

### Methods not part of public interface should be private
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2777598624) — @vbvictor **[REGULAR]** — Should be private

### Avoid over-engineered helpers; use one function with a bool param
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2777597655) — @vbvictor **[REGULAR]** — createDiagBuilder over-engineered
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875334312) — @5chmidti **[REGULAR]** — Remove CanBuildFixIts; return early and have single diag line
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875230522) — @5chmidti **[REGULAR]** — Call function in the two functions above and below
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875282489) — @5chmidti **[REGULAR]** — Feels out of place

### Avoid duplicating logic; use lambda to drill down
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2550036028) — @vbvictor **[REGULAR]** — Use lambda to drill down to bool type without duplicating

### Remove redundant conditions (Loc.isInvalid, FixItBinOp==BinOp); use const bool
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2835709478) — @zwuis **[REGULAR]** — FixItBinOp == BinOp redundant; use optionally matcher
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2835715883) — @zwuis **[REGULAR]** — Loc.isInvalid() seems redundant
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2835725992) — @zwuis **[REGULAR]** — const bool ShouldSkipRHSParen
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2777598164) — @vbvictor **[REGULAR]** — Should be removed; present in --dump-config

### Don't strip whitespace in comments; accept and let clang-format handle
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2875318486) — @5chmidti **[REGULAR]** — Accept whitespace and let clang-format handle it

### Use StringRef, not StringLiteral, in clang-tidy code
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2626474148) — @zwuis **[REGULAR]** — Unsure about using StringRef/StringLiteral
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628739607) — @vbvictor **[REGULAR]** — StringRef used far more than StringLiteral (136 vs 2100)
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2635910436) — @localspook **[REGULAR]** — StringRef obsoletes StringLiteral; no uses left in clang-tidy
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2635911228) — @localspook **[REGULAR]** — const StringRef suggestion
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637414839) — @vbvictor **[REGULAR]** — static StringRef toStringViewTypeStr
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2637415002) — @vbvictor **[REGULAR]** — const StringRef DestReturnTypeStr
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628321137) — @irishrover — Author: main project Chromium; style confusion
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628240512) — @irishrover — Author asks StringRef or StringLiteral

### Remove braces on simple bodies; remove duplicate ifs; assert on matcher results
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2626479356) — @zwuis **[REGULAR]** — Duplicate if
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2626530780) — @zwuis **[REGULAR]** — Braces could be removed per CodingStandards
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628965558) — @vbvictor **[REGULAR]** — clang-format option to remove braces coming (PR 172755)
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2620257188) — @vbvictor **[REGULAR]** — assert(MatchedDecl)
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2628313026) — @irishrover — Fixed

### Implement constructors and long bodies in .cpp not header
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2639251133) — @vbvictor **[REGULAR]** — Please write in .cpp
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2639251581) — @vbvictor **[REGULAR]** — Please implement ctor in .cpp
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2620264531) — @vbvictor **[REGULAR]** — Remove header lines

### Namespace closing comment
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2649748099) — @EugeneZelenko **[REGULAR]** — `} // namespace TemplatedFunctions`

### Header comment: short description, doc link, #endif guard names updated after rename
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#discussion_r2635145378) — @zeyi2 **[REGULAR]** — Update header comment and #endif guard
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#discussion_r2839875673) — @zeyi2 **[REGULAR]** — Please add a short description here
- [PR #179882 (open)](https://github.com/llvm/llvm-project/pull/179882#discussion_r2961685354) — @EugeneZelenko **[REGULAR]** — Header banner suggestion
- [PR #179882 (open)](https://github.com/llvm/llvm-project/pull/179882#discussion_r2961686752) — @EugeneZelenko **[REGULAR]** — Header banner suggestion
- [PR #179882 (open)](https://github.com/llvm/llvm-project/pull/179882#discussion_r2961689303) — @EugeneZelenko **[REGULAR]** — Doc link in header

### Alphabetical order in module registration
- [PR #179882 (open)](https://github.com/llvm/llvm-project/pull/179882#discussion_r2913505693) — @EugeneZelenko **[REGULAR]** — Keep alphabetical order by check name

## 13. PR hygiene (scope, title/description format, one check per PR, rebase, unrelated changes, responsiveness, AI-use disclosure, author understanding of own code)

### Rebase and keep PR alive; reviewers ping stale PRs
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#pullrequestreview-2227313625) — @PiotrZSL **[REGULAR]** — Bump. Please rebase
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#issuecomment-3628567370) — @vkucera — Third party asks for update; PR abandoned for years

### Resolve review conversations once fixed
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2145396899) — @EugeneZelenko **[REGULAR]** — Please resolve conversations for fixed comments
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2154364745) — @paulhdk — Authors cannot resolve threads; contributors hand-over issues

### Allow maintainers to push / contributor access; handover PRs reference the original
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2158443649) — @PiotrZSL **[REGULAR]** — OK to submit new PR referencing this one
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2158091969) — @paulhdk — Cannot push to fork; will open new PR
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2162629147) — @paulhdk — New PR 95220 opened

### Follow up promptly on review; close duplicates to reduce open-PR load
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2933901921) — @vbvictor **[REGULAR]** — Asks to close PR; old/duplicate PRs lowering open count (87)
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2933965489) — @vbvictor **[REGULAR]** — Reviewer cleaning old/duplicate PRs; closing helpful
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2933967033) — @vbvictor **[REGULAR]** — Closed because review continues in 95220

### Commit access: ask reviewers to merge; previously proposed checks may be revived
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#issuecomment-2081505462) — @mikecrowe — Author lacks commit access; check originally reviewed on Phabricator D154287
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#issuecomment-2105763545) — @mikecrowe — Build passing; asks reviewer to land it

### Split follow-up fixes into separate PRs rather than expanding scope
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1587858701) — @mikecrowe — Author asks to land as is and fix in subsequent change for both checks
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1587969348) — @PiotrZSL **[REGULAR]** — Reviewer agrees; fixes in separate PR for both checks
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1590014070) — @mikecrowe — Fix for use-std-print is in PR 91069
- [PR #90397 (merged)](https://github.com/llvm/llvm-project/pull/90397#discussion_r1590019467) — @mikecrowe — use-std-print equivalent fix in PR 91071
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2647823123) — @firewave **[REGULAR]** — Agree on initial implementation; separate tickets for additional patterns

### Do not delete fork while PRs open (closes PRs)
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2650807121) — @steakhal — Deleting fork closed all open PRs
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2650777612) — @firewave **[REGULAR]** — Asked whether comment deleted accidentally

### Author responds to reviews; engages on semantic questions
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2661013140) — @steakhal — Author fixed docs; asks about semantic requirements

### Self-review: announce known bugs and fix before review
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#pullrequestreview-3833394471) — @zeyi2 **[REGULAR]** — Author lists improvements to address; inline comments to help reviewers
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#issuecomment-3945210270) — @zeyi2 **[REGULAR]** — Ready for another review; inline comments to help reviewers
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2841479021) — @zeyi2 **[REGULAR]** — Author explains heuristics inline

### Defer improvements to separate PR if out of scope
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2864021337) — @zeyi2 **[REGULAR]** — Address in a different PR?
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#discussion_r2885942830) — @vbvictor **[REGULAR]** — Reviewer: yes of course

### Friendly pings during idle periods
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#issuecomment-3981654799) — @zeyi2 **[REGULAR]** — Friendly ping
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#issuecomment-4019080908) — @zeyi2 **[REGULAR]** — Friendly ping

### Wait for more reviewers before landing
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#issuecomment-4586357410) — @zeyi2 **[REGULAR]** — Wait a bit longer for more reviews before landing

### Approvals with nits
- [PR #182543 (merged)](https://github.com/llvm/llvm-project/pull/182543#pullrequestreview-4389887347) — @vbvictor **[REGULAR]** — LGTM with nits

### Author must understand all generated code
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4209605534) — @OmarAzizi — Reviewed all generated code and understands it

### Disclose AI-tool use in PR description
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4209623157) — @unterumarmung **[REGULAR]** — Add AI usage details to PR description

### Rename PR title when check renamed
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4218021416) — @unterumarmung **[REGULAR]** — Please update the PR name

### New contributor: resolving conversations etiquette
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4189677327) — @OmarAzizi — Asks whether to resolve conversations
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4189703717) — @localspook **[REGULAR]** — Resolve if confident fully addressed, otherwise leave open

### Respond quickly to review rounds
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#pullrequestreview-4065634034) — @localspook **[REGULAR]** — Thanks for putting up with many review rounds and responding quickly

### Scope: extensions (requires expressions, inverse logic) go in separate PR
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4203017824) — @localspook **[REGULAR]** — Inverse logic separate PR; backwards-compatible
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4217230054) — @localspook **[REGULAR]** — Requires expressions separate PR/check
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4187336670) — @OmarAzizi — Author happy to add inverse as follow-up
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#pullrequestreview-4058540883) — @5chmidti **[REGULAR]** — Why not allow inverse logic option?

### Merge after a week of silence if no new comments
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4218349426) — @unterumarmung **[REGULAR]** — Will merge in a week unless new comments
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4218429645) — @localspook **[REGULAR]** — Concerns all addressed
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4267410179) — @unterumarmung **[REGULAR]** — Updated branch, set auto-merge

### Buildbot failures unrelated to patch should be confirmed
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4268051187) — @unterumarmung **[REGULAR]** — Build problems seem unrelated

### Do not leave unrelated deletions in list.rst (rename_check.py artifacts)
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3063366478) — @vbvictor **[REGULAR]** — Why was this removed in list.rst?
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3063440575) — @OmarAzizi — Probably removed by rename_check.py
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3063453766) — @OmarAzizi — Another one removed too; will fix
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#discussion_r3063524863) — @vbvictor **[REGULAR]** — Outdated entry; remove in separate PR

### Use add_new_check.py to scaffold new checks
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#pullrequestreview-4233374737) — @zwuis **[REGULAR]** — Run add_new_check.py to create a new check; see Contributing

### First-time contributors: state it and ask for direction
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#issuecomment-4384510713) — @kastiglione — First clang-tidy check; feedback welcome

### Confirm all feedback addressed in a summary comment
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#issuecomment-4393268088) — @kastiglione — Believes all review feedback addressed
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#issuecomment-4432818088) — @kastiglione — Thanks for suggestions and guidance

### Link commits that address each comment
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3214163451) — @kastiglione — done with commit link
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3214163644) — @kastiglione — done with commit link
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3214164096) — @kastiglione — updated with commit link
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3214164260) — @kastiglione — updated with commit link
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#discussion_r3215479674) — @kastiglione — commit link

### Approval with nits
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#pullrequestreview-4260840741) — @zeyi2 **[REGULAR]** — LGTM with a nit
- [PR #195974 (merged)](https://github.com/llvm/llvm-project/pull/195974#pullrequestreview-4256051468) — @localspook **[REGULAR]** — Functionality, docs solid with comments

### Use add_new_check.py for headers/docs boilerplate
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3300822814) — @zeyi2 **[REGULAR]** — add_new_check.py handles header doc link automatically
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3300816316) — @zeyi2 **[REGULAR]** — Doc title line suggestion

### Don't spam notifications with many pushes
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3432163715) — @Styx-T — Author apologises for extra notifications from pushes

### Don't pass flags check_clang_tidy.py already handles
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3300827306) — @zeyi2 **[REGULAR]** — Handled by check_clang_tidy.py; no need to pass manually

### Fix formatting before review
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#issuecomment-4539871218) — @Styx-T — Author fixed formatting

### Ping politely after a week; keep PR moving
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2972054506) — @denzor200 **[REGULAR]** — Author pings
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-3039248770) — @denzor200 **[REGULAR]** — Author pings
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-2994584782) — @denzor200 **[REGULAR]** — Author asks reviewers to re-approve

### Reviewers coordinate merge once approvals resolved
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-3039347685) — @vbvictor **[REGULAR]** — Believes all PiotrZSL comments resolved, merge next week
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-3070993383) — @vbvictor **[REGULAR]** — Asks 5chmidti for re-review; hopes to merge before release

### Keep test files tidy: all test files updated consistently
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2176066000) — @denzor200 **[REGULAR]** — Changed in all 5 test files

### Convert draft PR to "ready for review" when done
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#issuecomment-3033771231) — @vbvictor **[REGULAR]** — If finished, convert PR to ready for review

### Ask reviewers to merge on your behalf if no write access
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#issuecomment-3048614962) — @localspook **[REGULAR]** — Author has no write permissions; asks someone to merge

### Large cross-project changes: RFC before adding new module
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3080011085) — @vbvictor **[REGULAR]** — Go through an RFC before creating a new module

### Post-merge responsiveness: authors must handle buildbot breakage promptly
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3119808772) — @ronlieb — Downstream asks revert and fix
- [PR #149148 (merged)](https://github.com/llvm/llvm-project/pull/149148#issuecomment-3119844534) — @vbvictor **[REGULAR]** — Reviewer asks for logs; first failure unrelated
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#issuecomment-3067157466) — @vbvictor **[REGULAR]** — Buildbot failure seems unrelated
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#issuecomment-3069003533) — @vbvictor **[REGULAR]** — Logs related to the PR should mention clang-tidy

### Comment threads: ask maintainers when unsure; "explain questions in comments"
- [PR #146830 (merged)](https://github.com/llvm/llvm-project/pull/146830#discussion_r2183732626) — @localspook **[REGULAR]** — Author asks whether stricter const-correctness expected

### Do not include unrelated changes (accidental removal of another check's docs)
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1864218685) — @5chmidti **[REGULAR]** — Removed unrelated check's docs by mistake

### One-line unrelated CMake fix OK in same PR
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1866769994) — @EugeneZelenko **[REGULAR]** — One-line change is fine in this pull request

### Respond to rebase/CI; PR sat for over a year
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-3919346959) — @hjanuschka — Author returns after long gap for re-review

### Author struggling with rst: build docs locally
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-2518515803) — @hjanuschka — Author asks how to run docs CI locally
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-2518533471) — @carlosgalvezp **[REGULAR]** — Build with ninja docs-clang-tools-html and cmake config
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#discussion_r1871947592) — @EugeneZelenko **[REGULAR]** — You just need to look at diff

### Author learning goal: effort ok, but understand traversal modes before dismissing
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-2520081970) — @hjanuschka — Author doesn't understand difference; wants learning
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#issuecomment-2519787366) — @HerrCai0907 **[REGULAR]** — If more effort, ok to keep as is

### Reviewers expect PR description kept in sync with implemented pattern
- [PR #118074 (open)](https://github.com/llvm/llvm-project/pull/118074#pullrequestreview-2470883935) — @5chmidti **[REGULAR]** — Adjust PR comment to reflect pattern matched in last case

### Scope: defer generalization to follow-up commits
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3191740702) — @balazske — Author asks to generalize to any pointer cast
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3195984044) — @NagyDonat **[REGULAR]** — Limit to struct now; discuss generalization in follow-ups

### Mention when a check replaces a CSA alpha checker in the commit message ("move")
- [PR #153428 (open)](https://github.com/llvm/llvm-project/pull/153428#issuecomment-3190805710) — @carlosgalvezp **[REGULAR]** — It was written `move` in the commit message

### Seek reviewer consensus on renames/new docs style before merging
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#issuecomment-3303613159) — @vbvictor **[REGULAR]** — Asks if new doc style OK; then rebase and merge

### Lint failures may be fixed in separate PR
- [PR #157737 (merged)](https://github.com/llvm/llvm-project/pull/157737#issuecomment-3316279518) — @vbvictor **[REGULAR]** — code-lint failure fixed in separate PR

### list.rst: avoid unintentional edits
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2524779140) — @localspook **[REGULAR]** — Unintentional change in list.rst
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2525093388) — @denzor200 **[REGULAR]** — Author will fix

### Ping a reviewer after major rework so they can re-review
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#issuecomment-3935787692) — @denzor200 **[REGULAR]** — Author pings reviewer after serious update
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#discussion_r2525252399) — @EugeneZelenko **[REGULAR]** — See #167134 (cross-reference of related change)
- [PR #167552 (open)](https://github.com/llvm/llvm-project/pull/167552#pullrequestreview-3461405111) — @localspook **[REGULAR]** — Mostly style/wording comments for now

### Don't resolve review conversations where you answered; reviewer must hunt them
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2705714293) — @vbvictor **[REGULAR]** — Please don't resolve conversations where you give answers

### Reviewer capacity is limited; PR may take long
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#pullrequestreview-3610161896) — @vbvictor **[REGULAR]** — Reviewer reviews in off-work free time; dozen PRs waiting

### Request-changes sparingly; blocking reviews prevent merging when reviewer away
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#pullrequestreview-3696702315) — @vbvictor **[REGULAR]** — Don't "request changes" unless major blocker; discourse thread
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#pullrequestreview-3696736656) — @zeyi2 **[REGULAR]** — Approval with small typos

### Land minimal version then follow-ups
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3663888644) — @irishrover — Merge current state; options in separate commits
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2702369434) — @irishrover — Author postpones some changes to TODOs

### Ping and ask for last comments before merging
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3688866711) — @irishrover — Any other comments? Merge tomorrow
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3720083081) — @irishrover — Any new comments?
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3750698705) — @irishrover — Any new comments? Don't mind if merge?

### Summarize what changed after review round
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#issuecomment-3678011616) — @irishrover — Author lists renamed, tests added, simplifications

### Note ASan verification of reviewer concerns
- [PR #172170 (merged)](https://github.com/llvm/llvm-project/pull/172170#discussion_r2678536070) — @zeyi2 **[REGULAR]** — Reviewer verified with ASan and withdrew comment

### Unrelated changes in list.rst
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#discussion_r2635171037) — @zeyi2 **[REGULAR]** — Seems unrelated; same for others

### Don't stack PRs for the same issue; follow the issue reassignment policy (one week)
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#issuecomment-3664529250) — @zeyi2 **[REGULAR]** — Previous PR inactive; may proceed with this one
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#issuecomment-3675116704) — @zeyi2 **[REGULAR]** — Reassignment policy: ping assignee; after one week may reassign
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#issuecomment-3688685802) — @zeyi2 **[REGULAR]** — Comment in the issue linking to PR so it can be reassigned
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#issuecomment-3664553817) — @ThanSin02426 — Author willing to reopen and fix CI
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#issuecomment-3674438200) — @ThanSin02426 — Author asks for update

### Ask what is missing; don't bump too soon
- [PR #182823 (open)](https://github.com/llvm/llvm-project/pull/182823#issuecomment-3964117621) — @ThanSin02426 — Author asks what else is missing

## 14. AI-assisted / LLM-generated patch remarks (any reviewer remark about AI/LLM/Copilot/ChatGPT/generated code, low-effort PRs, reviewer burden)

### Disclose AI-tool use in PR description (required by LLVM AI Tool Policy)
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#pullrequestreview-4078027642) — @unterumarmung **[REGULAR]** — If AI was used please disclose; required by AIToolPolicy
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4209605534) — @OmarAzizi — Author used Claude; says reviewed and understands all code
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4209623157) — @unterumarmung **[REGULAR]** — Please add details about AI usage to PR description

### Reviewer shortage: expect long waits, wait for regular reviewers
- [PR #190438 (merged)](https://github.com/llvm/llvm-project/pull/190438#issuecomment-4209756823) — @unterumarmung **[REGULAR]** — Not regular reviewer so won't approve; reviewer shortage, may take a while

### Add AI-use note to PR description (bot reminder on first PRs; LLVM AI Tool Policy)
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#issuecomment-4530500359) — @github-actions[bot] — Bot welcome: follow LLVM AI Tool Use Policy; add note to PR description if AI used
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3432163715) — @Styx-T — Author: AI disclosure was accurate; added details for clarity

### Reviewer flags that fix-it/safety coverage must be established, not assumed, for AI-assisted-looking patch
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#pullrequestreview-4413260395) — @unterumarmung **[REGULAR]** — Fix-it behaviour needs more focused coverage before safe to enable
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344263835) — @unterumarmung **[REGULAR]** — Parent walk may find enclosing VarDecl; add nested-context tests

### Remove obvious/noise comments in tests (typical of generated code)
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3300808797) — @zeyi2 **[REGULAR]** — Would you please remove these comments?
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344227278) — @unterumarmung **[REGULAR]** — No comments for test cases unless extremely non-obvious
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344270370) — @unterumarmung **[REGULAR]** — Comment literally restates the function declaration
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#issuecomment-4539871218) — @Styx-T — Author removed incorrect comments from test file

### Remove unneeded doc paragraphs (verbose/generated docs)
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344106263) — @unterumarmung **[REGULAR]** — I don't think this paragraph is needed
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344120053) — @unterumarmung **[REGULAR]** — I don't think this is needed
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344120991) — @unterumarmung **[REGULAR]** — This is not needed
- [PR #199458 (open)](https://github.com/llvm/llvm-project/pull/199458#discussion_r3344124427) — @unterumarmung **[REGULAR]** — Rewrite as before/after code examples

### Reviewer used AI to brainstorm check names (then evaluated critically)
- [PR #164061 (merged)](https://github.com/llvm/llvm-project/pull/164061#issuecomment-3454143675) — @HerrCai0907 **[REGULAR]** — "I ask AI to generate 10 names and select the best"
- [PR #164061 (merged)](https://github.com/llvm/llvm-project/pull/164061#issuecomment-3458842150) — @vbvictor **[REGULAR]** — Maintainer evaluates AI names critically

## 15. Closed-unmerged PRs: why rejected or abandoned (per PR: number, title, reason, evidence links)

### PR #70621 (open, not closed): stalled
- [PR #70621 (open)](https://github.com/llvm/llvm-project/pull/70621#issuecomment-3628567370) — @vkucera — Stalled; author unresponsive; needs rebase and removal of diagnostics

### PR #90043 closed-unmerged: "Enforce SL.con.3: Add check to replace operator[] with at()" - superseded by PR 95220; changes requested for design (at() contested), map semantics, macros
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#pullrequestreview-2023102453) — @PiotrZSL **[REGULAR]** — Idea fine, implementation lacking critical parts
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2933967033) — @vbvictor **[REGULAR]** — Closed as review continues in 95220
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2158443649) — @PiotrZSL **[REGULAR]** — Contributors may submit new PR referencing this one
- [PR #90043 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/90043#issuecomment-2933901921) — @vbvictor **[REGULAR]** — Closing old/duplicate PRs

### PR #125420 closed-unmerged: "[clang-tidy] Add performance-redundant-lookup check" - closed as side effect of author deleting fork; later re-opened elsewhere
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2650807121) — @steakhal — Deleting fork closed all open PRs
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2661013140) — @steakhal — Author continues exploring semantic requirements
- [PR #125420 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/125420#issuecomment-2660924754) — @steakhal — ExprSequence-only approach hard

### PR #192683 closed-unmerged: "WIP POC for clang-tidy attributes for methods / classes" - WIP proof of concept, author cited git chaos and closed; no review
- [PR #192683 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/192683#issuecomment-4351729304) — @KHicketts — Author: "git chaos"

### PR #194796 closed-unmerged: "[clang-tidy] Migrate explicit-constructor check from google to misc and add relative aliases" - no comments in data; no review before close
- [PR #192683 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/192683#issuecomment-4351729304) — @KHicketts — (no reviewer comments recorded on 194796; see PR page)

### PR #142324 closed-unmerged: "[clang-tidy] Add misc-bool-bitwise-operation check" - approved/near-merge but superseded by PR 167552 (same title); stalled needing rebase/conflicts and false-positive handling
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#issuecomment-3070993383) — @vbvictor **[REGULAR]** — Maintainer asks for re-review hoping to merge before release
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#discussion_r2206109628) — @denzor200 **[REGULAR]** — Author reports FP in real-world code
- [PR #142324 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/142324#pullrequestreview-2932293451) — @PiotrZSL **[REGULAR]** — Approved as v1.0 with nits

### PR #147478 closed-unmerged: "[Clang-Repl] Add custom function as lambda in launchExecutor" - not a clang-tidy check (mislabelled); closed unmerged after approvals, asked to update commit message
- [PR #147478 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/147478#issuecomment-3161195092) — @vgvassilev — Asked to update commit message to reflect final changes
- [PR #147478 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/147478#pullrequestreview-3093561021) — @anutosh491 — Approved

### PR #172611 closed-unmerged: "Rename google-build-namespaces to misc-anonymous-namespace-in-header" - good-first-issue already being worked on in PR 170986; assignee policy; author closed, willing to reopen
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#issuecomment-3664430022) — @zwuis **[REGULAR]** — Duplicate of #170986
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#issuecomment-3675116704) — @zeyi2 **[REGULAR]** — Reassignment policy explained
- [PR #172611 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/172611#issuecomment-3688685802) — @zeyi2 **[REGULAR]** — Needs link in issue to reassign

### PR #182005 closed-unmerged: "[clang-tidy] Add modernize-use-init-statement check" - duplicate of WIP PR 171086 which handles safety cases
- [PR #182005 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/182005#issuecomment-3920659238) — @vbvictor **[REGULAR]** — Same check WIP in 171086
- [PR #182005 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/182005#issuecomment-3920906660) — @hjanuschka — Closing in favor of 171086

## 16. Other

### Non-clang-tidy PR in the label set: Clang-Repl test and CMake guidance (only enable tests when compiler-rt present)
- [PR #147478 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/147478#discussion_r2244621244) — @vgvassilev — Enable test only when compiler-rt detected
- [PR #147478 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/147478#discussion_r2249638268) — @vgvassilev — Move duplicated code into separate function
- [PR #147478 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/147478#discussion_r2249638405) — @vgvassilev — Drop unneeded code until it is needed

### Update commit message to reflect final changes before landing
- [PR #147478 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/147478#issuecomment-3161195092) — @vgvassilev — Update commit message to reflect final changes
