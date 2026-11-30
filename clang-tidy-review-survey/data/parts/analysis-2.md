# Analysis fragment 2 (shard-2): clang-tidy review feedback catalog

Shard: 30 PRs. References link to individual comments; `[REGULAR]` marks regular reviewers.


## 1. Check naming, module placement, aliases

### Name the check after the problem/rule, not the solution (map 1:1 to the guideline)

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2162700861) — @carlosgalvezp **[REGULAR]** — opposes PreferAtOverSubscript: conflates how to solve with what the problem is
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2163127175) — @carlosgalvezp **[REGULAR]** — want 1:1 mapping check<->rule; renaming costs 2 releases/1 year
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2163329141) — @HerrCai0907 **[REGULAR]** — agrees AvoidBoundErrors keeps consistency with guidelines
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-2120357665) — @5chmidti **[REGULAR]** — propose container-unchecked-bounds naming; rule broader than subscript
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2171147415) — @carlosgalvezp **[REGULAR]** — should be named cppcoreguidelines-pro-bounds-... as part of bounds profile
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2174017037) — @carlosgalvezp **[REGULAR]** — LGTM on name cppcoreguidelines-pro-bounds-avoid-unchecked-container-accesses
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-2134309179) — @5chmidti **[REGULAR]** — name sounds nice
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-3065087418) — @vbvictor **[REGULAR]** — name uses 'accesses' but other checks use 'access'
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2176687059) — @carlosgalvezp **[REGULAR]** — mention bounds profile in check docs

### Check names: singular/plural consistency with existing checks

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-3065087418) — @vbvictor **[REGULAR]** — other checks use access (bugprone-unchecked-optional-access)

### Pick the module that matches the source guideline (cppcoreguidelines-pro-bounds for bounds profile)

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2171147415) — @carlosgalvezp **[REGULAR]** — check is Bounds.4 so cppcoreguidelines-pro-bounds-*
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2176687059) — @carlosgalvezp **[REGULAR]** — mention in docs which profile it implements, see existing pro-bounds docs

### Rename the check when its scope grows (memcpy added); names should still fit

- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#issuecomment-2352724930) — @carlosgalvezp **[REGULAR]** — memcpy equals bit_cast; does check name still hold?
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#pullrequestreview-2332463559) — @5chmidti **[REGULAR]** — bit makes less sense with memcpy; propose alternatives
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#issuecomment-2381579958) — @carlosgalvezp **[REGULAR]** — propose bitwise-pointer-copy / cast
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#issuecomment-2389198258) — @5chmidti **[REGULAR]** — both names sound good
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#issuecomment-2378722998) — @carlosgalvezp **[REGULAR]** — pointer cast too ambiguous (reinterpret_cast)

### Class and check name should match; use rename_check.py

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792526632) — @5chmidti **[REGULAR]** — class and check have different names; use rename_check.py

### Pick a name that says what is checked (iteration order) rather than broad 'usage'

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1781678280) — @whisperity **[REGULAR]** — 'usage' too broad; suggests ...-iteration-order
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2395381696) — @vabridgers — rename to bugprone-nondeterministic-pointer-iteration-order
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1812811871) — @vabridgers — need to update to new name

### Module choice: do not create new module groups lightly (advisory vs misc/bugprone)

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1781732838) — @whisperity **[REGULAR]** — idea: advisory group akin to optin
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2384199938) — @carlosgalvezp **[REGULAR]** — why not misc? two groups lead to bikeshedding
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2384853546) — @carlosgalvezp **[REGULAR]** — bugprone sounds good

### Choose module by semantics: modernize only for actual modernization

- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#pullrequestreview-2479857079) — @5chmidti **[REGULAR]** — misc or readability, not modernize: not necessarily modernization

### Name should state the purpose (CTAD), not vague terms like 'direct'

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#pullrequestreview-2918447266) — @vbvictor **[REGULAR]** — neither make-direct nor make-function-to-direct clear; CTAD should be in name
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#pullrequestreview-3073009300) — @carlosgalvezp **[REGULAR]** — what is 'make function' and 'direct'? suggests modernize-use-ctad
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#issuecomment-3137826876) — @vbvictor **[REGULAR]** — +1 modernize-use-ctad, leave space for more patches
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140927340) — @vbvictor **[REGULAR]** — sync check name across all files; MakeFunctionToDirect leftover

### Use rename_check.py but wait for naming consensus first

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#pullrequestreview-3073009300) — @carlosgalvezp **[REGULAR]** — use rename_check.py, wait for consensus before churn

### Place new checks in the right module (readability vs modernize); use rename_check.py

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2613204094) — @vbvictor **[REGULAR]** — move check to readability with rename_check.py
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1930856021) — @4m4n-x-B4w4ne — author moved to readability and sorted alphabetically
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929554602) — @EugeneZelenko **[REGULAR]** — header banner file name

### Pick a module that fits: bugprone needs a real potential bug; otherwise misc/readability

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#pullrequestreview-2890336927) — @HerrCai0907 **[REGULAR]** — should not be bugprone: no potential bug; maybe readability
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#pullrequestreview-3052440841) — @PiotrZSL **[REGULAR]** — neither bugprone nor readability; misc is generic; wants 'design' category
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#issuecomment-2940646971) — @balazske — misc module would be best

### Check names should clearly state the subject (member function / override / virtual)

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#pullrequestreview-2848301903) — @vbvictor **[REGULAR]** — name should include method/member-function; list of candidate names
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#issuecomment-3114232481) — @5chmidti **[REGULAR]** — another name option misc-consistent-virtual-function-visibility
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#issuecomment-3160207858) — @NagyDonat **[REGULAR]** — summarises 4 candidate names, asks everyone to vote, stop bikeshedding
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#issuecomment-3160880456) — @vbvictor **[REGULAR]** — dislikes 'consistent' words ambiguity; picks override-with-different-visibility
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#issuecomment-3160770678) — @balazske — likes two names
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#issuecomment-3115860927) — @gamesh411 — implementation great; ready once name is settled
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#issuecomment-2897523642) — @balazske — renamed check; class name to follow

### Avoid vague check names; name should say what is detected

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#issuecomment-3225443493) — @carlosgalvezp **[REGULAR]** — name too vague; suggests derived-method-shadowing-base-method; use rename_check.py after consensus
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#issuecomment-3225592968) — @vbvictor **[REGULAR]** — agrees; initial idea bugprone-method-shadowing
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#issuecomment-3233903095) — @LegalizeAdulthood — also edit PR title to reflect rename
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2309268158) — @localspook **[REGULAR]** — because renamed, move release note up for alphabetical order
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2309268713) — @localspook **[REGULAR]** — alphabetical order

### Module placement: readability vs modernize; aliases across widely-applicable modules are rare

- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2414221139) — @EugeneZelenko **[REGULAR]** — maybe modernize module or alias
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2414255244) — @localspook **[REGULAR]** — readability: version-agnostic rule
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2414332507) — @localspook **[REGULAR]** — aliases mostly from style-guide modules to general ones

### Pick module by primary benefit: performance vs readability vs bugprone

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3707282305) — @vbvictor **[REGULAR]** — should be readability together with readability-redundant-*
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3707869900) — @irishrover — more about bugs or perf; maybe drop 'redundant'
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3710528393) — @dl8sd11 — temp string can cause bugs, but performance is general reason
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2661672936) — @dl8sd11 — performance-unnecessary-string-view-conversions
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2662541060) — @irishrover — shorter performance-string-view-conversions
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#pullrequestreview-3648576043) — @PiotrZSL **[REGULAR]** — name focuses on string_view but check is about std::string construction
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3742261089) — @irishrover — author defends name

### Doc heading must match check name after rename

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2659253366) — @EugeneZelenko **[REGULAR]** — heading underline/name suggestion
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2665927891) — @EugeneZelenko **[REGULAR]** — heading updated after rename
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2665928353) — @EugeneZelenko **[REGULAR]** — removal suggestion after rename

### One check per concern: do not widen the check name to anticipate future extension

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-4433004912) — @unterumarmung **[REGULAR]** — asks rename to redundant-if-statements for future sequential ifs
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-4443619234) — @vbvictor **[REGULAR]** — no; separate check for sequential ifs; opinionated

### Splitting a check: move part of existing check into new check in the right module

- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#pullrequestreview-4448522932) — @zeyi2 **[REGULAR]** — code and tests LGTM, wait for other reviewers


## 2. Belongs in clang-tidy vs static analyzer vs compiler warning (scope/need/duplication of existing checks)

### Check whether an existing check already covers the transformation

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534368663) — @PiotrZSL **[REGULAR]** — verify whether check exists for consecutive values
- [PR #122940 (open)](https://github.com/llvm/llvm-project/pull/122940#issuecomment-4965930196) — @maflcko — memcpy->std::copy; modernize-use-ranges exists but is a different transformation

### Future-work ideas should be separate checks, not scope creep

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#pullrequestreview-1970097074) — @PiotrZSL **[REGULAR]** — ideas for separate check: sorted enums, duplicate values
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534368663) — @PiotrZSL **[REGULAR]** — verify if there is check for consecutive values

### Style-enforcement checks belong in readability and need a configurable style option

- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#pullrequestreview-2039720731) — @PiotrZSL **[REGULAR]** — should be readability and configurable to pick = / () / {}
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#issuecomment-2094896488) — @carlosgalvezp **[REGULAR]** — restrict to avoid classes with initializer_list ctor; AUTOSAR exception

### Do not enforce 'modernize' for features that many users disable

- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#pullrequestreview-2039720731) — @PiotrZSL **[REGULAR]** — C++ standard 'new' isn't better; 3800 configs disable trailing-return-type

### Do not duplicate an existing check; reviewers will ask about overlap with similar checks

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-2216693588) — @njames93 — similar to pro-bounds-constant-array-index; merge? users get 2 warnings
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2267178292) — @carlosgalvezp **[REGULAR]** — two rules -> separate checks, 1:1 mapping, suppress both via NOLINT

### Keep one check per guideline rule; do not let a check 'do too much'

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2267178292) — @carlosgalvezp **[REGULAR]** — otherwise someone will want to split it later as in the past

### Scope the check to a clear, implementable subset; extensions can be follow-ups

- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#pullrequestreview-2295095189) — @HerrCai0907 **[REGULAR]** — should we forbid pointer<->number too, or only pointer->pointer?
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#issuecomment-2342851931) — @carlosgalvezp **[REGULAR]** — start with pointer-to-pointer only, as in the original paper
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1760312466) — @carlosgalvezp **[REGULAR]** — struct-wrapped pointers can be follow-up; most common pitfall covered
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1755213749) — @5chmidti **[REGULAR]** — will not detect structs containing pointers (paper r0->r1)

### Moving a static analyzer checker to clang-tidy: justify and keep the PR a pure port

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#pullrequestreview-2337619481) — @steakhal — steakhal: hard to implement; iteration alone isn't bad, need use-site understanding
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2384122319) — @whisperity **[REGULAR]** — even omniscient oracle can't prove determinism; propose archetypes (printed, sent to network)
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2400972013) — @5chmidti **[REGULAR]** — fine to limit scope but need plan for pointed-out challenges; hasSideEffects idea
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#pullrequestreview-2397513553) — @5chmidti **[REGULAR]** — +1 keep scope to porting; ran on clang;clang-tools-extra: one hit
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2435204615) — @whisperity **[REGULAR]** — add Limitations section to docs for future problems
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2440203943) — @5chmidti **[REGULAR]** — document limits in user-facing docs, high-level
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#pullrequestreview-2338473163) — @whisperity **[REGULAR]** — mention removal of alpha checkers in CSA release notes; original reviews linked
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1780995054) — @NagyDonat **[REGULAR]** — comment still says static analyzer; refer to clang-tidy

### Check conflicts with existing checks (make_shared/make_unique) and whether the transformation is actually better

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#issuecomment-2508478166) — @firewave **[REGULAR]** — will conflict with modernize-make-shared/unique; make_shared differs from new
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2094524450) — @denzor200 **[REGULAR]** — make_unique/make_shared should not be in this check or hidden behind option

### Defer extension options until requested

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2325894158) — @vbvictor **[REGULAR]** — could be an option in future; for now leave

### Checks specific to one library/framework are not accepted unless broadly applicable

- [PR #145307 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/145307#issuecomment-2996793184) — @vbvictor **[REGULAR]** — specific to userver framework

### Search for an in-flight PR/issue with the same purpose before writing a check

- [PR #122940 (open)](https://github.com/llvm/llvm-project/pull/122940#issuecomment-4965930196) — @maflcko — memcpy-to-std::copy; existing modernize-use-ranges is different
- [PR #182015 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/182015#issuecomment-3920751115) — @vbvictor **[REGULAR]** — same purpose already in review as #162741
- [PR #182015 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/182015#issuecomment-3920905750) — @hjanuschka — closed in favor of more comprehensive PR

### Check whether compiler warnings already cover it (-Wsign-conversion); justify fix-it value

- [PR #182023 (open)](https://github.com/llvm/llvm-project/pull/182023#issuecomment-3921445325) — @zwuis **[REGULAR]** — already covered by -Wsign-conversion?
- [PR #182023 (open)](https://github.com/llvm/llvm-project/pull/182023#issuecomment-3921812516) — @hjanuschka — author: warning lacks fix-it to change variable type

### Consider whether the problem is better diagnosed by a dedicated check (meta)

- [PR #195641 (open)](https://github.com/llvm/llvm-project/pull/195641#discussion_r3196234402) — @unterumarmung **[REGULAR]** — should we write a clang-tidy check for diagnosing this?

### Splitting a check: move part of existing check into new check in the right module

- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#pullrequestreview-4465718931) — @vbvictor **[REGULAR]** — lgtm overall


## 3. False positives and real-world validation on large codebases

### Add early-out checks to reduce false positives (type size, existing usage)

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434312360) — @PiotrZSL **[REGULAR]** — exclude ints/floats where separator is not needed or already used

### Consider false-positive risk of inferring intent (bitmask vs sequential enums)

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534933655) — @HerrCai0907 **[REGULAR]** — sequential values can also be a bitmap; inferring leads to FPs
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1536509965) — @5chmidti **[REGULAR]** — propose restrictions to detect linear enums with fewer FPs
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#issuecomment-2094896488) — @carlosgalvezp **[REGULAR]** — initializer_list classes: std::vector{0x12345} gotcha, skip them

### Run the check over a large real codebase (e.g. clang/lib/Basic) and post findings

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1536509965) — @5chmidti **[REGULAR]** — ran check over clang/lib/Basic with -header-filter, links to hits

### Templates: decide how dependent code and instantiations are diagnosed

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-2120357665) — @5chmidti **[REGULAR]** — template instantiations -> N diagnostics; or diagnose in template declarations
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2276150713) — @manuel-pietsch — for templates the fix does not work

### Avoid hard-coded type lists; false positives on custom/third-party containers (maps)

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1657721405) — @PiotrZSL **[REGULAR]** — don't hardcode types; boost flat_map, custom implementations
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1657723426) — @PiotrZSL **[REGULAR]** — maps could be included; only check const
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1669010781) — @PiotrZSL **[REGULAR]** — better inclusion list than exclusion list
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1669019368) — @PiotrZSL **[REGULAR]** — check at has single integer argument
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1669021320) — @PiotrZSL **[REGULAR]** — verify operator has single integer arg to exclude map calls
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-4370119622) — @stephanlachnit — user report: tons of false positives with custom map types; span lacks at()
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-4378806771) — @vbvictor **[REGULAR]** — agreed: option to warn only if at exists, like container-size-empty

### Ask 'have you run this check on some code?' and report results

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-3007034215) — @5chmidti **[REGULAR]** — Have you run this check on some code?

### Warn about potential noise to users once released; follow-up reports reveal missing validation

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-4370119622) — @stephanlachnit — post-merge FP flood report

### Evaluate at scale: report TPs and FPs on a large project

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#pullrequestreview-2337619481) — @steakhal — you mentioned evaluating at scale; what were FPs/TPs?
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#pullrequestreview-2397513553) — @5chmidti **[REGULAR]** — reviewer ran on clang and clang-tools-extra: single diagnosis, no crashes in debug build
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2395381696) — @vabridgers — provide testing results, expand upon testing

### Consider aliases/wrappers when matching (std::reference_wrapper, canonical types)

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1781649081) — @earnol — match std::reference_wrapper too; behaves like pointers

### Test the option on the LLVM codebase for false positives

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2616739514) — @vbvictor **[REGULAR]** — can be tested on LLVM codebase for false positives

### Run the check on large codebases (llvm-project) and report FPs

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2954280739) — @carlosgalvezp **[REGULAR]** — Have you tried running this check on llvm-project to see FPs?

### Beware signed overflow / UB in the check implementation itself (ASAN failures)

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2996851497) — @stellar-aria — runtime error negation of INT64_MIN

### Run on real code to decide on options for expected false positives (destructors/operators)

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#pullrequestreview-2848264935) — @PiotrZSL **[REGULAR]** — options needed to deal with big number of false positives
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#issuecomment-2891601627) — @balazske — code not finished; want to check FPs and add options
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094110495) — @PiotrZSL **[REGULAR]** — option to exclude methods by name, or base classes

### Verify multi-base inheritance false positives (std:: bases)

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2309393887) — @localspook **[REGULAR]** — false positive with std::thread plus another base
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2309874566) — @t-a-james — good spot; fixed and added unit test

### Run on libc++/boost/other template-heavy code in C++20 mode

- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#pullrequestreview-3307287491) — @vbvictor **[REGULAR]** — run on libc++/boost in c++20 mode to find FPs
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#issuecomment-3381636348) — @localspook **[REGULAR]** — ran on libc++: one FN and a significant FP in template instantiations
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#issuecomment-3363876069) — @localspook **[REGULAR]** — ran over stdexec; found two bugs

### Post a sample run on a real tree (gist) when submitting

- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#issuecomment-3793368074) — @kuhar — sample run on mlir/lib gist

### Apply check to a huge real codebase (Chromium) and report

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3715638637) — @irishrover — applied to Chromium components; patch attached
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3769514146) — @irishrover — applied to Chromium src/components few thousand files; no issues

### Run fix-its over LLVM/MLIR/Flang/Clang/libc++ and verify build and tests

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-4435870784) — @unterumarmung **[REGULAR]** — applied fix-its across LLVM, MLIR, Flang, Clang, libc++; builds ok; commit link
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-4443641601) — @vbvictor **[REGULAR]** — run-clang-tidy; clang-apply-replacements headers
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-4443675625) — @unterumarmung **[REGULAR]** — author continues header fix-it test


## 4. Options and configurability

### Provide options for strictness variants instead of hardcoding policy

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534368663) — @PiotrZSL **[REGULAR]** — would be nice to have config for none-allowed or not
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534933655) — @HerrCai0907 **[REGULAR]** — author will add options to make it strict
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1539801923) — @PiotrZSL **[REGULAR]** — doc wording for option set to false
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#pullrequestreview-2039720731) — @PiotrZSL **[REGULAR]** — configurable check: pick one of = , (), {}
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#issuecomment-2094898761) — @carlosgalvezp **[REGULAR]** — do not apply to auto variables, AUTOSAR A8-5-3

### Do not let clang-tidy take a stance on error-handling policy; make fix mode an option (none by default)

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2163611485) — @carlosgalvezp **[REGULAR]** — exceptions policy debatable; suggests FixMode enum None/at/function
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-2120357665) — @5chmidti **[REGULAR]** — should not propose at(); +1 enum option, off by default
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-2134309179) — @5chmidti **[REGULAR]** — option to enable suggesting/fixing at() or gsl::at
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2195511447) — @carlosgalvezp **[REGULAR]** — update PR title/message to reflect check no longer enforces at()

### Option defaults: document explicitly, store lists via parse/serializeStringList, put defaults at end of description

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2033096539) — @vbvictor **[REGULAR]** — explicitly state default excluded classes; put in ExcludeClasses option
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2085777832) — @vbvictor **[REGULAR]** — default exclusions shown in --dump-config; empty string disables
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2109574143) — @vbvictor **[REGULAR]** — use utils::options::serializeStringList; no need to store both
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2109529110) — @vbvictor **[REGULAR]** — use parseStringList
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2109588719) — @vbvictor **[REGULAR]** — default value at end of option description
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2193447369) — @5chmidti **[REGULAR]** — defaults at the end of option description
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1657724794) — @PiotrZSL **[REGULAR]** — overcomplicated option storage; save string in constructor
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2109589004) — @vbvictor **[REGULAR]** — single ticks not double in default value of ExcludeClasses

### Option names: do not add redundant prefixes; keep style (lower/upper) consistent

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1763745662) — @carlosgalvezp **[REGULAR]** — remove 'Subscript' prefix from options
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2033083900) — @vbvictor **[REGULAR]** — capital letters for enum option values for uniformity
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2083247746) — @paulhdk — author prefers lowercase values

### Use :option: links in docs to refer to options

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2198578493) — @vbvictor **[REGULAR]** — link to option like misc-const-correctness
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2202500584) — @paulhdk — used :option: syntax elsewhere

### Option that affects multiple checks must update all affected checks and docs

- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r1856832948) — @PiotrZSL **[REGULAR]** — option impacts MakeUniqueCheck too
- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#pullrequestreview-2458799221) — @PiotrZSL **[REGULAR]** — modifies make_unique check too; step-by-step plan, docs and release notes for both
- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r1856830797) — @PiotrZSL **[REGULAR]** — duplicate
- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r1870251412) — @5chmidti **[REGULAR]** — parameter name differs from definition

### Option should not break default behaviour; supporting multiple types/functions

- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#pullrequestreview-2479857079) — @5chmidti **[REGULAR]** — support multiple make_x best; add misc-make-smart-ptr rather than reconfigure modernize
- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#pullrequestreview-2458799221) — @PiotrZSL **[REGULAR]** — setting custom smart ptr loses shared_ptr support; alternative make-custom check

### Consider global command-line/config option instead of per-check options for cross-cutting settings

- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r2822989022) — @EugeneZelenko **[REGULAR]** — this cries to be global command-line option
- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r2823834101) — @EugeneZelenko **[REGULAR]** — other checks need refactor to replace check-specific options with global one

### Prefer one option with a list/key-value pairs over many similar options

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#pullrequestreview-2918447266) — @vbvictor **[REGULAR]** — don't like many options; use key=value list like suspicious-call-argument.Abbreviations
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2243631226) — @carlosgalvezp **[REGULAR]** — should be 1 option with semicolon-separated list
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2094525369) — @denzor200 **[REGULAR]** — must be option for list of template types and make functions

### Checks that conflict with common conventions (Doxygen comments) need an exclusion option before release

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2616739514) — @vbvictor **[REGULAR]** — need ExcludeDoxygenStyleComments; LLVM itself uses doxygen; list of patterns
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1949885504) — @PiotrZSL **[REGULAR]** — add custom regexp option ExcludedComments
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2643465303) — @vbvictor **[REGULAR]** — separate test file for option; document option
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1983662298) — @EugeneZelenko **[REGULAR]** — default ^$ means no comments excluded
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1958326699) — @EugeneZelenko **[REGULAR]** — Default is `false` with proper highlighting

### Include-inserting checks need IncludeStyle option

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1959148122) — @vbvictor **[REGULAR]** — IncludeStyle option as in other checks
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1960104959) — @stellar-aria — added IncludeStyle and storeOptions

### Add options to adapt to widespread intentional patterns (destructors, operators, less-visible change)

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094109487) — @PiotrZSL **[REGULAR]** — allow wider to narrower via config option
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2096091070) — @balazske — option added to set type of change
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2278838147) — @vbvictor **[REGULAR]** — doc for destructors option
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2278838390) — @vbvictor **[REGULAR]** — doc for operators option
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2100456068) — @EugeneZelenko **[REGULAR]** — Default value is `false`
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2114418788) — @EugeneZelenko **[REGULAR]** — Default value is empty string

### Avoid separate fix/no-fix option; use semantic option and always provide fixes

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839549980) — @vbvictor **[REGULAR]** — don't need distinct option for fixes; AllowUserDefinedBoolConversion; fix-notes
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2809758328) — @EugeneZelenko **[REGULAR]** — doc option reference
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2810326896) — @EugeneZelenko **[REGULAR]** — doc bullets for option values
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2810327121) — @EugeneZelenko **[REGULAR]** — doc bullets for option values

### Allow std::size_t vs size_t spelling: option or use underlying type

- [PR #182023 (open)](https://github.com/llvm/llvm-project/pull/182023#issuecomment-3977527188) — @EugeneZelenko **[REGULAR]** — some prefer std::size_t; use return type or option

### Support custom containers via an option; avoid duplicated hardcoded arrays

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3368058897) — @vbvictor **[REGULAR]** — 2 identical arrays reasonable?
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3368060379) — @vbvictor **[REGULAR]** — should be configurable via option for custom containers


## 5. AST matcher idioms, language-mode guards, traversal mode, performance

### Use TK_IgnoreUnlessSpelledInSource to exclude implicit code instead of manual paren/cast stripping

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434316383) — @PiotrZSL **[REGULAR]** — use TK_IgnoreUnlessSpelledInSource to exclude implicit code
- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451667533) — @PiotrZSL **[REGULAR]** — are ignoringParenCasts needed with TK_IgnoreUnlessSpelledInSource?
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534363020) — @PiotrZSL **[REGULAR]** — Exclude implicit code via TK_IgnoreUnlessSpelledInSource
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1657737303) — @PiotrZSL **[REGULAR]** — exclude implicit code via TK_IgnoreUnlessSpelledInSource like other checks

### Restrict the check to language modes where the feature exists (C++14+, std-specific tests)

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434317145) — @PiotrZSL **[REGULAR]** — Restrict this check to C++14 and later
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434319988) — @PiotrZSL **[REGULAR]** — restrict tests to std standards that support this notation

### Think about the performance of matchers and callbacks: avoid expensive lexer work before cheap filters

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#pullrequestreview-1793324847) — @PiotrZSL **[REGULAR]** — CHANGES_REQUESTED: main concern is performance of this check
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434294742) — @PiotrZSL **[REGULAR]** — algorithm not efficient, avoid multiple copies
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1545471629) — @5chmidti **[REGULAR]** — do cheap check before calling findNextTokenSkippingComments (lexer)
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1545472455) — @5chmidti **[REGULAR]** — use Lexer::getLocForEndOfToken, cheaper than findNextTokenSkippingComments
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#pullrequestreview-1961209011) — @PiotrZSL **[REGULAR]** — try getting rid of findNextTokenSkippingComments
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1632250295) — @PiotrZSL **[REGULAR]** — cheaper to exclude calls with >1 args first, then compare strings

### Move repeated conditions into a reusable AST matcher instead of duplicating

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1539795327) — @PiotrZSL **[REGULAR]** — Put this into AST matcher to avoid duplicates
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534370725) — @PiotrZSL **[REGULAR]** — avoid comparing enumerator_begin repeatedly; merge matchers

### Reuse existing built-in matchers instead of redefining them

- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1536928730) — @isuckatcs — builtin isExceptionVariable() already exists; remove redundant definition

### Handle all relevant AST node kinds (e.g. GNU binary conditional operator) or justify omission

- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451667544) — @PiotrZSL **[REGULAR]** — what about binaryConditionalOperator?
- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451848795) — @HerrCai0907 **[REGULAR]** — author: GNU extension, not worth limiting

### Generalize matcher to handle N levels (use parent rather than outside)

- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451667726) — @PiotrZSL **[REGULAR]** — use parent to handle 3 levels of conditional operators

### Use isExpansionInSystemHeader()/narrow std matchers to the real std entity

- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612258757) — @isuckatcs — matcher binds to any user-defined std::move; limit to system header
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1632250720) — @PiotrZSL **[REGULAR]** — maintainer: std namespace check is sufficient, other checks do same

### Understand the flow-sensitive limits of AST matchers; drop coverage to avoid false positives and document the limitation

- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1536933948) — @isuckatcs — optionally(hasAncestor(catch)) lets escaping throw; document as limitation
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1582398188) — @isuckatcs — lambda throw; only wrong if lambda escapes catch; needs flow-sensitive analysis
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612295069) — @isuckatcs — dropping coverage to prevent false positives is fine
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1641256322) — @5chmidti **[REGULAR]** — check should not figure out if dangling throw only called from catch; antipattern
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1536930663) — @isuckatcs — document tradeoff for throw(1, s) and ref aliases not handled
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612280236) — @isuckatcs — what does check do for foo() in try vs catch? shows execution vs source

### Avoid std:: containers/streams; use llvm::SmallVector, StringRef, APFloat

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434291278) — @PiotrZSL **[REGULAR]** — avoid std::vector, use llvm::SmallVector
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434292766) — @PiotrZSL **[REGULAR]** — do not use std::basic_string, use std::string
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434301373) — @PiotrZSL **[REGULAR]** — use llvm::StringRef::size_type
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434305535) — @PiotrZSL **[REGULAR]** — ostringstream slow and locale-dependent; use llvm::APFloat::toString
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434303517) — @PiotrZSL **[REGULAR]** — looks like llvm::count_if
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434297077) — @PiotrZSL **[REGULAR]** — std::accumulate inefficient; reserve and append
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434309644) — @PiotrZSL **[REGULAR]** — why converting to std::string, StringRef also has find
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434308420) — @PiotrZSL **[REGULAR]** — avoid number->string->number conversions
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434298551) — @PiotrZSL **[REGULAR]** — double searches; use find_first_of

### Prefer dyn_cast + null-check combined; remove useless asserts

- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590346248) — @PiotrZSL **[REGULAR]** — use dyn_cast
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590347134) — @PiotrZSL **[REGULAR]** — dyn_cast
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590347288) — @PiotrZSL **[REGULAR]** — dyn_cast + if
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590347591) — @PiotrZSL **[REGULAR]** — asserts useless: code crashes either way
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590347713) — @PiotrZSL **[REGULAR]** — should be just dyn_cast, null check elsewhere

### Exclude system headers at matcher level to reduce performance impact

- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590347397) — @PiotrZSL **[REGULAR]** — consider excluding system headers at this level for performance

### Simplify matchers: mapAnyOf, merge cxxMethodDecl, avoid binding unneeded nodes, matchesAnyListedName

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1641116774) — @5chmidti **[REGULAR]** — use matchers::matchesAnyListedName from utils/Matchers.h
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1650097645) — @5chmidti **[REGULAR]** — use mapAnyOf, merge cxxMethodDecls, drop parent binding
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1641100086) — @5chmidti **[REGULAR]** — hasParent -> ofClass
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1650097113) — @5chmidti **[REGULAR]** — no need to cast nullptr

### Use cheap name comparison (IdentifierInfo) instead of getAsString

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1690030932) — @njames93 — getName much faster than getAsString; ensure IdentifierInfo
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1702465405) — @njames93 — check isIdentifier then compare to at

### Do not handle inheritance silently; document or TODO

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1650099095) — @5chmidti **[REGULAR]** — findAlternative doesn't handle inheritance; fine until requested
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1668279438) — @paulhdk — author proposes TODO comment

### Understand traversal kinds: IgnoreUnlessSpelledInSource explanation and tradeoffs

- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1755366431) — @5chmidti **[REGULAR]** — you could change the traversal kind
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1760318775) — @5chmidti **[REGULAR]** — explains traversal skips implicit casts, instantiations, lambdas; default not changed
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1760313819) — @carlosgalvezp **[REGULAR]** — author unfamiliar with traversal kinds, asks benefit

### Guard matchers by language standard (std::bit_cast only C++20+)

- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1786530950) — @5chmidti **[REGULAR]** — bit_cast only C++20, move matcher behind condition

### Return early after diag to skip needless lookups

- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1777811660) — @5chmidti **[REGULAR]** — return right after diag to save memcpy lookup

### Null-check getNodeAs results

- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1755215093) — @5chmidti **[REGULAR]** — no need for if, x always bound
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1760312804) — @carlosgalvezp **[REGULAR]** — good practice to check nulls; cheap
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1760315363) — @5chmidti **[REGULAR]** — true; newer checks don't

### Consider aliases/wrappers when matching (std::reference_wrapper, canonical types)

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792546871) — @5chmidti **[REGULAR]** — use hasType(qualType(hasCanonicalType(...))) so aliases found
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792547405) — @5chmidti **[REGULAR]** — same canonical type reasoning
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#pullrequestreview-2337619481) — @steakhal — begin may be ADL free function; std::ranges too

### Use hasAnyName instead of multiple hasName matchers

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792542363) — @5chmidti **[REGULAR]** — change multiple hasName to hasAnyName
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792545406) — @5chmidti **[REGULAR]** — callee(functionDecl(hasAnyName(...)))

### Remove useless wrapper matchers (stmt(callExpr(...))) and unused bindings

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792548213) — @5chmidti **[REGULAR]** — no need to wrap callExpr in stmt
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792548321) — @5chmidti **[REGULAR]** — no need to wrap cxxForRangeStmt in stmt
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792556444) — @5chmidti **[REGULAR]** — remove unused binding loopVar
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792552002) — @5chmidti **[REGULAR]** — getNodeAs directly, casts become redundant
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792551049) — @5chmidti **[REGULAR]** — unnecessary cast

### Order matcher parts so cheap filters run before string comparisons

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792555503) — @5chmidti **[REGULAR]** — swap inner matchers so bail out before comparing strings
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792559874) — @5chmidti **[REGULAR]** — move after first if to avoid lookup
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792560157) — @5chmidti **[REGULAR]** — add return to exit early

### Do not use asserts that only guard bindings (unused-variable warnings in release builds)

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1818076531) — @5chmidti **[REGULAR]** — unused variable warnings in release mode because only used in asserts

### Consider TransformerClangTidyCheck / Transformer rules for simple rewrites

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2094524450) — @denzor200 **[REGULAR]** — refactor with TransformerClangTidyCheck; see abseil-cleanup-ctad

### Avoid heavy std facilities (istringstream, string copies); work with offsets and FixIt ranges

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1949881072) — @PiotrZSL **[REGULAR]** — avoid istringstream heavy due to locales
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1949882378) — @PiotrZSL **[REGULAR]** — avoid text copy; generate ranges to be replaced
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1949883741) — @PiotrZSL **[REGULAR]** — work on offsets; next token after comment
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#pullrequestreview-2607156535) — @PiotrZSL **[REGULAR]** — performance: avoid creating new strings

### Put value predicates into the AST matcher to avoid matching all integers

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#pullrequestreview-2623918688) — @HerrCai0907 **[REGULAR]** — place value check in matcher part; matching all integers costs CPU and RAM
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2666076825) — @vbvictor **[REGULAR]** — see StringConstructorCheck isBiggerThan matcher
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1974622143) — @HerrCai0907 **[REGULAR]** — unary-op-exp binding also matches bare matcher

### Use ignoringParenImpCasts and test parenthesized/unary-signed literal forms

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1966019133) — @vbvictor **[REGULAR]** — add tests +(127), (+127); ignoringParenImpCasts
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1966216068) — @vbvictor **[REGULAR]** — it should get caught; ignoringParenImpCasts
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1975965612) — @vbvictor **[REGULAR]** — experiment with ignoringParenImpCasts; state in tests which cases are not matched by design
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#pullrequestreview-2652698544) — @HerrCai0907 **[REGULAR]** — LGTM; better if parentheses supported
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#pullrequestreview-2649518338) — @HerrCai0907 **[REGULAR]** — expected behavior of +128 and -127?

### Restrict check to the language modes it supports: isLanguageVersionSupported (C vs C++)

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2999569326) — @henrickarlsson — post-merge: triggers on .c files but fix is C++ only
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2999613210) — @vbvictor **[REGULAR]** — overlooked isLanguageVersionSupported; limit to C++
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-3000542608) — @earnol — for C use limits.h macros like UINT8_MAX
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1959145177) — @vbvictor **[REGULAR]** — consider lowering C++ standard

### Do not add narrowing conditions (isPublic) that complicate matcher without real benefit

- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2011813224) — @NagyDonat **[REGULAR]** — is unless(isPublic()) necessary? increases complexity
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2022446301) — @vbvictor **[REGULAR]** — isPublic may not be necessary
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2022573334) — @balazske — author defends isPublic
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2058616603) — @NagyDonat **[REGULAR]** — remove unless(isPublic()); decided at meeting
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2075534695) — @NagyDonat **[REGULAR]** — supports keeping isPublic: misleading API
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2075556360) — @vbvictor **[REGULAR]** — protected method can be exposed as public; isProtected
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2075579800) — @NagyDonat **[REGULAR]** — rare; ok to remove visibility constraint
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2077174345) — @vbvictor **[REGULAR]** — favors removing visibility; internal bugs
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2077305252) — @balazske — removed; suspicious regardless of visibility

### Use fixed parameter indices in matchers (hasParameter) rather than generic traversal

- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2022442123) — @vbvictor **[REGULAR]** — we know how many parameters

### Reduce matching to class definition/declaration so diagnostics are not repeated in .cpp and .hpp

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2229037724) — @PiotrZSL **[REGULAR]** — only match in class def/decl; unless(isExpansionInSystemHeader) at method level
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2230548259) — @balazske — isCanonicalDecl already removes duplicates
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094109944) — @PiotrZSL **[REGULAR]** — exclude system code and add isVirtual()
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2096092582) — @balazske — inheritance from system code in non-system code detected

### Conditionally compose matchers based on options in registerMatchers

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2105674646) — @vbvictor **[REGULAR]** — move option condition into registerMatchers for speed/readability
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2120491840) — @balazske — author did not see conditional-matcher pattern in other checks
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2122444468) — @HerrCai0907 **[REGULAR]** — auto M = CheckDestructors ? xxx() : decl();

### Use matcher-level isTemplateInstantiation / TK_IgnoreUnlessSpelledInSource instead of in-check ifs

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2302079184) — @vbvictor **[REGULAR]** — use unless(isInTemplateInstantiation()) in matchers
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2302080004) — @vbvictor **[REGULAR]** — maybe works for isTemplated too
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2303619396) — @vbvictor **[REGULAR]** — since not checking templates, use TK_IgnoreUnlessSpelledInSource in setTraversal
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2303665373) — @vbvictor **[REGULAR]** — functionDecl(isTemplateInstantiation())
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2304641249) — @vbvictor **[REGULAR]** — preferred: descriptive and faster; fewer check() calls
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2303240717) — @t-a-james — author confused: isInTemplateInstantiation expects stmt
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2304434320) — @t-a-james — use ast_matchers:: qualifier; gives same results

### Consider why private methods are excluded; justify narrowing

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2303642396) — @vbvictor **[REGULAR]** — why not check private? also viable for bugs
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2304208794) — @t-a-james — author: private derived foo call is compile error

### Use SmallVector with small-buffer for temporary lists; null-check getParamDecl

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2309342351) — @localspook **[REGULAR]** — SmallVector<const CXXBaseSpecifier*, 8> for small buffer
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2309863136) — @t-a-james — SmallVector docs: keep sizeof around 64 bytes
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2310479778) — @localspook **[REGULAR]** — SmallVector used so much; no comment needed
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2312668699) — @5chmidti **[REGULAR]** — fold nullptr check into return

### Put generally useful matchers in shared headers instead of NOLINT-ing local copies

- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395809582) — @vbvictor **[REGULAR]** — dislike NOLINT; move variadic matchers to general place
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2396402172) — @localspook **[REGULAR]** — moved into ASTMatchers.h alongside similar matchers

### Reduce repetitive hasParent in anyOf; use distinct bound node names

- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395913258) — @vbvictor **[REGULAR]** — hasParent(anyOf(...)) to reduce repetition
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2396452996) — @localspook **[REGULAR]** — decl vs expr matchers cannot share anyOf; restructured
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395835471) — @vbvictor **[REGULAR]** — different matched node names for different matchers
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395826487) — @vbvictor **[REGULAR]** — do we need lambda; assign directly
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395860456) — @vbvictor **[REGULAR]** — cognitive complexity; no parens in matchers
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395830182) — @vbvictor **[REGULAR]** — use .isInvalid()

### Language-mode guards: isLanguageVersionSupported and test old standards

- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395813907) — @vbvictor **[REGULAR]** — return LangOpts.CPlusPlus11 or lower standard in tests
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2396189866) — @localspook **[REGULAR]** — added C++98 tests in separate file
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2401483609) — @vbvictor **[REGULAR]** — we could have c++03 here too

### Use hasAnyName with fully qualified names; move argument count into matcher

- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2723468438) — @zwuis **[REGULAR]** — hasAnyName with ::llvm names; NamedDecl::getName()
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2723481399) — @zwuis **[REGULAR]** — move argumentCountIs(2) into matcher
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2723472069) — @zwuis **[REGULAR]** — use assert; check() only called when matcher matches
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724590041) — @vbvictor **[REGULAR]** — combined assert of nodes
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724698644) — @kuhar — author: anti-pattern to combine assertions

### LLVM-specific checks may hard-code IS_LLVM and use maps for replacements

- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2723853497) — @vbvictor **[REGULAR]** — always use IS_LLVM without options
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2723855250) — @vbvictor **[REGULAR]** — store replacements in map

### Avoid hasDescendant plus exclusions; use ignoringParenImpCasts for precision and performance

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2678983235) — @localspook **[REGULAR]** — inelegant hasDescendant; avoid for better performance
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2679398221) — @irishrover — author tried alternative

### Merge duplicated matchers; subclass relationships (CXXTemporaryObjectExpr)

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2666146856) — @localspook **[REGULAR]** — RedundantStringConstruction and TemporaryObject duplicates
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2674211419) — @localspook **[REGULAR]** — explicit exclusion of copy/move ctor unnecessary
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2678963829) — @localspook **[REGULAR]** — string literal matched by IsCharPointerOrArray
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2676590496) — @localspook **[REGULAR]** — move constructor still there

### Convert impossible-null branches to assertions; remove unused bindings

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2666154004) — @localspook **[REGULAR]** — assert if never happens
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2676596062) — @localspook **[REGULAR]** — call binding unused
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2676605186) — @localspook **[REGULAR]** — null tests should be assertions
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2711768270) — @vbvictor **[REGULAR]** — assert(RedundantExpr && ParamExpr && OriginalExpr)
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2677167417) — @irishrover — author removes

### Match outermost construct in the matcher instead of walking parents/memoizing

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839866154) — @vbvictor **[REGULAR]** — use matcher unless(hasParent(ifStmt)) so check always gets outermost if
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3067879461) — @vbvictor **[REGULAR]** — also write unless(hasElse())
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839850079) — @vbvictor **[REGULAR]** — merge copy-pasted getMergeChain variants using predicate
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839785106) — @vbvictor **[REGULAR]** — place copy-paste into another function
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839835043) — @vbvictor **[REGULAR]** — just return empty
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839774697) — @vbvictor **[REGULAR]** — do language check on caller side
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839753853) — @vbvictor **[REGULAR]** — place in lexer utils
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839758106) — @vbvictor **[REGULAR]** — create LocationUtils.cpp

### Use assert for invariants rather than null-check branches

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839623688) — @vbvictor **[REGULAR]** — assert()
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839768161) — @vbvictor **[REGULAR]** — if without then impossible; assert
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839771210) — @vbvictor **[REGULAR]** — same assert
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839782702) — @vbvictor **[REGULAR]** — assert()?
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839789002) — @vbvictor **[REGULAR]** — assert()?
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839791343) — @vbvictor **[REGULAR]** — assert()?
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3236269229) — @vbvictor **[REGULAR]** — do we need this if? IgnoreParenImpCasts can't be null

### Non-const ASTContext needed for getParents()

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3327233794) — @unterumarmung **[REGULAR]** — getParents uses non-const parent map; cannot be const ASTContext&
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3327234598) — @unterumarmung **[REGULAR]** — isAttributedIf needs non-const ASTContext

### Use llvm containers/algorithms instead of hand-rolled loops

- [PR #182085 (open)](https://github.com/llvm/llvm-project/pull/182085#discussion_r2825042524) — @EugeneZelenko **[REGULAR]** — DenseSet?
- [PR #182085 (open)](https://github.com/llvm/llvm-project/pull/182085#discussion_r2825048023) — @EugeneZelenko **[REGULAR]** — LLVM equivalent of Python endswith for tuple?
- [PR #182085 (open)](https://github.com/llvm/llvm-project/pull/182085#discussion_r2834544666) — @hjanuschka — llvm::any_of with ends_with

### Never recover semantics by scraping source text; match AST shapes precisely

- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#pullrequestreview-4086120343) — @unterumarmung **[REGULAR]** — find('<'), lhs. prefix checks, special-casing (): brittle
- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3061249523) — @unterumarmung **[REGULAR]** — what if parameter name is not lhs/rhs?
- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3061252948) — @unterumarmung **[REGULAR]** — what about ==, != and others?

### Use TK_IgnoreUnlessSpelledInSource

- [PR #195641 (open)](https://github.com/llvm/llvm-project/pull/195641#discussion_r3181638575) — @unterumarmung **[REGULAR]** — should TK_IgnoreUnlessSpelledInSource be used?
- [PR #195641 (open)](https://github.com/llvm/llvm-project/pull/195641#discussion_r3185921235) — @zeyi2 **[REGULAR]** — author forgot; thanks

### Use StringRef/Twine; static instead of anonymous namespace; assert for matcher invariants

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3121779525) — @zeyi2 **[REGULAR]** — use StringRef like other places
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3124147363) — @zeyi2 **[REGULAR]** — StringRef style suggestion; keep std::string where owning needed
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3216189839) — @zwuis **[REGULAR]** — use static instead of anon ns
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3216191094) — @zwuis **[REGULAR]** — use StringRef
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3216196022) — @zwuis **[REGULAR]** — assert: check called only if matchers match
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3216197642) — @zwuis **[REGULAR]** — assert: we expect matchers work
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3216227152) — @zwuis **[REGULAR]** — use llvm::Twine
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3121903741) — @moar55 — author asks how to convert Twine to StringRef
- [PR #195641 (open)](https://github.com/llvm/llvm-project/pull/195641#discussion_r3196175788) — @zwuis **[REGULAR]** — use DefaultUnreachable or drop Default
- [PR #195641 (open)](https://github.com/llvm/llvm-project/pull/195641#discussion_r3196180437) — @zwuis **[REGULAR]** — use assert


## 6. Diagnostic message wording

### Diagnostic should say what is wrong and what to do, not just 'readability issue'

- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451668505) — @PiotrZSL **[REGULAR]** — add hint in form 'whats wrong, what to do'
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534364810) — @PiotrZSL **[REGULAR]** — no need to mention readability issue; say enum init not consistent
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534376805) — @PiotrZSL **[REGULAR]** — just say this is about consistency
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1539799056) — @PiotrZSL **[REGULAR]** — suggested wording for zero-initial-value diag
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1545493704) — @5chmidti **[REGULAR]** — diagnostic wording ambiguous; reword
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1545518540) — @5chmidti **[REGULAR]** — suggested 'explicitly initialize all, none or only the first enumerator'

### Keep diagnostics factually accurate against the standard

- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1536920794) — @isuckatcs — standard says terminate always called; message should reflect
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612267233) — @isuckatcs — empty throw has no operands; fix wording 'empty throw'
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1641266081) — @5chmidti **[REGULAR]** — reword: no exception currently being handled

### Stream source ranges into the diagnostic

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1536360736) — @5chmidti **[REGULAR]** — no need for ->getName(); name auto-quoted when streaming decl
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1641252710) — @5chmidti **[REGULAR]** — Please stream the source ranges into the diagnostic
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1641123650) — @5chmidti **[REGULAR]** — stream source ranges so caret underlines
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1755214513) — @5chmidti **[REGULAR]** — stream the source range into the diagnostic
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1760319870) — @5chmidti **[REGULAR]** — shows caret vs ~~~~ underline and fix-it highlighting

### Diagnostic text should be a single use string inline in diag(), not a global constexpr

- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451667298) — @PiotrZSL **[REGULAR]** — put text in diag, used once; easier to find

### Diagnostic messages start lower-case, no trailing period

- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590339550) — @PiotrZSL **[REGULAR]** — diagnostic in lower case

### Use %select in diagnostics instead of helper that builds names

- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590347885) — @PiotrZSL **[REGULAR]** — use %select instead of getInitializerStyleName
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590347887) — @PiotrZSL **[REGULAR]** — use %select

### Streaming source ranges and highlighting the minimal token range

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1641123650) — @5chmidti **[REGULAR]** — add getSourceRange to each diagnostic for ~~~ underline
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1669011971) — @PiotrZSL **[REGULAR]** — do not pass whole range; location suffices
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1669013057) — @PiotrZSL **[REGULAR]** — range too wide; highlight only operator[]
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1677235557) — @5chmidti **[REGULAR]** — try getNameInfo().getSourceRange()

### Use ' quotes around code in diagnostics ('operator[]')

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1650111543) — @5chmidti **[REGULAR]** — code-like things in diagnostics use upticks
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2193444923) — @5chmidti **[REGULAR]** — diag message with quotes

### Use %select/%0 formatting instead of concatenating strings in diagnostics

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2193438837) — @5chmidti **[REGULAR]** — use % formatting instead of concatenating strings
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-3007034215) — @5chmidti **[REGULAR]** — %select example for conditional message

### Wrap code identifiers in diagnostics with single quotes

- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1777819864) — @5chmidti **[REGULAR]** — wrap std::bit_cast and memcpy in '

### Do not make false safety claims in docs/messages (bit_cast still UB)

- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1755352388) — @5chmidti **[REGULAR]** — bit_cast not safe from UB; say 'much safer'

### Diagnostics start lower-case, no leading capital

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792550057) — @5chmidti **[REGULAR]** — clang-tidy diagnostics start lower-cased

### Diagnostic should be anchored at the relevant range, not the r-paren

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792558575) — @5chmidti **[REGULAR]** — diagnostic anchored at r-paren seems off; use range init

### Diagnostics lowercase, language constructs in ticks, no trailing/leading sentences

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148375627) — @vbvictor **[REGULAR]** — diagnostic start lowercase; ticks for constructs
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1976604872) — @HerrCai0907 **[REGULAR]** — message suggestion with quotes
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1959934634) — @HerrCai0907 **[REGULAR]** — use llvm format string with %0 instead of std::to_string
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148368061) — @vbvictor **[REGULAR]** — do we need std::to_string here?

### Diagnostic should tell the user how to fix the code

- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2022346092) — @vbvictor **[REGULAR]** — specify how a user can make code correct; consider changing type

### Diagnostic wording: avoid leading 'this'; include class names when helpful; keep messages short

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094110148) — @PiotrZSL **[REGULAR]** — prefer '%0 is inherited as %1 here'; dislikes 'this'
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094109287) — @PiotrZSL **[REGULAR]** — consider adding 'to %3 in class %4'
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2096090250) — @balazske — will it make message too long?

### Diagnostic: dump names, use %0/%1 formatting, no getNameAsString

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2303639952) — @vbvictor **[REGULAR]** — use formatting via %1, %2 like other diags
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2303640774) — @vbvictor **[REGULAR]** — helpful to dump method name in note
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2312668023) — @5chmidti **[REGULAR]** — no need getNameAsString; named decls auto-printed and quoted
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2325847710) — @vbvictor **[REGULAR]** — diag with quotes and class %1

### Stream AST types and source ranges directly into diagnostics

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2666311778) — @localspook **[REGULAR]** — prefer streaming AST types into diagnostics
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2667513404) — @irishrover — without getAsString warnings show aka types; ok?
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2668602348) — @vbvictor **[REGULAR]** — yes ok
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2669060115) — @localspook **[REGULAR]** — explicit token range redundant

### Emit notes on each relevant statement; wording of notes

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839531608) — @vbvictor **[REGULAR]** — emit notes on each if to merge
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3215253677) — @vbvictor **[REGULAR]** — note text 'nested if statement to merge declared here'
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3215254020) — @vbvictor **[REGULAR]** — 'nested if statements can be merged together'

### Place diag text in a variable and reuse

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839631280) — @vbvictor **[REGULAR]** — place diag text into separate variable

### Avoid jargon ('idiom') in diagnostics

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3368119158) — @vbvictor **[REGULAR]** — don't use 'idiom' in diagnostics; use 'erase-%1'

### Diagnostic wording suggestion

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3216230129) — @zwuis **[REGULAR]** — prefer %0 over erase-%1 idiom
- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#discussion_r3372351318) — @zeyi2 **[REGULAR]** — switch statement without labels has no effect


## 7. Fix-it safety and correctness

### Decide deliberately whether a bugprone check offers fix-its; explain the tradeoff

- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451668758) — @PiotrZSL **[REGULAR]** — remove 'Yes' from docs: this check does not provide fixes
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1537144773) — @PiotrZSL **[REGULAR]** — maintainer avoids fixits in bugprone checks; devs apply blindly
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1536919192) — @isuckatcs — how about adding a FixItHint?
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1538285341) — @isuckatcs — goal is convenient fix; other bugprone checks offer fixits
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1560017371) — @isuckatcs — fix could introduce unused variable; agree to skip
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1641276716) — @5chmidti **[REGULAR]** — diagnostic could emit fix-it removing arg, always correct

### Compute fix-it locations with lexer utilities and test CHECK-FIXES on whole lines

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434319258) — @PiotrZSL **[REGULAR]** — CHECK-FIXES verify entire source line so ; or = not removed
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534375424) — @PiotrZSL **[REGULAR]** — insert at end of enum constant regardless of comments
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1539775448) — @PiotrZSL **[REGULAR]** — you need location of end of token
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#pullrequestreview-1970097074) — @PiotrZSL **[REGULAR]** — checked how it behaves when comma on next line

### Guard fix-its against string-handling edge cases (prefixes 0X, suffixes, missing 'e')

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434295754) — @PiotrZSL **[REGULAR]** — what if it starts with 0X or ends with 0B
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434310814) — @PiotrZSL **[REGULAR]** — no 'e' char -> buffer overflow
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434300869) — @PiotrZSL **[REGULAR]** — may not be postfix; use rfind-first-not-of

### Fix-its that hide narrowing conversions: attach to notes or document

- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590349103) — @PiotrZSL **[REGULAR]** — hides narrowing; attach fixes to notes and document
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590349230) — @PiotrZSL **[REGULAR]** — shouldn't it also change A(3) into A{3}

### Do not let clang-tidy take a stance on error-handling policy; fixes may be blindly applied by junior devs

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2163611485) — @carlosgalvezp **[REGULAR]** — unwanted fix-it may force people to disable a great check; juniors blindly follow

### Do not offer fix-its that depend on compiler flags like exceptions

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2163315860) — @HerrCai0907 **[REGULAR]** — exception info in LangOptions

### Verify the fix target exists and is accessible/const-compatible before suggesting

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1650098207) — @5chmidti **[REGULAR]** — check at() accessibility, constness and refs
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1657731471) — @PiotrZSL **[REGULAR]** — finding .at should be a matcher
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2276150713) — @manuel-pietsch — Function mode does not check valid function exists; templates fix doesn't work

### Handle empty-argument/edge call forms (C++23 empty operator[]) deliberately

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2188674051) — @5chmidti **[REGULAR]** — FixFunction must support f(a); enablement flag for no-arg subscript
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2190837428) — @5chmidti **[REGULAR]** — add FixFunctionEmptyArgs defaulting to FixFunction
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-3007034215) — @5chmidti **[REGULAR]** — if FixFunctionEmptyArgs empty still issue diagnostic without replacement
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2193444923) — @5chmidti **[REGULAR]** — show how to share Diag object and conditional fixits
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2193478970) — @vbvictor **[REGULAR]** — nit no braces for if/else with Diag << FixItHint

### Produce the best fix-it form (std::pair p = {...} / make_tuple) and be silent where unsafe

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2094524450) — @denzor200 **[REGULAR]** — better FixItHint with std::pair
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2094524829) — @denzor200 **[REGULAR]** — forgot make_tuple
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2178162930) — @denzor200 **[REGULAR]** — std::cref arg: check must be silent

### Make fix-its minimal: replace/remove small ranges instead of rebuilding expressions

- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2723870751) — @vbvictor **[REGULAR]** — replacement logic too complex; remove inner call, rename outer name only
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724255354) — @zwuis **[REGULAR]** — SourceRange vs CharSourceRange explanation
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724267764) — @kuhar — CallExpr has no left paren location
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724272835) — @zeyi2 **[REGULAR]** — left paren needs manual Lexer lookup
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724283825) — @zwuis **[REGULAR]** — getLocWithOffset doesn't skip whitespace
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724304129) — @kuhar — switched to findNextTokenSkippingComments with tests
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724274725) — @kuhar — Lexer::getLocForEndOfToken

### Fix-its must not change overload resolution semantics

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#pullrequestreview-3646685508) — @zeyi2 **[REGULAR]** — reproducer: f(std::string) -> f(const char*) overload changes behavior
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3733399415) — @irishrover — author declines wrapping in std::string_view: bad pattern; noise
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3806623872) — @irishrover — author replies later on same issue

### Fix-its must not generate wrong code for multi-arg constructors

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2708053606) — @zeyi2 **[REGULAR]** — std::string("Hello, world", 5) could be mis-fixed; add argumentCountIs(1)
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#pullrequestreview-3681836344) — @zeyi2 **[REGULAR]** — verify behavior before shipping
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2660091257) — @zeyi2 **[REGULAR]** — potential FN: std::string(s) copy

### Fix-it ranges: use CharSourceRange/Lexer::makeFileCharRange directly

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3236297082) — @vbvictor **[REGULAR]** — pass getCharRange directly into Lexer::makeFileCharRange
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3236298958) — @vbvictor **[REGULAR]** — ditto
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839745829) — @vbvictor **[REGULAR]** — simplify getIfConditionRange
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839759802) — @vbvictor **[REGULAR]** — rename getIfConditionText

### Fix-its must not synthesize colliding temporaries or assume mirrored RHS

- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#pullrequestreview-4086120343) — @unterumarmung **[REGULAR]** — RHS reconstruction by mirroring LHS not guaranteed; no guard against name collisions
- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3061226553) — @unterumarmung **[REGULAR]** — why introduce new variables instead of calling method?

### Offer fix-its where a safe replacement exists

- [PR #195641 (open)](https://github.com/llvm/llvm-project/pull/195641#pullrequestreview-4220174255) — @unterumarmung **[REGULAR]** — Can we have fixits here?


## 8. Macros, templates, system headers, implicit code

### Handle macros: literals behind macros and macro arguments must be tested and handled

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434315428) — @PiotrZSL **[REGULAR]** — may not work if number is behind macro
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434318285) — @PiotrZSL **[REGULAR]** — add tests where number is behind macro or macro argument
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534378092) — @PiotrZSL **[REGULAR]** — add tests with macros, enum constant name behind macro
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1545542265) — @PiotrZSL **[REGULAR]** — unless(isMacro())?
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#issuecomment-2024246295) — @HerrCai0907 **[REGULAR]** — getLocWithOffset does not work for macro; findNextToken more precise

### Exclude system headers / code you cannot change

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434312360) — @PiotrZSL **[REGULAR]** — consider excluding system code, skip when separator already used

### Templates: decide how dependent code and instantiations are diagnosed

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-2120357665) — @5chmidti **[REGULAR]** — templates: ignore instantiations and diagnose in templates; check dependent types
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1709183714) — @paulhdk — TK_IgnoreUnlessSpelledInSource breaks template test; how to handle
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1657737303) — @PiotrZSL **[REGULAR]** — exclude implicit code via TK_IgnoreUnlessSpelledInSource

### Options: handle contributors' implicit-code and macros

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1641116774) — @5chmidti **[REGULAR]** — exclusions need :: prefix (qualified names)

### Template instantiations must not trigger diagnostics; test pack expansion and deduction guides

- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#issuecomment-3381636348) — @localspook **[REGULAR]** — check shouldn't fire in template instantiations
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#issuecomment-3358862191) — @zwuis **[REGULAR]** — handle pack expansion?
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#issuecomment-3358890265) — @localspook **[REGULAR]** — existing logic handles
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#issuecomment-3434828920) — @zwuis **[REGULAR]** — LGTM if tests with deduction guides
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#issuecomment-3440741412) — @localspook **[REGULAR]** — found FN with deduction guides


## 9. Tests

### Add tests for macros, implicit code, and edge cases reviewers can think of

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434318285) — @PiotrZSL **[REGULAR]** — tests for macro and macro arg
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r2088960970) — @denzor200 **[REGULAR]** — add test 12*1000*1000 case from issue
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1534378092) — @PiotrZSL **[REGULAR]** — tests with macros
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1536930663) — @isuckatcs — add testcase where exception object is moved before rethrow
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1894680886) — @denzor200 **[REGULAR]** — add test copy-then-throw e1 with CHECK-MESSAGES
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590348880) — @PiotrZSL **[REGULAR]** — add tests with some macros

### Do not duplicate shared test stubs ad hoc; system-header-simulator idea

- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1582389135) — @isuckatcs — static analyzer has system-header-simulator-cxx.h; clang-tidy could use similar
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1608919530) — @PiotrZSL **[REGULAR]** — separate change as std::move duplicated in multiple tests
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1582389435) — @isuckatcs — std::move stub signature should match real one

### Test stubs of standard library entities should match real signatures and system-header behaviour

- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612258757) — @isuckatcs — tests cannot use system headers; platform dependent

### Place RUN lines at the top of test files

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1641070984) — @5chmidti **[REGULAR]** — RUN lines should be at the top of the file

### Tests must pass under all C++ standards the check supports; use #ifdef + multiple RUN lines

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2033078327) — @vbvictor **[REGULAR]** — remove -std flag so tests pass in all standards
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2083315640) — @vbvictor **[REGULAR]** — one file with multiple RUN lines and defines, ifdef CXX_23
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2083515078) — @paulhdk — used -check-suffixes
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2109345219) — @paulhdk — split tests using split-file

### Use CHECK-FIXES suffixes and CHECK-MESSAGES-<suffix>-NOT correctly

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2193456821) — @5chmidti **[REGULAR]** — use -NOT pattern with real example instead of CHECK-FIXES-NOT
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2198543285) — @5chmidti **[REGULAR]** — NOT directive needs matching suffix

### Add test with map as argument and in-range examples

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1657741053) — @PiotrZSL **[REGULAR]** — test with map as an argument should be added
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1650099801) — @5chmidti **[REGULAR]** — example misleading: out-of-range index; use vector

### Test aliased/typedef forms of the type under check

- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1760322734) — @5chmidti **[REGULAR]** — add using IntPtr = int*; aliased types should be tested

### Keep simulated system headers minimal; refactor shared simulators in separate PRs

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1781682769) — @whisperity **[REGULAR]** — 1450 lines of template simulation; minify to what is needed
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2384046588) — @whisperity **[REGULAR]** — do such things in separate PRs
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2395381696) — @vabridgers — break up simulation header files

### CHECK-MESSAGES must pin the line with [[@LINE-n]]

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1781684861) — @whisperity **[REGULAR]** — LIT files force match against line number with relative numbers

### Test examples in docs: complete with types

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1781680847) — @whisperity **[REGULAR]** — example should be reasonably complete with types

### Tests: type aliases, macros, template params

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#pullrequestreview-2918447266) — @vbvictor **[REGULAR]** — enhance tests with type aliases, macros, template parameters
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140938194) — @vbvictor **[REGULAR]** — no test uses unless(hasParen); explain why needed
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2178162930) — @denzor200 **[REGULAR]** — negative test: make_tuple with cref must not warn

### Test tricky comment layouts (multi-line followed by code, two comments on one line)

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929538660) — @HerrCai0907 **[REGULAR]** — add test: multi-line /* */ followed by code
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1949900308) — @PiotrZSL **[REGULAR]** — test with two comments on same line

### Do not require the newest language mode in RUN lines unless needed (-std=c++98-or-later)

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r2123936053) — @vbvictor **[REGULAR]** — is c++11 mode necessary?

### Separate test file for option variants

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2643465303) — @vbvictor **[REGULAR]** — use-cpp-style-comments-doxygen.cpp

### Do not use real system headers in tests; mimic typedefs by hand

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148570274) — @vbvictor **[REGULAR]** — don't use real headers; write int8_t typedefs by hand
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148562041) — @vbvictor **[REGULAR]** — add CHECK-FIXES for the header you include

### Tests with c++11-or-later must compile with any compiler supporting it

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1959923652) — @vbvictor **[REGULAR]** — tests should compile with any c++11-capable compiler

### Add tests for magic values in statements/expressions

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1966019133) — @vbvictor **[REGULAR]** — tests with values in if, for

### Update tests together with message changes

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148388600) — @vbvictor **[REGULAR]** — tests will fail now; update them

### Add tests for inheritance and templates

- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2022328495) — @vbvictor **[REGULAR]** — tests for inheritance Base::SetX
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2022331434) — @vbvictor **[REGULAR]** — templated class + templated method
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2075179621) — @balazske — author added tests

### Test destructors, operators and using-declarations explicitly

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094111047) — @PiotrZSL **[REGULAR]** — code does not verify operators/destructors; tests missing
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094111441) — @PiotrZSL **[REGULAR]** — what about using declaration changing visibility?
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094111785) — @PiotrZSL **[REGULAR]** — missing tests destructor, operators, using declaration
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#pullrequestreview-2848264935) — @PiotrZSL **[REGULAR]** — missing scenarios

### Use CHECK-MESSAGES consistently (not CHECK-NOTES alone)

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2278840504) — @vbvictor **[REGULAR]** — why CHECK-NOTES here and CHECK-MESSAGES everywhere else
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2278840942) — @vbvictor **[REGULAR]** — same for CHECK-NOTES

### Test notes diagnostics too; typedef'd parameter types

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2325848527) — @vbvictor **[REGULAR]** — write tests for this diag too
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2325896276) — @vbvictor **[REGULAR]** — test with typedef over int; MyInt const I

### Add tests for deduction guides and pack expansions

- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#issuecomment-3434828920) — @zwuis **[REGULAR]** — add tests with deduction guides
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#issuecomment-3440741412) — @localspook **[REGULAR]** — testing found a false negative

### Test that fix-its preserve comments and whitespace

- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724259931) — @zeyi2 **[REGULAR]** — add test that comments preserved
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724283825) — @zwuis **[REGULAR]** — whitespace before paren test
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724284875) — @kuhar — author adds testcase

### Test all character types and standards (u8/u16, C++17-or-later)

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2660085065) — @zeyi2 **[REGULAR]** — add tests for u8string/u16string
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2666318736) — @localspook **[REGULAR]** — check works in C++17+; test in all those versions (-std=c++17-or-later)
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2669105415) — @localspook **[REGULAR]** — RUN line suggestion
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2669076407) — @localspook **[REGULAR]** — RUN line suggestion c++20

### Use -std=c++NN-or-later in RUN lines; split test files per standard; test lines not too long

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839615687) — @vbvictor **[REGULAR]** — use or-later everywhere
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3067877068) — @vbvictor **[REGULAR]** — can we use 11-or-later? cover c++14
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-4580400937) — @unterumarmung **[REGULAR]** — split test file by standard; simplifies RUN/CHECK
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3329668443) — @vbvictor **[REGULAR]** — avoid overly long lines even if no formatting
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3329671341) — @vbvictor **[REGULAR]** — duplicate code in per-check test include

### Add test for condition with bool-like call

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839619551) — @vbvictor **[REGULAR]** — test cond(1) with make_bool_like()

### Rewriting checks need broad positive AND negative test coverage

- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#pullrequestreview-4086120343) — @unterumarmung **[REGULAR]** — tests cover one happy path; need near-miss, macros, templates, concepts, <=>

### Use the universal std mock (#include <vector>) instead of hand-written mocks; keep mocks complete

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3121773078) — @zeyi2 **[REGULAR]** — %check_clang_tidy includes universal std mock; just #include <vector>
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#issuecomment-4404056406) — @moar55 — author: std::string lacks .end() though universal mock exists
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#pullrequestreview-4260570710) — @zwuis **[REGULAR]** — std::string::begin/end missing in std mock; fix them

### Use real line and column numbers in CHECK-MESSAGES; no fixes for negative cases; template tests

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3368108743) — @vbvictor **[REGULAR]** — use real line + column numbers
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3368110592) — @vbvictor **[REGULAR]** — test template foo(std::vector<T>)
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3368111314) — @vbvictor **[REGULAR]** — don't write fixes for negative cases
- [PR #195641 (open)](https://github.com/llvm/llvm-project/pull/195641#discussion_r3181632846) — @unterumarmung **[REGULAR]** — drop check name after first CHECK directive
- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#discussion_r3372351318) — @zeyi2 **[REGULAR]** — CHECK-MESSAGES format same as other places

### -std=c++NN-or-later

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3368119519) — @vbvictor **[REGULAR]** — -std=c++20-or-later
- [PR #195641 (open)](https://github.com/llvm/llvm-project/pull/195641#discussion_r3181665681) — @unterumarmung **[REGULAR]** — --std=c++98-or-later?

### Message CHECK lines use +2 offsets with exact columns

- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401690685) — @zeyi2 **[REGULAR]** — CHECK-MESSAGES line offsets


## 10. Documentation (.rst, examples, options docs, list.rst, alias docs, sphinx warnings)

### Documentation should include source-code examples

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434317635) — @PiotrZSL **[REGULAR]** — add examples in a form of source code
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1582378141) — @isuckatcs — show slicing example with code-block
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612280236) — @isuckatcs — add the second example to docs: execution matters

### Document known limitations and the lack of flow-sensitive analysis

- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1536930663) — @isuckatcs — document tradeoffs/limitations
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612281289) — @isuckatcs — check does not perform flow-sensitive analysis, may produce false positives
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1536933948) — @isuckatcs — document escaping throw; limitation

### Do not duplicate global docs (NOLINT) in per-check docs

- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612283778) — @isuckatcs — include NOLINT example in doc
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1632252694) — @PiotrZSL **[REGULAR]** — maintainer: documented in main docs, not duplicated per check

### Proofread docs wording and typos; reviewers will suggest rewrites

- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451668027) — @PiotrZSL **[REGULAR]** — suggested summary sentence for docs
- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451669042) — @PiotrZSL **[REGULAR]** — suggested docs intro sentence
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1539809855) — @PiotrZSL **[REGULAR]** — suggested option docs sentence
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1582386071) — @isuckatcs — doc wording suggestion
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1582386213) — @isuckatcs — doc wording suggestion
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1582386645) — @isuckatcs — doc wording suggestion
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612273288) — @isuckatcs — doc wording suggestion
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612275663) — @isuckatcs — doc wording suggestion
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1612289035) — @isuckatcs — a move is not technically a copy
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#pullrequestreview-2026656756) — @HerrCai0907 **[REGULAR]** — approved code; non-native speaker cannot review docs well

### Keep release notes first line, docs first line and doxygen summary in sync

- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#pullrequestreview-1821116562) — @PiotrZSL **[REGULAR]** — LGTM; sync first line of release notes, doc, doxygen
- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1452016644) — @PiotrZSL **[REGULAR]** — doxygen comment matches docs summary

### Docs: sync class comment with docs; add in-class initialization example

- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590348727) — @PiotrZSL **[REGULAR]** — sync with class comment
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590348813) — @PiotrZSL **[REGULAR]** — add example with in-class initialization

### Documentation first sentence should match release note and class comment

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1641126613) — @5chmidti **[REGULAR]** — Implements vs Enforce; sentence same as release note and first sentence
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1636550422) — @EugeneZelenko **[REGULAR]** — synchronize with statement in Release Notes
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1636658630) — @EugeneZelenko **[REGULAR]** — use the one in release notes
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1657736078) — @PiotrZSL **[REGULAR]** — should be same as in release notes
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1763740885) — @carlosgalvezp **[REGULAR]** — rephrase first sentence
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2109580002) — @vbvictor **[REGULAR]** — Finds calls ... uniform with others
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1650113621) — @5chmidti **[REGULAR]** — these three should always be the same
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1789089448) — @EugeneZelenko **[REGULAR]** — synchronize with first statement in documentation
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792559156) — @5chmidti **[REGULAR]** — add release note sentence to docs too
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1818071845) — @5chmidti **[REGULAR]** — docs should say it finds sorting-like algorithms on containers of pointers
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1818072726) — @5chmidti **[REGULAR]** — same wording suggestion
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140925087) — @vbvictor **[REGULAR]** — sync with docs first sentence, identical
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140961366) — @EugeneZelenko **[REGULAR]** — synchronize with Release Notes statement
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140958911) — @EugeneZelenko **[REGULAR]** — suggested first sentence
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140960673) — @EugeneZelenko **[REGULAR]** — Single sentence is enough

### Keep docs from duplicating implementation lists; give examples

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1763744195) — @carlosgalvezp **[REGULAR]** — don't maintain list in two places; be generic
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2188669703) — @5chmidti **[REGULAR]** — name alternatives briefly: span, at, gsl::at, range-for
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2202568970) — @carlosgalvezp **[REGULAR]** — doc too cumbersome; give a clear example of what is excluded
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2202573872) — @carlosgalvezp **[REGULAR]** — vector::reserve + [0] is UB, hardened STL catches; check should flag
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2203483360) — @5chmidti **[REGULAR]** — do not imply vector::operator[] not well defined
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2203556630) — @carlosgalvezp **[REGULAR]** — suggest wording with std::map::operator[] example
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1763742835) — @carlosgalvezp **[REGULAR]** — confusing 'but' in docs example

### Documentation CI fails without empty line after code-block

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-2120357665) — @5chmidti **[REGULAR]** — (see inline) docs CI
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1641071500) — @5chmidti **[REGULAR]** — documentation CI failed: empty line after .. code-block:: c++
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1636549410) — @EugeneZelenko **[REGULAR]** — title underline same length as check name

### Doc headings must spell the full check name

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1781680116) — @whisperity **[REGULAR]** — headings should spell full name; if scripts scaffolded wrong, that's a bug
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1781214759) — @EugeneZelenko **[REGULAR]** — make underline same length as heading
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1781215427) — @EugeneZelenko **[REGULAR]** — ditto

### Default values belong in docs, not in release notes

- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r2823012970) — @EugeneZelenko **[REGULAR]** — default value belongs to documentation
- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r2822982833) — @EugeneZelenko **[REGULAR]** — Default is empty string

### Docs: use :option: links and 80-char limit

- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r2822978559) — @EugeneZelenko **[REGULAR]** — links :option: and 80 chars
- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r2822998019) — @EugeneZelenko **[REGULAR]** — use links as in documentation

### Docs must not reference checks that do the opposite; remove confusing 'see also'

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2243634993) — @carlosgalvezp **[REGULAR]** — confusing since those checks do the exact opposite; remove line

### Docs: first line sync with release notes; 80-column; newline after first line

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929554950) — @EugeneZelenko **[REGULAR]** — synchronize first statement with Release Notes
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r2123931250) — @vbvictor **[REGULAR]** — lines no more than 80 characters
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r2123933221) — @vbvictor **[REGULAR]** — newline after first line
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r2005731189) — @EugeneZelenko **[REGULAR]** — Replaces C-style comments with C++-style comments
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1930889828) — @EugeneZelenko **[REGULAR]** — change release notes and documentation accordingly
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r2124282868) — @EugeneZelenko **[REGULAR]** — title underline length

### Document options like IncludeStyle as other checks do

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1959148122) — @vbvictor **[REGULAR]** — add IncludeStyle option to docs
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1960104959) — @stellar-aria — added matching replace-auto-ptr.rst and storeOptions

### Docs: put newline after the first sentence; keep 'The check' wording; explain bad examples minimally

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148357989) — @vbvictor **[REGULAR]** — excessive spaces; docs sentence
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2022453706) — @vbvictor **[REGULAR]** — newline after first sentence; see capturing-this-in-member-variable.rst
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2075598981) — @EugeneZelenko **[REGULAR]** — clang-tidy uses 'check' not 'checker'
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2075504665) — @NagyDonat **[REGULAR]** — reword paragraph; omit defaults
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2075507546) — @NagyDonat **[REGULAR]** — comment still uses old name ref_
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2075513029) — @NagyDonat **[REGULAR]** — non-pointer or const reference is strange wording
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2012065114) — @NagyDonat **[REGULAR]** — don't spell deleted methods in example
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#issuecomment-2854652364) — @NagyDonat **[REGULAR]** — remaining remarks about phrasing

### Docs: avoid 'The check'; say what it Finds; align with release notes

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094110666) — @PiotrZSL **[REGULAR]** — avoid 'The check', docs are in scope of check
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2093148767) — @EugeneZelenko **[REGULAR]** — doc first sentence suggestion
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2100644810) — @vbvictor **[REGULAR]** — release note line should start with 'Finds'; sync .rst and header comment
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2096088809) — @EugeneZelenko **[REGULAR]** — doc wording; using keyword not considered
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094111585) — @PiotrZSL **[REGULAR]** — proxy functions out of date; using declaration
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094111672) — @PiotrZSL **[REGULAR]** — check does not provide fixes; remove 'Yes'

### Docs need good/bad examples; build docs locally with sphinx or check CI

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2302082732) — @vbvictor **[REGULAR]** — docs need examples of good/bad
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2303314342) — @t-a-james — added bad example and fixes
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2304653945) — @vbvictor **[REGULAR]** — CI docs job or LLVM_ENABLE_SPHINX and docs-clang-tools-html; Contributing link
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2304196376) — @EugeneZelenko **[REGULAR]** — use double back-ticks for language constructs
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2303620198) — @vbvictor **[REGULAR]** — should be in html doc, removed from header

### Header comment should only contain the release-note sentence

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2307557645) — @vbvictor **[REGULAR]** — in .h files only the ReleaseNotes sentence

### Every check needs documentation

- [PR #145307 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/145307#discussion_r2161777900) — @EugeneZelenko **[REGULAR]** — Missing documentation

### Docs should have examples that 'give a taste' of the improvement

- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395821672) — @vbvictor **[REGULAR]** — add small examples of all cases from the paper
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395865946) — @localspook **[REGULAR]** — worried docs too long; some esoteric
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395875755) — @vbvictor **[REGULAR]** — at least interesting ones from C++20
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395879770) — @vbvictor **[REGULAR]** — helps reason why to enable even with no violations

### Docs first sentence: use 'redundant' same as in check name; one sentence is enough

- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2401491375) — @vbvictor **[REGULAR]** — use redundant like check name; update other places
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2414165955) — @EugeneZelenko **[REGULAR]** — one sentence enough; rest belongs to documentation
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2414204634) — @localspook **[REGULAR]** — worry users dismiss without reading docs
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2395956235) — @EugeneZelenko **[REGULAR]** — link to docs URL in header

### Docs first sentence in header, rst, release notes should be identical

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2666315189) — @localspook **[REGULAR]** — doc sentence suggestion
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2669065097) — @localspook **[REGULAR]** — header comment suggestion
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2669067824) — @localspook **[REGULAR]** — release notes suggestion

### Docs: user-facing docs need the generated header line from add_check.py; list formatting

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3067874817) — @vbvictor **[REGULAR]** — missing line above user-facing docs; add_check.py adds automatically
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2809759344) — @EugeneZelenko **[REGULAR]** — list entry wording
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2810327808) — @EugeneZelenko **[REGULAR]** — merge with previous paragraph

### Docs first-statement must be synchronized; fill 80 characters

- [PR #182023 (open)](https://github.com/llvm/llvm-project/pull/182023#discussion_r2823188583) — @EugeneZelenko **[REGULAR]** — synchronize with first statement in documentation
- [PR #182023 (open)](https://github.com/llvm/llvm-project/pull/182023#discussion_r2834884936) — @EugeneZelenko **[REGULAR]** — fill 80-char limit; same for docs and release notes
- [PR #182023 (open)](https://github.com/llvm/llvm-project/pull/182023#discussion_r2823186271) — @EugeneZelenko **[REGULAR]** — doc list wording
- [PR #182085 (open)](https://github.com/llvm/llvm-project/pull/182085#discussion_r2834645849) — @EugeneZelenko **[REGULAR]** — doc first sentence suggestion
- [PR #182085 (open)](https://github.com/llvm/llvm-project/pull/182085#discussion_r2825053697) — @EugeneZelenko **[REGULAR]** — use as much of 80 chars as possible

### Docs must not make speculative performance claims

- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3061219468) — @unterumarmung **[REGULAR]** — 'optimizes branch prediction' too speculative

### Every check needs documentation and a description

- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3059045694) — @EugeneZelenko **[REGULAR]** — Please add documentation
- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3059051203) — @EugeneZelenko **[REGULAR]** — Missing description
- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3059351331) — @EugeneZelenko **[REGULAR]** — synchronize with first statement in documentation

### Present mappings in docs as a table

- [PR #195641 (open)](https://github.com/llvm/llvm-project/pull/195641#discussion_r3186267614) — @EugeneZelenko **[REGULAR]** — table better way to present this info

### Docs: malformed RST tables fail docs build; fix table widths

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#issuecomment-4437346475) — @zeyi2 **[REGULAR]** — Malformed table; documentation build failing
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3231550006) — @zeyi2 **[REGULAR]** — table border suggestion
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3330355009) — @EugeneZelenko **[REGULAR]** — missing link to documentation in header; see existing checks
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3124839737) — @EugeneZelenko **[REGULAR]** — doc first sentence
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3330355719) — @EugeneZelenko **[REGULAR]** — doc first sentence
- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#discussion_r3475070456) — @zwuis **[REGULAR]** — RST line blocks preserve line breaks

### Docs: documentation files use one sentence per line, no 80-column limit anymore

- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#discussion_r3386527882) — @vbvictor **[REGULAR]** — 80-column limit no longer enforced in docs; one sentence per line (RFC and CodingStandards)
- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#discussion_r3374195278) — @EugeneZelenko **[REGULAR]** — Format
- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#discussion_r3386498201) — @vbvictor **[REGULAR]** — formatting seems off, highlight different in github

### Docs and implementation must agree on behavior (explicit constructors)

- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401528626) — @Copilot — docs say explicit constructors; implementation skips
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401693566) — @zeyi2 **[REGULAR]** — sync first paragraph with docs

### Docs first sentence: one sentence is enough

- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3404246271) — @EugeneZelenko **[REGULAR]** — one sentence is enough


## 11. Release notes

### Keep release notes first line, docs first line and doxygen summary in sync

- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#pullrequestreview-1821116562) — @PiotrZSL **[REGULAR]** — sync first line of release notes, doc, doxygen before landing

### Release note entries need list formatting ('-' prefix) and correct line length

- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451554294) — @EugeneZelenko **[REGULAR]** — Please add `-`
- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451554540) — @EugeneZelenko **[REGULAR]** — Please adjust length
- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1452544561) — @EugeneZelenko **[REGULAR]** — Please add `-`
- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451554431) — @EugeneZelenko **[REGULAR]** — All symbols should be uppercase (alias list)

### Mention the new check in the Release Notes

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#pullrequestreview-2337695984) — @EugeneZelenko **[REGULAR]** — Please mention new check in Release Notes
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1781752174) — @EugeneZelenko **[REGULAR]** — see 19 Release Notes as example for such entries

### Keep Release Notes entries alphabetically sorted

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792568779) — @5chmidti **[REGULAR]** — sort alphabetically, one entry up
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1815134530) — @EugeneZelenko **[REGULAR]** — out of alphabetical order; clang-format file?
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1815821854) — @vabridgers — author: Z before d in ASCII order, clang-format ok
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140922596) — @vbvictor **[REGULAR]** — format alphabetically
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140923107) — @vbvictor **[REGULAR]** — alphabetical
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140924351) — @vbvictor **[REGULAR]** — alphabetically + doc string like other checks
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929555226) — @EugeneZelenko **[REGULAR]** — should be before modernize-use-integer-sign-comparison
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1932660620) — @vbvictor **[REGULAR]** — sort alphabetically
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929555030) — @EugeneZelenko **[REGULAR]** — add newline

### Release notes: Improved :doc: entry format and alphabetical order

- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r1859334414) — @EugeneZelenko **[REGULAR]** — Improved :doc: entry format
- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r1859336901) — @EugeneZelenko **[REGULAR]** — keep alphabetical order by check name
- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r1862375320) — @EugeneZelenko **[REGULAR]** — keep alphabetical order in section
- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r1859331426) — @EugeneZelenko **[REGULAR]** — suggested wording
- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r1859331997) — @EugeneZelenko **[REGULAR]** — default value in release notes

### Mention the new check in Release Notes; entry equals first doc sentence

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1958383607) — @EugeneZelenko **[REGULAR]** — see 19 Release Notes for format examples
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1958486972) — @EugeneZelenko **[REGULAR]** — synchronize with first statement in documentation
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148387236) — @EugeneZelenko **[REGULAR]** — follow format of other entries; first statement from docs
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148359644) — @vbvictor **[REGULAR]** — wrong merge artifact entry
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148361726) — @EugeneZelenko **[REGULAR]** — keep alphabetical order
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148363816) — @EugeneZelenko **[REGULAR]** — Duplicated entry
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148556323) — @vbvictor **[REGULAR]** — sync sentence with release notes
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148557791) — @vbvictor **[REGULAR]** — sync sentence with release notes
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#issuecomment-2743636361) — @EugeneZelenko **[REGULAR]** — Please add entry in Release Notes
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#issuecomment-2854721672) — @vbvictor **[REGULAR]** — release note should equal first sentence of docs

### Release notes line should start with 'Finds' and match existing entries

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2093148359) — @EugeneZelenko **[REGULAR]** — release notes wording
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2100644810) — @vbvictor **[REGULAR]** — start with Finds, similar to existing entries

### Release Notes: alphabetical order; renames from moved checks need no extra entry; 'New check' section

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3124829389) — @EugeneZelenko **[REGULAR]** — alphabetical order
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3124831371) — @EugeneZelenko **[REGULAR]** — ditto
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3124845804) — @EugeneZelenko **[REGULAR]** — release note wording
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3330357048) — @EugeneZelenko **[REGULAR]** — release note wording
- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#discussion_r3257446505) — @zeyi2 **[REGULAR]** — add entry in New Check section
- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#discussion_r3257842575) — @zwuis **[REGULAR]** — renames from hicpp not mentioned; clarify
- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#discussion_r3259020346) — @zeyi2 **[REGULAR]** — no need then


## 12. LLVM coding standards, clang-format, comments, naming, auto, includes

### Free-standing functions should be 'static'; anonymous namespaces for types/AST_MATCHER only

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434291740) — @PiotrZSL **[REGULAR]** — free standing functions should be static per coding guidelines
- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1451667298) — @PiotrZSL **[REGULAR]** — anonymous namespace not needed for constexpr
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1539777536) — @PiotrZSL **[REGULAR]** — use static for functions; anonymous namespace for AST_MATCHER; put helpers at top
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590346284) — @PiotrZSL **[REGULAR]** — static
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590346329) — @PiotrZSL **[REGULAR]** — static (generic for all functions)
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590342456) — @PiotrZSL **[REGULAR]** — put into anonymous namespace under clang::tidy::modernize

### Use llvm_unreachable for impossible paths

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r1434314170) — @PiotrZSL **[REGULAR]** — use llvm_unreachable rather than fallthrough code

### Name predicates consistently (areAll..., hasZero...) and use const

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1539779807) — @PiotrZSL **[REGULAR]** — name suggestion areEnumeratorsNotInitialized
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1539780654) — @PiotrZSL **[REGULAR]** — Enumerators -> Enumerator
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1539781406) — @PiotrZSL **[REGULAR]** — isAllEnumeratorsInitialized -> areAll...
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1539784246) — @PiotrZSL **[REGULAR]** — name hasZeroInitialValueForFirstEnumerator
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1545471354) — @5chmidti **[REGULAR]** — 2x const SourceRange
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1545471737) — @5chmidti **[REGULAR]** — Please add const
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1545472645) — @5chmidti **[REGULAR]** — Please add const
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1536916196) — @isuckatcs — const bool HasCatchAncestor

### Prefer clear conditions over clever boolean tricks

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1539816877) — @PiotrZSL **[REGULAR]** — suggested compact IsFirst == (init==nullptr)
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1541419176) — @HerrCai0907 **[REGULAR]** — author: compact form hard to understand

### Follow header-guard convention matching other files

- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1536916259) — @isuckatcs — use full LLVM_CLANG_TOOLS_EXTRA... guard
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#discussion_r1537633317) — @EugeneZelenko **[REGULAR]** — Excessive newline

### Use west-const consistent with other checks

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#pullrequestreview-1955897862) — @5chmidti **[REGULAR]** — all other checks use west-const

### Doxygen/comment style of first line should match docs summary

- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#discussion_r1452016644) — @PiotrZSL **[REGULAR]** — // style summary comment

### Remove typos in test names/identifiers

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1536287398) — @5chmidti **[REGULAR]** — leading e typo

### Remove redundant null checks (Enum cannot be nullptr when bound)

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1536297943) — @5chmidti **[REGULAR]** — Enum can't be nullptr

### Consider that structures from AST bound by single matcher are never null

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1536297943) — @5chmidti **[REGULAR]** — Enum can't be nullptr

### Use Lexer::getLocForEndOfToken instead of heavier APIs

- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#discussion_r1545472455) — @5chmidti **[REGULAR]** — cheaper API

### Refactor long if/else chains into early-return blocks or separate helper functions

- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590348072) — @PiotrZSL **[REGULAR]** — avoid if-else-if; extract fix generation
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590348194) — @PiotrZSL **[REGULAR]** — extract diag before ifs

### Do not re-implement lexer helpers; reuse findNextTokenSkippingComments

- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590348656) — @PiotrZSL **[REGULAR]** — instead of re-implementing call findNextTokenSkippingComments in loop
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590346801) — @PiotrZSL **[REGULAR]** — check where previous token ends

### Avoid duplicated code blocks

- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#discussion_r1590347246) — @PiotrZSL **[REGULAR]** — duplication with line 145

### Header comments: file banner must match file name

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2202548070) — @vbvictor **[REGULAR]** — banner comment names file
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2205876075) — @EugeneZelenko **[REGULAR]** — header banner correction
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2202548237) — @vbvictor **[REGULAR]** — only one old reference to old name found after rename

### Do not declare type twice: use auto when type explicit in the statement; line length 80

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1636548117) — @EugeneZelenko **[REGULAR]** — type explicit in same statement: use const auto *
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1636553674) — @EugeneZelenko **[REGULAR]** — follow 80 characters limit

### Use member initializer list; remove unused includes

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2188659275) — @5chmidti **[REGULAR]** — can be done in member initializer list
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2033103411) — @vbvictor **[REGULAR]** — maybe unused include
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1669014897) — @PiotrZSL **[REGULAR]** — why changed here? unrelated to this check
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1669015498) — @PiotrZSL **[REGULAR]** — duplicate it at line 150

### Add comments to help others find non-obvious points

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1657337060) — @HerrCai0907 **[REGULAR]** — add comments to help find this

### Rebase artifacts: remove unrelated lines

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1763756334) — @EugeneZelenko **[REGULAR]** — rebase artifacts
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1669014897) — @PiotrZSL **[REGULAR]** — unrelated change

### Prefer concise const/auto declarations 

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2109598605) — @vbvictor **[REGULAR]** — suggest const auto LeftBracket
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r2192562349) — @EugeneZelenko **[REGULAR]** — const bool EmptySubscript suggestion
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1956343401) — @EugeneZelenko **[REGULAR]** — const size_t DefaultsStringLength

### Name variables after what they hold; avoid overloaded terms (check vs test)

- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1755193066) — @5chmidti **[REGULAR]** — check is overloaded term; use test
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1777809275) — @5chmidti **[REGULAR]** — rename MatchedDecl to Call
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#discussion_r1778210868) — @carlosgalvezp **[REGULAR]** — else if instead of braces

### Remove unneeded public: and fix indentation in tests/classes

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792563582) — @5chmidti **[REGULAR]** — weird indentation + not needed public
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792563964) — @5chmidti **[REGULAR]** — not needed public
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792565274) — @5chmidti **[REGULAR]** — weird indentation
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1792565527) — @5chmidti **[REGULAR]** — not needed public
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1811579407) — @EugeneZelenko **[REGULAR]** — Excessive newline
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#discussion_r1811579488) — @EugeneZelenko **[REGULAR]** — ditto

### Keep line length and newline conventions

- [PR #117529 (open)](https://github.com/llvm/llvm-project/pull/117529#discussion_r1856805458) — @EugeneZelenko **[REGULAR]** — add newline after
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140922802) — @vbvictor **[REGULAR]** — Add newline
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140922945) — @vbvictor **[REGULAR]** — Add newline

### Use llvm::SmallVector

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#discussion_r2140943003) — @vbvictor **[REGULAR]** — consider llvm::SmallVector

### Do not use braces around single-statement bodies (LLVM style)

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1983524058) — @HerrCai0907 **[REGULAR]** — ignore brace if only one line inside; default LLVM format
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r2148552859) — @vbvictor **[REGULAR]** — single-stmt ifs shouldn't have braces (CodingStandards link)
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#discussion_r2012018876) — @NagyDonat **[REGULAR]** — no reason to escape single quotes in string
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2302076860) — @vbvictor **[REGULAR]** — no braces on simple single statement bodies
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2303307388) — @vbvictor **[REGULAR]** — clang-format RemoveBracesLLVM exists but unstable
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2303179560) — @t-a-james — author wants tooling for reverse braces check

### Use const for locals that do not change and real types instead of auto

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r2134832605) — @vbvictor **[REGULAR]** — use real type instead of auto unless explicitly written
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r2134833185) — @vbvictor **[REGULAR]** — ditto auto
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#pullrequestreview-2908642020) — @vbvictor **[REGULAR]** — nitpicks const and auto; readability in string-heavy code
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929553520) — @EugeneZelenko **[REGULAR]** — Should be const
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929553825) — @EugeneZelenko **[REGULAR]** — const SourceLocation
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929553453) — @EugeneZelenko **[REGULAR]** — const StringRef
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r2134832206) — @vbvictor **[REGULAR]** — should this be const?
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r2134832699) — @vbvictor **[REGULAR]** — const size_t FirstStar
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1930887956) — @EugeneZelenko **[REGULAR]** — const SourceLocation LineBegin

### Variables use CamelCase; remove unused includes

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929157185) — @vbvictor **[REGULAR]** — use CamelCase
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929156142) — @vbvictor **[REGULAR]** — remove unused include
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929156311) — @vbvictor **[REGULAR]** — remove unused include
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1930888634) — @EugeneZelenko **[REGULAR]** — please include memory

### Do not override default destructor; init members in constructor initializer list

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1983531496) — @HerrCai0907 **[REGULAR]** — no need to override default destructor
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r2134828585) — @carlosgalvezp **[REGULAR]** — initialize in constructor initializer list
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r2134829199) — @carlosgalvezp **[REGULAR]** — remove empty; same for .cpp

### Extract long blocks into helper functions with descriptive names

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1929530803) — @HerrCai0907 **[REGULAR]** — extract this part as a function
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1949885910) — @PiotrZSL **[REGULAR]** — function name says little
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1949887227) — @PiotrZSL **[REGULAR]** — unused

### Put storeOptions after constructor

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1983533881) — @HerrCai0907 **[REGULAR]** — storeOptions after constructor makes adding options easier

### Use real types instead of auto unless type is spelled in the statement or iterator

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1958380374) — @EugeneZelenko **[REGULAR]** — do not use auto unless explicit in same statement or iterator

### Use llvm::Twine/SmallVector; std::pair over tuple; declarations close to usage

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1959184032) — @vbvictor **[REGULAR]** — use llvm::Twine for faster string concat
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1959186679) — @vbvictor **[REGULAR]** — place variable declarations closer to usage
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1966028367) — @vbvictor **[REGULAR]** — std::pair more lightweight than tuple
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1966030061) — @vbvictor **[REGULAR]** — use llvm::SmallVector instead of std::vector
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1966030185) — @vbvictor **[REGULAR]** — ditto

### Run clang-format and fix odd blank lines

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1966021111) — @vbvictor **[REGULAR]** — run clang-format; odd empty line

### Do not use placeholder variable names in tests

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#discussion_r1959923652) — @vbvictor **[REGULAR]** — don't use placeholder variable names in test files

### Const-qualify read-only locals; clang-tidy's own .clang-tidy applies to clang-tidy sources

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2257815362) — @EugeneZelenko **[REGULAR]** — highlight not changed later; see misc-const-correctness
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2257938592) — @vbvictor **[REGULAR]** — clang-tools-extra/clang-tidy must be 100% conformant with .clang-tidy config
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2260680619) — @balazske — author asks exact rules for const on locals
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2262253205) — @balazske — doesn't like adding const in single case
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2263048889) — @EugeneZelenko **[REGULAR]** — use const for all unchanged variables
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2244595201) — @balazske — author: local stack variables not usually const in llvm
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2231220363) — @EugeneZelenko **[REGULAR]** — const AccessSpecifier

### Prefer explicit type over auto; do not declare unused variables

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094138756) — @vbvictor **[REGULAR]** — favor explicit type over auto
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2094140567) — @vbvictor **[REGULAR]** — move lines before ParentClass declaration to avoid unused variables

### Put file-local helpers into anonymous namespace / merge lines

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2229058342) — @PiotrZSL **[REGULAR]** — put into anonymous namespace
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2229049921) — @PiotrZSL **[REGULAR]** — move to line 107
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2129215532) — @EugeneZelenko **[REGULAR]** — merge with previous line
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2230746414) — @balazske — mapping helper lives in clang::tidy as in other checks

### Keep newlines tidy

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2093150244) — @EugeneZelenko **[REGULAR]** — Excessive trailing newlines
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2096090064) — @EugeneZelenko **[REGULAR]** — Please add newline

### Use static instead of anonymous namespace for functions; Left qualifier alignment

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2325834364) — @vbvictor **[REGULAR]** — use static; CI prefer-static-over-anonymous-namespace check
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2325834586) — @vbvictor **[REGULAR]** — ditto
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2302055462) — @vbvictor **[REGULAR]** — west const style used in clang-tidy
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2302075856) — @vbvictor **[REGULAR]** — de-facto QualifierAlignment: Left in clang-tidy
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2325847562) — @vbvictor **[REGULAR]** — add newline

### Real types over auto; double backticks

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2301158260) — @EugeneZelenko **[REGULAR]** — do not use auto unless explicit
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2330328232) — @EugeneZelenko **[REGULAR]** — don't use auto unless type stated
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2330356709) — @EugeneZelenko **[REGULAR]** — getAsCXXRecordDecl does not count
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2330371341) — @t-a-james — author converts anyway

### Make code readable: one statement per line, no deeply nested casts

- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#discussion_r2401486936) — @vbvictor **[REGULAR]** — one-by-one on each line; nested casts hard to read

### Place helper declarations in conventional order

- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724270715) — @EugeneZelenko **[REGULAR]** — usually after registerMatchers, check
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#discussion_r2724276162) — @kuhar — moved down; order not consistent

### Do not leave unused variables/typos

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2660083775) — @zeyi2 **[REGULAR]** — typo?
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2664913354) — @dl8sd11 — is wsv unused?
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#discussion_r2708814698) — @EugeneZelenko **[REGULAR]** — suggestion removal

### Use const where possible; spell real types instead of auto; use static

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839624598) — @vbvictor **[REGULAR]** — const ASTContext
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839627050) — @vbvictor **[REGULAR]** — real type instead of auto
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3236304059) — @vbvictor **[REGULAR]** — spell type
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3236309585) — @vbvictor **[REGULAR]** — static bool isAttributedIf
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3236311163) — @vbvictor **[REGULAR]** — static IfChain getMergeChain
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3236325274) — @vbvictor **[REGULAR]** — enum class WarningType

### Early return forms, merge conditions with or

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839775833) — @vbvictor **[REGULAR]** — return false early suggestion
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839776986) — @vbvictor **[REGULAR]** — return false early suggestion
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839792813) — @vbvictor **[REGULAR]** — return Chain suggestion
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839796062) — @vbvictor **[REGULAR]** — break suggestion
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839799611) — @vbvictor **[REGULAR]** — named argument comments
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839867769) — @vbvictor **[REGULAR]** — isInvalid
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839869023) — @vbvictor **[REGULAR]** — merge in one with ||
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2839869723) — @vbvictor **[REGULAR]** — merge in one with ||
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3236328232) — @vbvictor **[REGULAR]** — pass directly
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r2809756864) — @EugeneZelenko **[REGULAR]** — header banner

### Use English in code comments

- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3059041276) — @EugeneZelenko **[REGULAR]** — use English in comments

### No ALL-CAPS identifiers/comments

- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3061230974) — @unterumarmung **[REGULAR]** — do not use CAPS

### Do not include headers already transitively available

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#discussion_r3231547272) — @zeyi2 **[REGULAR]** — no need to include; transitive rule in clang-tidy

### Header banner / unused include

- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401686757) — @zeyi2 **[REGULAR]** — banner line
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401528732) — @Copilot — unused include


## 13. PR hygiene (scope, title/description format, one check per PR, rebase, unrelated changes, responsiveness, AI-use disclosure, author understanding of own code)

### Check whether someone already claimed the issue before taking it over

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#issuecomment-1866296972) — @IvanArkhipov1999 — author unsure whom to tag; tag the right reviewer
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r2089298223) — @LegalizeAdulthood — a check should have single responsibility, not two; see issue
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#pullrequestreview-1956661132) — @isuckatcs — issue was claimed by someone else; ask before taking over
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#issuecomment-2017385633) — @PiotrZSL **[REGULAR]** — maintainer: no PR/branch for 3 months so assumed abandoned

### One check, one responsibility; do not merge differing proposals from issue discussion

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r2089298223) — @LegalizeAdulthood — disagree: check should have single responsibility
- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#discussion_r2088960970) — @denzor200 **[REGULAR]** — reviewer asks to expand scope to 12*1000*1000

### Update clangd TidyFastChecks.inc after a check lands

- [PR #122940 (open)](https://github.com/llvm/llvm-project/pull/122940#issuecomment-2591849406) — @kadircet — update TidyFastChecks.inc in follow-up change
- [PR #122940 (open)](https://github.com/llvm/llvm-project/pull/122940#issuecomment-2595245555) — @kadircet — run TidyFastChecks.py to generate edits
- [PR #122940 (open)](https://github.com/llvm/llvm-project/pull/122940#issuecomment-2645892236) — @kidq330 — ran script, check not updated; asking if normal

### Respond to review and resolve merge conflicts; stale PRs get closed

- [PR #122940 (open)](https://github.com/llvm/llvm-project/pull/122940#issuecomment-4965930196) — @maflcko — conflicts for more than a year; should it be closed?
- [PR #122940 (open)](https://github.com/llvm/llvm-project/pull/122940#issuecomment-4966915271) — @kidq330 — author forgot PR as no feedback on approach

### Tag appropriate reviewers; review ping

- [PR #76153 (open)](https://github.com/llvm/llvm-project/pull/76153#issuecomment-1866296972) — @IvanArkhipov1999 — should tag @PiotrZSL

### Approvals: only nits left when check is functionally good

- [PR #78022 (merged)](https://github.com/llvm/llvm-project/pull/78022#pullrequestreview-1820159249) — @PiotrZSL **[REGULAR]** — just few nits; functionally check is good
- [PR #86129 (merged)](https://github.com/llvm/llvm-project/pull/86129#pullrequestreview-1970097074) — @PiotrZSL **[REGULAR]** — approved
- [PR #86448 (open)](https://github.com/llvm/llvm-project/pull/86448#pullrequestreview-2026656756) — @HerrCai0907 **[REGULAR]** — LGTM in code
- [PR #90868 (merged)](https://github.com/llvm/llvm-project/pull/90868#pullrequestreview-2036301208) — @PiotrZSL **[REGULAR]** — LGTM alias
- [PR #91124 (open)](https://github.com/llvm/llvm-project/pull/91124#pullrequestreview-2039730578) — @PiotrZSL **[REGULAR]** — CHANGES_REQUESTED: fix nits
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-3007034215) — @5chmidti **[REGULAR]** — APPROVED
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-3085372461) — @vbvictor **[REGULAR]** — LGTM, give main reviewer time
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-2871588433) — @vbvictor **[REGULAR]** — commented LGTM for own changes, without official approval since not reviewed all code
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#pullrequestreview-2346116141) — @5chmidti **[REGULAR]** — APPROVED; wait a day for others to chime in
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#pullrequestreview-2397513553) — @5chmidti **[REGULAR]** — APPROVED
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#pullrequestreview-2355564826) — @5chmidti **[REGULAR]** — CHANGES_REQUESTED: cleanups NFC; future enhancements marked ~:
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#pullrequestreview-2664734076) — @HerrCai0907 **[REGULAR]** — LGTM with nit
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#pullrequestreview-2892547034) — @vbvictor **[REGULAR]** — LGTM with minor docs; merge before LLVM21 if no reviews
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#pullrequestreview-2930049870) — @vbvictor **[REGULAR]** — LGTM with nits
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#pullrequestreview-2821271195) — @NagyDonat **[REGULAR]** — LGTM
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#pullrequestreview-2713247597) — @NagyDonat **[REGULAR]** — overall looks good
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#pullrequestreview-2848256188) — @NagyDonat **[REGULAR]** — LGTM if suggestions implemented
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#pullrequestreview-3123658221) — @vbvictor **[REGULAR]** — LGTM with small comments
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#pullrequestreview-3195538354) — @vbvictor **[REGULAR]** — LGTM
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#pullrequestreview-3227756059) — @HerrCai0907 **[REGULAR]** — LGTM
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#pullrequestreview-3686264417) — @vbvictor **[REGULAR]** — lgtm one nit
- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#pullrequestreview-3702689039) — @vbvictor **[REGULAR]** — LGTM small nit
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#pullrequestreview-4259701103) — @vbvictor **[REGULAR]** — overall very good, nits
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#pullrequestreview-4396331738) — @vbvictor **[REGULAR]** — LGTM
- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#pullrequestreview-4580621407) — @vbvictor **[REGULAR]** — LGTM
- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#pullrequestreview-4448522932) — @zeyi2 **[REGULAR]** — approved; wait for others

### Rebase from main when reviewers ask; resolve conversations after addressing

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2346865234) — @EugeneZelenko **[REGULAR]** — Please rebase from main
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-2413311800) — @EugeneZelenko **[REGULAR]** — Please rebase from main
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#pullrequestreview-2310607417) — @carlosgalvezp **[REGULAR]** — mark addressed comments as Resolved
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2987118467) — @paulhdk — marked all conversations resolved
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#discussion_r1669014335) — @PiotrZSL **[REGULAR]** — that's not resolved
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#discussion_r2229146413) — @EugeneZelenko **[REGULAR]** — Please rebase from main

### Review latency: a polite bump is accepted; ping specific reviewers and reduce reviewer load

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2346862512) — @paulhdk — polite bump
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2781351970) — @paulhdk — gentle bump
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2948172049) — @paulhdk — polite bump
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-3037039771) — @vbvictor **[REGULAR]** — ping original reviewer; hope to deliver before 21 release
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2988677281) — @vbvictor **[REGULAR]** — CI failures seem infra; ping reviewers
- [PR #108083 (merged)](https://github.com/llvm/llvm-project/pull/108083#issuecomment-2367416180) — @carlosgalvezp **[REGULAR]** — friendly ping

### Commit message: PR description becomes commit message; remove @user tags; co-authors by email

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-3149854567) — @vbvictor **[REGULAR]** — PR description becomes commit message; add Co-authored-by with emails; remove GitHub user tags
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-3072923223) — @paulhdk — co-authors request

### Make your commit email public

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-3152085257) — @vbvictor **[REGULAR]** — make email public per DeveloperPolicy
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-3167023715) — @paulhdk — done

### PR title must describe what the check does; cannot be changed after merge

- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-3223065050) — @carlosgalvezp **[REGULAR]** — commit title wrong: check reports, doesn't replace with at()
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-3242653267) — @vbvictor **[REGULAR]** — can't alter commit message after merge; pay attention
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-3241980366) — @paulhdk — what's the process for updating commit message?
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-3242661748) — @carlosgalvezp **[REGULAR]** — can't change now
- [PR #95220 (merged)](https://github.com/llvm/llvm-project/pull/95220#issuecomment-2195511447) — @carlosgalvezp **[REGULAR]** — update commit message/title to reflect new behavior

### Do prerequisite refactors in separate PRs

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2384046588) — @whisperity **[REGULAR]** — simulation header refactor in a separate PR first

### Do not rush: resolve comments, then request re-review explicitly

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2425243782) — @vabridgers — resolved most; asks for quick scan
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2431554613) — @vabridgers — resolved all, ready for another round, asks 5chmidti

### RFC PRs: state scope and ask for consensus before polishing

- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2384163889) — @vabridgers — author replies to design concerns with scope statement
- [PR #110471 (merged)](https://github.com/llvm/llvm-project/pull/110471#issuecomment-2395381696) — @vabridgers — summarises consensus bullets from all comments

### Link the issue with 'Fixes #N' in the PR description

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#issuecomment-3137296867) — @localspook **[REGULAR]** — add Fixes #121295 to description

### Be responsive: unresponsive authors lose their PRs

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#issuecomment-2960663057) — @hjanuschka — author missed notifications; addressed feedback after months
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#issuecomment-3322063699) — @localspook **[REGULAR]** — offers to pick up unfinished check
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#issuecomment-3362545178) — @hjanuschka — author forgot PR, ok with takeover
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#issuecomment-3919650467) — @hjanuschka — author claims landed on main (was not); thanks
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#issuecomment-3919896502) — @vbvictor **[REGULAR]** — did it actually land? not linked, issue open, not in list
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#issuecomment-4027089334) — @localspook **[REGULAR]** — nothing landed; prototype lost steam; needs polish

### Read the feedback on previous/related PRs for the same check before resubmitting

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2613204094) — @vbvictor **[REGULAR]** — read comments on previous PR #99713; improvements based on them

### Rebase, do not merge main into your branch

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2645809910) — @EugeneZelenko **[REGULAR]** — rebase instead of merge; unrelated changes appear
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2645837555) — @EugeneZelenko **[REGULAR]** — rebase periodically so changes sit on top of main
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#pullrequestreview-2588584567) — @EugeneZelenko **[REGULAR]** — rebase from main; release notes changed after 20 branch

### Do not touch unrelated files (CMakeLists, module registration) when docs build fails

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2616404821) — @vbvictor **[REGULAR]** — docs build failing: restore modernize CMakeLists/ModernizeTidyModule
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#discussion_r1997350569) — @EugeneZelenko **[REGULAR]** — unintended change?

### Be proactive in asking for next steps without spamming; ping reviewers courteously

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2703526506) — @4m4n-x-B4w4ne — asks anyone to guide further
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2739415133) — @4m4n-x-B4w4ne — asks what next
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2746371524) — @4m4n-x-B4w4ne — can it be merged?
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2772262596) — @4m4n-x-B4w4ne — asks again
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2773632826) — @vbvictor **[REGULAR]** — wait for re-review by PiotrZSL
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2936323414) — @vbvictor **[REGULAR]** — ping reviewers; tests failed due to c++98

### Check that CI is green before asking for merge

- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2954280739) — @carlosgalvezp **[REGULAR]** — please fix CI checks
- [PR #124319 (open)](https://github.com/llvm/llvm-project/pull/124319#issuecomment-2936366892) — @4m4n-x-B4w4ne — tests failed before; investigating

### Buildbot failures after merge: monitor and be ready to revert; reland PR requires description of what broke

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2996779737) — @qinkunbao — PR broke build bots
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2996851497) — @stellar-aria — ASAN: negation of INT64_MIN signed overflow in check
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2996892525) — @vbvictor **[REGULAR]** — per LLVM policy need to revert
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2997197827) — @vbvictor **[REGULAR]** — reverted; reland title and description of what broke
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2993774903) — @vbvictor **[REGULAR]** — buildbot failures seem irrelevant
- [PR #132242 (merged)](https://github.com/llvm/llvm-project/pull/132242#issuecomment-2888227489) — @llvm-ci — buildbot detects new failure post-merge
- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#issuecomment-3197654905) — @llvm-ci — buildbot failure after merge
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#issuecomment-3296273508) — @localspook **[REGULAR]** — CI failure looks unrelated
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#issuecomment-3449998301) — @llvm-ci — buildbot failure
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3780614958) — @llvm-ci — buildbot failure
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3781754345) — @llvm-ci — buildbot failure ppc64le
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3785191119) — @irishrover — author investigates buildbot failure
- [PR #198237 (merged)](https://github.com/llvm/llvm-project/pull/198237#issuecomment-4856202792) — @llvm-ci — buildbot failure

### Tag relevant reviewers when you are new

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2661911770) — @dmdlott — asks specific reviewers

### Rebase and squash before landing; nearly ready PRs near a release branch

- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2939036388) — @vbvictor **[REGULAR]** — rebase on fresh main; 95% ready; LLVM 21 soon
- [PR #127430 (merged)](https://github.com/llvm/llvm-project/pull/127430#issuecomment-2974124626) — @stellar-aria — rebased and squashed

### Ask reviewers explicitly for remaining concerns before merge

- [PR #140086 (merged)](https://github.com/llvm/llvm-project/pull/140086#pullrequestreview-3123488878) — @NagyDonat **[REGULAR]** — are you satisfied? any unanswered concerns?

### Do not add copyright / 'contributed by' notices to source files

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2290941980) — @AaronBallman **[REGULAR]** — can't add extra copyright text to files; DeveloperPolicy embedded-copyright
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2290944629) — @vbvictor **[REGULAR]** — SPDX-FileCopyrightText Siemens violates LLVM policy?
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2291032615) — @AaronBallman **[REGULAR]** — new files get only standard LLVM header, nothing more
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2291254296) — @AaronBallman **[REGULAR]** — policy rejects in-source notices except vendored deps; foundation handles legal
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2291437095) — @carlosgalvezp **[REGULAR]** — legal team ok with work email as co-author in commit message
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2300528668) — @t-a-james — removed copyright notices
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2290994410) — @t-a-james — corporate legal required notices
- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2291062689) — @vbvictor **[REGULAR]** — would a company notice block fixes without approval?

### Tell reviewers when you are away; request reviews before merging

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#issuecomment-3275097772) — @t-a-james — away next week; ping reviewers; hope to merge after

### Link follow-up patches

- [PR #154746 (merged)](https://github.com/llvm/llvm-project/pull/154746#discussion_r2307743329) — @vbvictor **[REGULAR]** — follow-up patch for clang-format qualifier alignment

### Open work-in-progress PRs as drafts

- [PR #145307 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/145307#issuecomment-2995952807) — @vbvictor **[REGULAR]** — convert to draft

### Gentle ping for second review on new checks

- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#issuecomment-3434707947) — @localspook **[REGULAR]** — new check especially good to get second review; git push mishap closed PR
- [PR #161574 (merged)](https://github.com/llvm/llvm-project/pull/161574#pullrequestreview-3307287491) — @vbvictor **[REGULAR]** — APPROVED

### Newcomers are welcome; reviewers guide through simplification

- [PR #177722 (merged)](https://github.com/llvm/llvm-project/pull/177722#issuecomment-3794760479) — @kuhar — new to clang tidy; appreciates guidance

### Remove non-English text and copy-pasted leftovers from source

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3707282305) — @vbvictor **[REGULAR]** — remove russian from source code
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3707869900) — @irishrover — copy/paste from my other code

### Ask for more than one approval for new checks; domain experts for implementation

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#pullrequestreview-3685198670) — @zeyi2 **[REGULAR]** — code LGTM but wait for other reviewers' approval
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3777275036) — @irishrover — ok to merge or wait for one more reviewer?
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3778874847) — @EugeneZelenko **[REGULAR]** — docs fine; wrong person for implementation

### Make sure all earlier comments are addressed before re-requesting review

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#pullrequestreview-4093630655) — @vbvictor **[REGULAR]** — several comments not resolved (const ASTContext&, 11-or-later)

### Ask where formatting rules are documented rather than relying on reviewer nits

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-3904937170) — @unterumarmung **[REGULAR]** — asks for doc of formatting rules to address issues independently

### Wait for other reviewers; merge after a week of silence

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-4586396727) — @unterumarmung **[REGULAR]** — should I wait for others?
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-4586660225) — @vbvictor **[REGULAR]** — merge within a week if no one reviews

### Respond to each reviewer comment (done / justification)

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3214015575) — @unterumarmung **[REGULAR]** — author answers later
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#discussion_r3214019113) — @unterumarmung **[REGULAR]** — author justified in comment

### Avoid irrelevant changes in the diff

- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3059047626) — @EugeneZelenko **[REGULAR]** — Irrelevant change?
- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3059048847) — @EugeneZelenko **[REGULAR]** — Ditto
- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#discussion_r3059053514) — @EugeneZelenko **[REGULAR]** — add newline

### Check CI linters (clang-format, clang-tidy, doc8) before requesting review

- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#issuecomment-4215584808) — @github-actions[bot] — clang-format bot found issues
- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#issuecomment-4215600168) — @github-actions[bot] — clang-tidy linter found issues
- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#issuecomment-4218742619) — @github-actions[bot] — doc8 found issues

### Fix CI warnings (compile errors, clang-tidy) before review proceeds

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#issuecomment-4394198126) — @vbvictor **[REGULAR]** — please fix CE/tidy warning before we proceed
- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#issuecomment-4437346475) — @zeyi2 **[REGULAR]** — docs build failing

### Ask reviewers for another look after fixing

- [PR #193407 (open)](https://github.com/llvm/llvm-project/pull/193407#issuecomment-4586174134) — @moar55 — can you take another look?

### Gentle pings should not be repeated without addressing feedback; reviewers may not reply

- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#issuecomment-4747515319) — @AntonyCJ30 — gentle ping
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#issuecomment-4843469991) — @AntonyCJ30 — gentle ping
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#issuecomment-4864460389) — @AntonyCJ30 — updated; please review again

### Normalize line endings (LF) and RUN-line formatting

- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401528683) — @Copilot — CRLF


## 14. AI-assisted / LLM-generated patch remarks (any reviewer remark about AI/LLM/Copilot/ChatGPT/generated code, low-effort PRs, reviewer burden)

### AI-assisted comment generation noted by author (Claude wrote matcher comments); reviewer finds comments reduce readability

- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3715715651) — @irishrover — author: matcher code commented thanks to Claude
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#pullrequestreview-3648576043) — @PiotrZSL **[REGULAR]** — would personally remove most comments; they make code less readable
- [PR #174288 (merged)](https://github.com/llvm/llvm-project/pull/174288#issuecomment-3750693910) — @irishrover — author fixed comments

### Disclose AI use in the PR description and to what extent (AIToolPolicy)

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-3943864960) — @zwuis **[REGULAR]** — if AI was used, disclose in PR description and extent; ditto all your other PRs

### Reviewer burden from AI-assisted contributions: maintainers shift focus, backlog grows

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-4188639744) — @vbvictor **[REGULAR]** — more AI-assisted contributions raised burden; can't keep up; prioritizing bugfixes; discourse link

### Make sure all earlier comments are addressed before re-requesting review (reviewer time is scarce)

- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#pullrequestreview-4093630655) — @vbvictor **[REGULAR]** — check that you resolved all previous comments; several unaddressed
- [PR #181558 (merged)](https://github.com/llvm/llvm-project/pull/181558#issuecomment-4413915744) — @unterumarmung **[REGULAR]** — author: tried to address most; maybe forgot some

### Reviewers probe the motivation behind drive-by checks (downstream? hobbyist?)

- [PR #182023 (open)](https://github.com/llvm/llvm-project/pull/182023#issuecomment-3920923786) — @vbvictor **[REGULAR]** — curious: upstreaming a downstream check from your company?
- [PR #182023 (open)](https://github.com/llvm/llvm-project/pull/182023#issuecomment-3920961618) — @hjanuschka — author: hobbyist, not emotionally bonded; fix or close

### Reviewers flag prototype-quality, heuristic (text-scraping) checks that are too fragile to ship

- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#pullrequestreview-4086120343) — @unterumarmung **[REGULAR]** — useful prototype but too fragile; textual heuristics, must be AST-driven; narrow body shape
- [PR #191218 (open)](https://github.com/llvm/llvm-project/pull/191218#issuecomment-4222056700) — @lucasvallejoo — author agrees; will rewrite 100% AST driven

### Disable automated AI review bots (Copilot) that post unreviewed comments; AI policy bans them

- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#issuecomment-4688940740) — @zeyi2 **[REGULAR]** — AI policy bans automated review tools publishing comments without human review; disable Copilot review
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#issuecomment-4689246256) — @AntonyCJ30 — author disabled Copilot code review
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#issuecomment-4688999332) — @AntonyCJ30 — author unaware of Copilot review
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#pullrequestreview-4483475568) — @copilot-pull-request-reviewer[bot] — Copilot review summary posted on PR
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401528626) — @Copilot — Copilot: docs say explicit constructors but implementation skips them
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401528683) — @Copilot — Copilot: CRLF line endings in docs
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401528732) — @Copilot — Copilot: unused include
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401528756) — @Copilot — Copilot: RUN line indented
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3401528710) — @Copilot — Copilot: inconsistent indentation

### Verbose, over-numbered tests out of sync with repo conventions signal unreviewed AI output

- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3499975163) — @vbvictor **[REGULAR]** — test style out of sync means no human check; violates AI policy; only AI writes verbose explanations
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3500156353) — @AntonyCJ30 — author admits AI-generated tests and failure to disclose

### Start with small bugfixes; large new-check PRs from newcomers may be treated as extractive

- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#issuecomment-4845311330) — @vbvictor **[REGULAR]** — start small with false-positive bugfixes; other open PRs may be seen as extractive

### Disclose AI usage in PR description (AI Tool Use Policy)

- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3500156353) — @AntonyCJ30 — did not disclose AI usage as required
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3499975163) — @vbvictor **[REGULAR]** — violating AI policy


## 15. Closed-unmerged PRs: why rejected or abandoned (per PR: number, title, reason, evidence links)

### PR #118120 modernize-make-direct (closed, unmerged): abandoned after author went silent; naming/option-design requested; takeover never completed

- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#pullrequestreview-2918447266) — @vbvictor **[REGULAR]** — CHANGES_REQUESTED: naming and options
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#pullrequestreview-3073009300) — @carlosgalvezp **[REGULAR]** — rename to use-ctad requested
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#issuecomment-4027089334) — @localspook **[REGULAR]** — status: nothing landed
- [PR #118120 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/118120#issuecomment-2508478166) — @firewave **[REGULAR]** — early conflict concern with make-shared/unique

### PR #145307 Feature/labmda uaf (closed, unmerged): unfinished draft-quality PR, framework-specific check, no docs; author closed

- [PR #145307 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/145307#issuecomment-2995952807) — @vbvictor **[REGULAR]** — is this unfinished? convert to draft
- [PR #145307 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/145307#issuecomment-2996793184) — @vbvictor **[REGULAR]** — check specific to userver framework; cannot accept as is
- [PR #145307 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/145307#issuecomment-2997098087) — @segoon — author: not intended to be merged as is
- [PR #145307 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/145307#discussion_r2161777900) — @EugeneZelenko **[REGULAR]** — Missing documentation
- [PR #145307 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/145307#discussion_r2161777372) — @EugeneZelenko **[REGULAR]** — make it more human-readable

### PR #182015 modernize-use-constexpr (closed, unmerged): superseded by more comprehensive PR #162741 by 5chmidti; only handled local variables

- [PR #182015 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/182015#issuecomment-3920751115) — @vbvictor **[REGULAR]** — another check with same purpose in review PR #162741
- [PR #182015 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/182015#issuecomment-3920905750) — @hjanuschka — author closes in favor of broader PR #162741

### PR #203474 modernize-default-arg-braced-init (closed, unmerged): newcomer, AI-generated tests undisclosed, style out of sync; no human verification; automatic Copilot review; reviewers asked to start with bugfixes

- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3499975163) — @vbvictor **[REGULAR]** — AI violation suspicion
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#discussion_r3500156353) — @AntonyCJ30 — author admits AI tests, no disclosure
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#issuecomment-4845311330) — @vbvictor **[REGULAR]** — start with small bugfixes
- [PR #203474 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/203474#issuecomment-4688940740) — @zeyi2 **[REGULAR]** — Copilot review ban


## 16. Other
