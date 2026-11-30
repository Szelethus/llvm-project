# Analysis fragment 5 (shard-5: 31 PRs)

## 1. Check naming, module placement, aliases

### Check module categorization: modernize- means replacing an older spelling with a safer/more precise one, not a style preference
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4265908890) — @unterumarmung **[REGULAR]** — not convinced it belongs in modernize; style preference; readability/misc; discuss with maintainers
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4323428403) — @unterumarmung **[REGULAR]** — still not convinced modernize; want other opinions
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#issuecomment-4494031877) — @zwuis **[REGULAR]** — naming ideas: part of readability-convert-member-functions-to-static or performance module
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#issuecomment-4522908585) — @unterumarmung **[REGULAR]** — not convinced performance: GCC asm identical, quick-bench on par
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#issuecomment-4523818866) — @zwuis **[REGULAR]** — body of lambda always known; static is drive-by change
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#issuecomment-4580447064) — @unterumarmung **[REGULAR]** — don't understand why added to standard

### Renames: files go to the new module (tests moved)
- [PR #190449 (merged)](https://github.com/llvm/llvm-project/pull/190449#discussion_r3036450925) — @zeyi2 **[REGULAR]** — test files should be moved to bugprone module
- [PR #190449 (merged)](https://github.com/llvm/llvm-project/pull/190449#discussion_r3035368911) — @zeyi2 **[REGULAR]** — alphabetical order in release notes section
- [PR #190449 (merged)](https://github.com/llvm/llvm-project/pull/190449#discussion_r3035364354) — @zeyi2 **[REGULAR]** — title underline

### Use add_new_check.py to scaffold a check (alphabetical order, boilerplate, files)
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#pullrequestreview-3785012527) — @zwuis **[REGULAR]** — add_new_check.py avoids issues like alphabetical order; read Contributing
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2793086658) — @zeyi2 **[REGULAR]** — keep alphabetical order
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2793089498) — @zeyi2 **[REGULAR]** — keep alphabetical order
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2793074519) — @zeyi2 **[REGULAR]** — add copyright/license header

### Name the check after what it really detects (condition vs selection statement)
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-3769228165) — @zwuis **[REGULAR]** — check detects more than selection statements; rename bugprone-assignment-in-condition?

### Add alias docs for CERT/guideline rule the check implements
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-3766753159) — @vbvictor **[REGULAR]** — missing docs for cert rule: 1-2 sentences and redirect link

### Check names should describe behavior; consider alternatives (misc-localizing-variables, readability)
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3647831611) — @zwuis **[REGULAR]** — alternative name misc-localizing-variables; readability vs misc?
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3648566510) — @PiotrZSL **[REGULAR]** — category readability if C only, performance if C++; name more detailed
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3735180329) — @firewave **[REGULAR]** — "localization" misleading; scoping; misc appropriate since it changes lifetime

### Aliases for guideline-based rules (MISRA/CERT) can wrap a generic check
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3734510608) — @firewave **[REGULAR]** — aliases for guidelines would allow generic check to extend without affecting them
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2682738382) — @EugeneZelenko **[REGULAR]** — move second statement with CERT link to bottom; list

### Moving a check between modules: update docs, list.rst, release notes, tests, and keep the old name as alias
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#pullrequestreview-3560885506) — @EugeneZelenko **[REGULAR]** — documentation not moved; release notes entry missing
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#pullrequestreview-3566092354) — @zeyi2 **[REGULAR]** — update fuchsia doc, create misc doc, list.rst aliasing, ReleaseNotes; use #171058 as reference
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2605330134) — @zeyi2 **[REGULAR]** — update link to misc/multiple-inheritance.html
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2605334938) — @zeyi2 **[REGULAR]** — move original test instead of adding new file
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2605381388) — @zeyi2 **[REGULAR]** — also modify list.rst
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2610716202) — @EugeneZelenko **[REGULAR]** — alias doc is just redirect
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2613692011) — @vbvictor **[REGULAR]** — content should be preserved in fuchsia .rst doc
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2613813873) — @zeyi2 **[REGULAR]** — alias doc wording with :doc: link and Fuchsia link
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2610658387) — @zeyi2 **[REGULAR]** — add References heading
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2614690643) — @EugeneZelenko **[REGULAR]** — lines still in document
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#pullrequestreview-3567532615) — @zeyi2 **[REGULAR]** — add reference
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#pullrequestreview-3571227900) — @vbvictor **[REGULAR]** — lgtm with nit
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#pullrequestreview-3571367858) — @zeyi2 **[REGULAR]** — LGTM; apply suggestion

### Moving a check: register modules in CMake/links (linking errors)
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2610745166) — @vbvictor **[REGULAR]** — include misc Module otherwise linking errors
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2605328190) — @EugeneZelenko **[REGULAR]** — CMake alphabetical order
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2605329269) — @EugeneZelenko **[REGULAR]** — includes alphabetical
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#discussion_r2605329898) — @EugeneZelenko **[REGULAR]** — keep alphabetical order
- [PR #171565 (merged)](https://github.com/llvm/llvm-project/pull/171565#issuecomment-3648928636) — @llvm-ci — buildbot failure after merge

### Class/file names must equal the check name; rename files, classes and tests when renaming a check
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2595568632) — @vbvictor **[REGULAR]** — rename header/cpp/class to AnonymousNamespaceInHeader to match check name
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2595571381) — @vbvictor **[REGULAR]** — move test file to misc and name after check
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2596835302) — @zeyi2 **[REGULAR]** — rename header to AvoidCStyleCastCheck.h to match modernize-avoid-c-style-cast
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2597970578) — @vbvictor **[REGULAR]** — move tests to misc, name as check; keep small sanity test for alias
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2595560929) — @vbvictor **[REGULAR]** — move out of build subfolder; now useless
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2444471005) — @zwuis **[REGULAR]** — Nontrivial spelling in file names
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2597573951) — @zeyi2 **[REGULAR]** — is this header necessary? seems unrelated

### Check renames: use the meta-issue examples as reference
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2598259803) — @zeyi2 **[REGULAR]** — see meta issue #157287 for existing rename examples

### Alias docs: "The X check is an alias, please see Y"; keep tool-specific references (cpplint) in the original docs
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2596825805) — @zeyi2 **[REGULAR]** — alias sentence with 80 chars
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2596827251) — @zeyi2 **[REGULAR]** — move text to google-readability-casting docs
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2602105446) — @vbvictor **[REGULAR]** — cpplint.py stays in alias docs
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2595575019) — @vbvictor **[REGULAR]** — should be moved to google docs as before
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2597638822) — @zeyi2 **[REGULAR]** — alias docs use References section with cpplint name
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2604354765) — @vbvictor **[REGULAR]** — order link placement
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2598275897) — @zeyi2 **[REGULAR]** — :doc: link fixes CI failure

### When moving/renaming a CERT check, keep an alias and name the new check descriptively (drop libc-specific bits)
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#issuecomment-3412858507) — @PiotrZSL **[REGULAR]** — libc in name unnecessary; suggests raw-memory-call-on-nontrivial-type
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#issuecomment-3412885088) — @vbvictor **[REGULAR]** — +1 bugprone-raw-memory-call-on-nontrivial-type
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2435696239) — @vbvictor **[REGULAR]** — alias doc: "cert-oop57-cpp check is an alias, please see"
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2435706017) — @vbvictor **[REGULAR]** — leave CERT link in doc as in #160275

### File names must match check name spelling (Nontrivial)
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2444471005) — @zwuis **[REGULAR]** — file name should be "Nontrivial" not "NonTrivial"

### Prefer generic type-based approach over type-name options when naming/scoping a check
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2364844813) — @5chmidti **[REGULAR]** — remove PairTypes in favor of types supporting structured bindings; generic better than option
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2352768964) — @vbvictor **[REGULAR]** — duck-typing instead of list of types
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2354023717) — @HerrCai0907 **[REGULAR]** — structured binding works for all POD-like; relax two-member limit?
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2355779668) — @HerrCai0907 **[REGULAR]** — worry about abuse; relax 2 member requirement, rename option
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366170309) — @vbvictor **[REGULAR]** — stick to pair-like for now; N-types later with max N option

### Don't put checks that break code in modernize-; modernize must be smooth/non-breaking
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#pullrequestreview-2812322629) — @vbvictor **[REGULAR]** — move to cppcoreguidelines-; enum->enum class breaks hundreds of places; not modernize

### Use rename_check.py when moving/renaming a check
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#pullrequestreview-2812322629) — @vbvictor **[REGULAR]** — use clang-tidy/rename_check.py

### Generalize style-enforcing checks beyond LLVM-specific naming (misc-static-or-anonymous-namespace)
- [PR #142839 (merged)](https://github.com/llvm/llvm-project/pull/142839#pullrequestreview-2946504478) — @5chmidti **[REGULAR]** — generalize to enforce either static or anonymous namespaces; not LLVM-specific
- [PR #142839 (merged)](https://github.com/llvm/llvm-project/pull/142839#issuecomment-3057475677) — @carlosgalvezp **[REGULAR]** — single check enforcing either style; llvm- alias with config
- [PR #142839 (merged)](https://github.com/llvm/llvm-project/pull/142839#pullrequestreview-2946793062) — @5chmidti **[REGULAR]** — LGTM after discussion

### Check names: use consistent spelling of compound words (stringview vs string-view)
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#pullrequestreview-2548950785) — @PiotrZSL **[REGULAR]** — should be readability-stringview-substr; 2 other checks use "stringview"

### Check names: rename files when check is renamed
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r2822398515) — @zeyi2 **[REGULAR]** — renamed check; rename .cpp/.h to StringviewSubstrCheck

### Don't add a new module in the same PR as a check; split module creation
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#issuecomment-2468055515) — @carlosgalvezp **[REGULAR]** — qt module should be separate patch; adding a module is big
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818106143) — @5chmidti **[REGULAR]** — provide header+namespace as option; Qt module not needed
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825279430) — @5chmidti **[REGULAR]** — aliases with changed options exist; add if no one blocks

### Aliases and global options: alias docs should refer to main check
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1810834821) — @EugeneZelenko **[REGULAR]** — should just refer to main check; see other alias docs
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1810843512) — @EugeneZelenko **[REGULAR]** — is there a global IncludeStyle option?
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818105841) — @5chmidti **[REGULAR]** — IncludeStyle global option, each check has own to override
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1823273936) — @carlosgalvezp **[REGULAR]** — move to top-level configuration, not per check
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1823276933) — @EugeneZelenko **[REGULAR]** — created #113577
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#issuecomment-2530691036) — @HerrCai0907 **[REGULAR]** — RFC about global config for common libraries
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825283432) — @5chmidti **[REGULAR]** — C++ Core Guidelines -> QT in alias docs
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825284623) — @5chmidti **[REGULAR]** — Guidelines leftover

### Pick the right module: controversial/rare checks do not belong in readability
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#pullrequestreview-1813078543) — @PiotrZSL **[REGULAR]** — many projects enable all readability checks; this controversial one would be misc
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885058640) — @carlosgalvezp **[REGULAR]** — cannot think of category except misc

### Name the check after what is wrong, not after a narrow implementation detail
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706831159) — @PiotrZSL **[REGULAR]** — name should say what's wrong; call bugprone-incorrect-enable-shared-from-this
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706856804) — @PiotrZSL **[REGULAR]** — or bugprone-non-public-enable-shared-from-this

### Name the check after what it does and its language scope (e.g. C++20-only => modernize-use-std-numbers); avoid overlap with future checks
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#issuecomment-1722288055) — @PiotrZSL **[REGULAR]** — scope fine, but C++20-limited so rename to modernize-use-std-numbers
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#issuecomment-1722290124) — @PiotrZSL **[REGULAR]** — name should reflect std::numbers; pre-C++20 would be a different check (M_PI etc.)
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#issuecomment-1722290242) — @PiotrZSL **[REGULAR]** — reduce name scope to avoid overlap unless pre-C++20 supported

### Consider a more precise check name when the scope is narrow
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#pullrequestreview-1806562372) — @PiotrZSL **[REGULAR]** — maybe readability-redundant-inline is sufficient for the current scope

## 2. Belongs in clang-tidy vs static analyzer vs compiler warning (scope/need/duplication of existing checks)

### Back performance claims with evidence (godbolt/benchmarks)
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#issuecomment-4522908585) — @unterumarmung **[REGULAR]** — asm identical; benchmark on par
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#issuecomment-4494031877) — @zwuis **[REGULAR]** — P1169 motivation for static specifier

### Moving/renaming: alias existing check, remove Options section from old doc
- [PR #190449 (merged)](https://github.com/llvm/llvm-project/pull/190449#discussion_r3035370336) — @zeyi2 **[REGULAR]** — remove Options section in original documentation

### If clang already warns about the construct, say so; clang diagnostics can be disabled so still allow checks
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3025963755) — @localspook **[REGULAR]** — say "clang itself warns on duplicate qualifiers", not "clang analyzer"
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3563393539) — @vbvictor **[REGULAR]** — clang warning may be turned off by users (-Wno-duplicate-decl-specifier); assert only one const
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3035719863) — @EugeneZelenko **[REGULAR]** — Clang capitalization

### Prefer extending an existing check (modernize-use-ranges) over a new one
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#issuecomment-3884811107) — @vbvictor **[REGULAR]** — should be part of modernize-use-ranges; opt-in; handle ctor and stl calls
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#issuecomment-3888920414) — @zwuis **[REGULAR]** — +1 part of modernize-use-ranges; ranges::to for containers lacking from_range_t

### Check existing issues for design direction (#124963)
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#issuecomment-3884811107) — @vbvictor **[REGULAR]** — brings towards issue #124963

### Language-extension-only syntax (Clang-only attributes) must not be diagnosed/fixed
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2808272016) — @zwuis **[REGULAR]** — attributes on using-declarations is Clang-only extension; do not diagnose
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2796552350) — @zwuis **[REGULAR]** — is this syntax valid? attributes here?
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2807463509) — @zwuis **[REGULAR]** — using NS::Type __attribute__ generated by fix-it

### Check overlap with other recent patches (#151035)
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2796539391) — @zwuis **[REGULAR]** — redundant now; see #151035

### Overlap with existing check: ensure new one covers all old test cases, then deprecate old
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#issuecomment-3864009910) — @vbvictor **[REGULAR]** — overlaps assignment-in-if-condition; ensure all its test cases warn; deprecate later
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2831484730) — @EugeneZelenko **[REGULAR]** — isn't this #181558? SonarQube has similar rule

### Reference equivalent rules in other tools
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2831484730) — @EugeneZelenko **[REGULAR]** — SonarQube similar rule

### No mention of MISRA in docs/tests (licensing)
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3652673565) — @carlosgalvezp **[REGULAR]** — cannot have any mention of MISRA in docs
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2683843665) — @carlosgalvezp **[REGULAR]** — cannot have any mention of MISRA

### Look at related open PRs/issues before duplicating (init-statement checks, cppcheck variableScope)
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3734737215) — @vbvictor **[REGULAR]** — PR #171086 partially about scope reduction
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3735017928) — @zwuis **[REGULAR]** — issue #22366 not closed because fix-its not implemented
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3734510608) — @firewave **[REGULAR]** — cppcheck trac for improvements
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3648566510) — @PiotrZSL **[REGULAR]** — attached sample of a similar check

### Document false-negative/false-positive terminology correctly in docs
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2608987640) — @jvoung — "generate false negatives" wording wrong; "cannot prove safe"?
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2610675037) — @jvoung — clarify unsafe warning may be false positive

### Mention equivalent rules in other tools (SonarQube) in docs
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#issuecomment-3686993948) — @EugeneZelenko **[REGULAR]** — mention SonarQube equivalent rule RSPEC-6005

### Check can be useful for new code even if not enabled on whole project
- [PR #142839 (merged)](https://github.com/llvm/llvm-project/pull/142839#issuecomment-2944166386) — @AaronBallman **[REGULAR]** — reasonable idea; can't turn on in CI except for new code but handy

### Make checks generic rather than specific to a few class types (e.g. regex, containers)
- [PR #131455 (open)](https://github.com/llvm/llvm-project/pull/131455#issuecomment-2727016505) — @PiotrZSL **[REGULAR]** — no point splitting; make generic, no code specific to std::regex
- [PR #131455 (open)](https://github.com/llvm/llvm-project/pull/131455#pullrequestreview-2687908104) — @PiotrZSL **[REGULAR]** — not easy: modification, move, reassign, thread safety; default config should include STL classes

### Don't duplicate logic of existing checks (misc-const-correctness)
- [PR #131455 (open)](https://github.com/llvm/llvm-project/pull/131455#issuecomment-2726738119) — @firewave **[REGULAR]** — should not duplicate const-correctness logic; thread-safety of static init pre-C++11

### Cppcoreguidelines- checks should follow the guideline strictly
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2071807369) — @vbvictor **[REGULAR]** — if following CppCoreGuidelines strictly, no mention of established pattern; remove condition or add option
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2073586151) — @aaronpuchert — option for scope vs conversion aspect better than separate check

### Third-party library-specific checks may not belong in clang-tidy
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2646766113) — @HerrCai0907 **[REGULAR]** — should we accept common-library custom checks? CI time, binary size; need guideline
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2647126655) — @carlosgalvezp **[REGULAR]** — library should provide migration; keep clang-tidy for C++/STL; use plugin
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2647830308) — @whisperity **[REGULAR]** — already abseil-, boost-, cppcoreguidelines-, fuchsia-, linuxkernel-, zircon-
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2647890683) — @AaronBallman **[REGULAR]** — boost near-STL, abseil/cert/cppcore are standards; wouldn't add fuchsia/linuxkernel today

### Check scope with other string types (wchar_t, string_view)
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#discussion_r1949428354) — @AaronBallman **[REGULAR]** — handle wchar_t/std::wstring and string_view?

### Ask maintainers early whether a library-specific check is acceptable (avoid wasted effort)
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2646766113) — @HerrCai0907 **[REGULAR]** — frustrating to write code that can't be merged

### If the compiler already warns about it, it should not be a tidy check
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1877488624) — @HerrCai0907 **[REGULAR]** — if clang provides warning, don't check in clang-tidy
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1876538141) — @carlosgalvezp **[REGULAR]** — "warning on integer comparison" already exists

### Checks must be actionable: only warn when the fix is available in the active language mode
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1876009620) — @carlosgalvezp **[REGULAR]** — checks must be actionable; modernize checks only active in applicable standard
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1876538141) — @carlosgalvezp **[REGULAR]** — without a fix users litter static_casts; noisy in real code
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1852093118) — @HerrCai0907 **[REGULAR]** — check enabled before C++20 looks like false positive; document
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818113140) — @5chmidti **[REGULAR]** — language check only for fixit means cmp_* suggested in C++11
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825285211) — @5chmidti **[REGULAR]** — add "since C++20" note to docs

### Justify the need: cite coding guidelines/real bugs; checks with no motivation or "nano-optimization" get rejected
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#pullrequestreview-1813078543) — @PiotrZSL **[REGULAR]** — no use case; explicit return is more readable; not readability, at most misc
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1884797232) — @AaronBallman **[REGULAR]** — no motivation; ask which style guides require/forbid it; should work in C too
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885058640) — @carlosgalvezp **[REGULAR]** — opposite of readability; which guidelines promote this?
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885092466) — @EugeneZelenko **[REGULAR]** — original issue was closed as wontfix
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885095044) — @PiotrZSL **[REGULAR]** — closing; nano-optimization active on a single function per project

### Check whether the issue was accepted (not wontfix/not triaged) before implementing
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885092466) — @EugeneZelenko **[REGULAR]** — issue wontfix
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885100780) — @PiotrZSL **[REGULAR]** — ~600 issues, not all reviewed; pick another and ask
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885650485) — @carlosgalvezp **[REGULAR]** — look into recent issues; older ones may not have been reviewed thoroughly

### Define check scope: restrict to what rule/ docs promise; ask whether return type matters
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1574194770) — @SimplyDanny **[REGULAR]** — should check require return type be const reference too? AUTOSAR rule scope
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1575395555) — @SimplyDanny **[REGULAR]** — OK after clarification

### Verify the check is not too strict / could change performance or semantics (attributes, always_inline)
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#pullrequestreview-1773901616) — @PiotrZSL **[REGULAR]** — removing inline may decrease performance; ignore functions with always_inline/never_inline attrs
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1421607784) — @PiotrZSL **[REGULAR]** — static/anon-namespace/template inline only a hint; suggest StrictMode option
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1422019602) — @FalcoGer — cppref: static/anon-ns inline is pointless not implicit; templates similar
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1422062888) — @FalcoGer — inline on templates/static also acts as optimization hint; godbolt demo
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1421607202) — @PiotrZSL **[REGULAR]** — C++ Insights says inline is not redundant; linkage change on forward declaration

## 3. False positives and real-world validation on large codebases

### Verify fix-its for every combination of keywords/attributes/specifiers before submitting
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3229262781) — @unterumarmung **[REGULAR]** — heuristic wrong; some fix-its break code; test every combination
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3219163359) — @zwuis **[REGULAR]** — explicit template parameter list not handled correctly
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3225633029) — @zwuis **[REGULAR]** — tests: requires clause, front attributes, no param list, combinations
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4323428403) — @unterumarmung **[REGULAR]** — explicit object parameter (this auto self) lambdas
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3219141769) — @zwuis **[REGULAR]** — this is wrong (reviewer points to cppreference)
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3219176384) — @zwuis **[REGULAR]** — this is wrong
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3225555857) — @zwuis **[REGULAR]** — wrong; read cppreference again
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3220892215) — @unterumarmung **[REGULAR]** — () not needed per 4th definition
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3220860206) — @unterumarmung **[REGULAR]** — if it wasn't wrong, doesn't matter
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3229320431) — @unterumarmung **[REGULAR]** — are there lambdas with no bodies?

### Test check on real code (LLVM) to find FP/FN before submitting
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#pullrequestreview-4677892648) — @vbvictor **[REGULAR]** — did you test against codebases like LLVM? find FP/FN beforehand

### Multiple declarators in one declaration: warn without fix when unsafe
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#pullrequestreview-4677892648) — @vbvictor **[REGULAR]** — constexpr const int a=1,b=2 / &b = a: warn with no fixit
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3566420640) — @vbvictor **[REGULAR]** — match DeclStmt and count decls instead of scanning DeclContext
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3566427634) — @vbvictor **[REGULAR]** — add note: separate declarations; maybe option later

### Template-dependent and macro-origin const: warn/skip decisions
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3024608589) — @localspook **[REGULAR]** — template T = int*: const still redundant; warning correct
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036301266) — @localspook **[REGULAR]** — decltype case: warning correct
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3035955695) — @localspook **[REGULAR]** — don't warn when const comes from macro, like redundant-inline-specifier
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3024610648) — @localspook **[REGULAR]** — add tests where const comes from macro

### Special types (nullptr_t, pointers, auto, string literals)
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3035914246) — @localspook **[REGULAR]** — does nullptr_t need special casing?
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036632768) — @vbvictor **[REGULAR]** — test constexpr const auto str = "hello"
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036633963) — @vbvictor **[REGULAR]** — add Foo*& and Foo&*

### Run on clang/cppcheck and share a test report
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#pullrequestreview-3769706679) — @zeyi2 **[REGULAR]** — ran on clang and cppcheck; report link

### Cases the fix cannot represent (elaborated type, attributes, C++23 init-statement) must not warn
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#pullrequestreview-3788500273) — @zwuis **[REGULAR]** — C++23 if-init allows type alias but not using-declaration
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2867890819) — @localspook **[REGULAR]** — no way to turn into using-declaration; shouldn't warn
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2869978254) — @localspook **[REGULAR]** — using class n1::Elab invalid syntax
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2825532160) — @zwuis **[REGULAR]** — turn init-statement condition into matcher
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2796533187) — @zwuis **[REGULAR]** — tests for this branch missing

### Dependent types, macros, and invalid locations
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2836003574) — @vbvictor **[REGULAR]** — bind typeLoc; unless(isDependantType, isInMacro)
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2879796906) — @vbvictor **[REGULAR]** — TypeEndLoc.isInvalid() || isMacroID() return
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2825519109) — @zwuis **[REGULAR]** — when is location invalid?
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2835771993) — @zwuis **[REGULAR]** — StartLoc.isInvalid redundant

### Run the check on real codebases and share the report
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-3769588853) — @zeyi2 **[REGULAR]** — ran on cppcheck, curl, clang; report link; is if((x = dyn_cast<>) && ..) FP?

### Consider common intentional patterns (extra parentheses) as non-FP
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-3769588853) — @zeyi2 **[REGULAR]** — extra parentheses signal intentional assignment

### Precedence mistakes in tests/examples
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#issuecomment-3867087953) — @zwuis **[REGULAR]** — a = b && c is a = (b && c); not (a = b) && c
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#issuecomment-3867111159) — @zeyi2 **[REGULAR]** — nice catch

### Check operands of logical operators and negation too
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-3769228165) — @zwuis **[REGULAR]** — operands of && and || checked; check ! too

### Compound assignment operators: should check +=, -=, etc.?
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-3766753159) — @vbvictor **[REGULAR]** — should we also catch +=, -=, *=, |=?

### Support GNU ?: BinaryConditionalOperator or leave FIXME
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-3797953880) — @zeyi2 **[REGULAR]** — add BinaryConditionalOperator support
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-3869206514) — @vbvictor **[REGULAR]** — only FIXME is GNU extension; can leave

### Avoid known false positives; exclude those cases rather than ship FPs
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2680049385) — @firewave **[REGULAR]** — should not introduce known FPs even temporarily; exclude those cases
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679515795) — @zeyi2 **[REGULAR]** — counter in while(true) FP; need liveness analysis
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679899620) — @zeyi2 **[REGULAR]** — ok to improve later but add FIXME comment in testcase
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3703160227) — @zeyi2 **[REGULAR]** — inconsistent modification detection could cause FPs (unsafe moves)
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3703086933) — @zwuis **[REGULAR]** — case not handled correctly (decltype / reassign unique_lock)

### Exclude side-effect initializers, RAII/non-trivial types, volatile/atomic from "move" suggestions
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3735420162) — @firewave **[REGULAR]** — func() initializer may have side effects; exclude for now
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3734510608) — @firewave **[REGULAR]** — negative tests for non-trivial types and side effects
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3648566510) — @PiotrZSL **[REGULAR]** — side-effect calls, RAII types, value changes of var2, std::move
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3703160227) — @zeyi2 **[REGULAR]** — add tests for std::atomic and volatile
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3703086933) — @zwuis **[REGULAR]** — std::unique_lock reassign case

### Run the new check over clang-tidy / llvm / mlir / clang sources before submitting
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3743781296) — @firewave **[REGULAR]** — run on clang-tools-extra/clang-tidy as smoketest; publish fixes as separate PR
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3743844993) — @vbvictor **[REGULAR]** — better run on llvm, mlir, clang: weirder stuff

### Handle decltype and unevaluated uses as references to the variable
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679611042) — @zwuis **[REGULAR]** — decltype(x) must count as use
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679527431) — @zeyi2 **[REGULAR]** — use allDeclRefExprs

### Document false-negative/false-positive terminology correctly in docs
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2608987640) — @jvoung — false negatives wording
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2610675037) — @jvoung — "unsafe" could still be safe (false positive)

### Ask whether defensive handling was ever triggered in practice
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2604369570) — @vbvictor **[REGULAR]** — did this actually fire for you, or precaution?

### Test cases that must NOT warn (variable modified between declarations, ref/const/static fields)
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347188579) — @vbvictor **[REGULAR]** — add case where first var modified before second declared
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347201931) — @vbvictor **[REGULAR]** — c1++ modifies first variable before second declared
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366204509) — @vbvictor **[REGULAR]** — need to check variables are not pointers/references?
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366206697) — @vbvictor **[REGULAR]** — add tests custom pair with const, &, *, static fields
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366249290) — @vbvictor **[REGULAR]** — otherPair with const/ref/static first
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2694125883) — @zwuis **[REGULAR]** — handle extern specifier?
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2694629552) — @zwuis **[REGULAR]** — extern int x; std::tie(x,y)

### False negatives are acceptable if documented ("Limitations" section)
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347184116) — @vbvictor **[REGULAR]** — add Limitations section with PR description text
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2702461710) — @vbvictor **[REGULAR]** — only FN: leave as is
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#issuecomment-3346117299) — @vbvictor **[REGULAR]** — go with what's easier: simply ignoring; add examples in tests
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2364776528) — @5chmidti **[REGULAR]** — doc: check doesn't handle some situations
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2702492919) — @EugeneZelenko **[REGULAR]** — except const and & since not common

### Handle patterns beyond the obvious (VarDecl, VarDecl, NonVarDecl; multiple decompositions; popular iteration patterns)
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2354017533) — @HerrCai0907 **[REGULAR]** — does not match VarDecl, VarDecl, NonVarDecl
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366246890) — @vbvictor **[REGULAR]** — multiple decompositions in one compound stmt; add test
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2398271229) — @vbvictor **[REGULAR]** — test operator*() and for (auto [k,v] : map)
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2398298363) — @vbvictor **[REGULAR]** — allow different field names as long as two

### Verify check handles object lifetime, modification and thread safety
- [PR #131455 (open)](https://github.com/llvm/llvm-project/pull/131455#pullrequestreview-2687908104) — @PiotrZSL **[REGULAR]** — need const-only usage, no move/reassign; thread_local for threads
- [PR #131455 (open)](https://github.com/llvm/llvm-project/pull/131455#issuecomment-2726738119) — @firewave **[REGULAR]** — static init only thread-safe from C++11; read-only objects only
- [PR #131455 (open)](https://github.com/llvm/llvm-project/pull/131455#issuecomment-2727016505) — @PiotrZSL **[REGULAR]** — enable only for objects meeting conditions (const use, not moved)

### Static init, global variables, anonymous namespace suggestions
- [PR #131455 (open)](https://github.com/llvm/llvm-project/pull/131455#issuecomment-2726738119) — @firewave **[REGULAR]** — globals should be static or anonymous

### Think about initialization patterns (init list, casts) the check may miss
- [PR #131455 (open)](https://github.com/llvm/llvm-project/pull/131455#pullrequestreview-2687908104) — @PiotrZSL **[REGULAR]** — class may be initialized via init list; static casts in args break it

### Fixes must not produce non-compiling code; emit warning without fix
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#pullrequestreview-2516419492) — @5chmidti **[REGULAR]** — fix can produce code that can't compile; detect ExprWithCleanups; warn without fix

### Check boundary safety (UB) of suggested replacement in docs
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#pullrequestreview-3835478110) — @zeyi2 **[REGULAR]** — remove_suffix(n) with n > size is UB; add boundary notes

### Consider all variants (const version, other operand patterns)
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r1891642853) — @denzor200 **[REGULAR]** — why no match for sv = sv2; remove_suffix?
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r1891641720) — @denzor200 **[REGULAR]** — add size() stub and tests
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r1893264763) — @5chmidti **[REGULAR]** — update by adding other two patterns
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r2836102964) — @zeyi2 **[REGULAR]** — ignoringParenImpCasts may fail for (size_t)0

### Expect noise on real-world code for broad checks; consider limited first version
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1876538141) — @carlosgalvezp **[REGULAR]** — expect very noisy in real-world codebase
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1877488624) — @HerrCai0907 **[REGULAR]** — limit first version to C++20

### Handle char, signed char and unsigned char as special integer cases
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1865962150) — @HerrCai0907 **[REGULAR]** — char is special case; isUnsignedInteger
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1865966304) — @HerrCai0907 **[REGULAR]** — add tests for char types

### Handle literal operands without implicit cast
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#pullrequestreview-2449763057) — @5chmidti **[REGULAR]** — literals have no implicit cast so not flagged

### Don't fire in template instantiations with overloaded operators
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818116690) — @5chmidti **[REGULAR]** — unless(isInstantiationDependent()); overloaded operators
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825255672) — @5chmidti **[REGULAR]** — isInTemplateInstantiation better

### Match canonical types to find aliased types
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818121541) — @5chmidti **[REGULAR]** — hasType(hasCanonicalType(...)) to find aliased types
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825259385) — @5chmidti **[REGULAR]** — push IsSigned into the matcher

### Run the new check on large real code bases (e.g. LLVM) and report the result
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#issuecomment-1717631631) — @PiotrZSL **[REGULAR]** — run it on a code base like llvm to verify no false positives
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#issuecomment-1721018875) — @PiotrZSL **[REGULAR]** — ran on two bigger projects, nothing found; false-positive wise fine

### Expect false positives on complex heuristics checks; merge so users can test
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#pullrequestreview-1763291744) — @PiotrZSL **[REGULAR]** — check is complicated, expect false positives/issues after release

### Handle forward declarations / redeclarations without warning spam
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1403989305) — @PiotrZSL **[REGULAR]** — template forward declaration with inline: do we spam a warning?
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1403989885) — @PiotrZSL **[REGULAR]** — maybe = default methods should be ignored
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1403991243) — @PiotrZSL **[REGULAR]** — variables in anonymous namespace / already internal linkage?
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1403991603) — @PiotrZSL **[REGULAR]** — what if function is in anonymous namespace

### Think through variable lifetime edge cases (static locals, references, pointers, function arguments)
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355054782) — @PiotrZSL **[REGULAR]** — static locals not destroyed on function exit; maybe exclude
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355056729) — @PiotrZSL **[REGULAR]** — add test with mutex being a reference or pointer
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355057549) — @PiotrZSL **[REGULAR]** — add test with mutex as function argument
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355059320) — @PiotrZSL **[REGULAR]** — test with mutex in higher-level scope
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362777758) — @sam-mccall — matcher contract on "before" wrong for scope; yield only VarDecls and document it

### Pick the best match when multiple matchers may fire (nearest value, not first)
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#pullrequestreview-1721916312) — @PiotrZSL **[REGULAR]** — multiple matchers pick first match not nearest; leads to bugs with proper values

### Acknowledge heuristics' limits in docs and keep default lists sensible
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362749768) — @sam-mccall — lock_guard heuristic imperfect (spinlocks) but useful; may need refinement
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355043516) — @PiotrZSL **[REGULAR]** — consider putting std::mutex etc. by default in list
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1360638469) — @PiotrZSL **[REGULAR]** — scoped_lockable is a clang extension; std::lock_guard not marked, list them by default
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362335585) — @PiotrZSL **[REGULAR]** — what about std::unique_lock?
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362761803) — @sam-mccall — mention why unique_lock is ignored
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362743328) — @sam-mccall — prefer std::lock_guard in the docs

## 4. Options and configurability

### Justify every option; options need motivation (OnlyNamespaceScope)
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#pullrequestreview-3870797614) — @localspook **[REGULAR]** — motivation behind OnlyNamespaceScope option?
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#pullrequestreview-3873475501) — @localspook **[REGULAR]** — not convinced but ok; off by default, small code

### Options docs: Default as separate statement at end
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2779380092) — @EugeneZelenko **[REGULAR]** — default in separate statement at end
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2790501799) — @EugeneZelenko **[REGULAR]** — suggested option wording with "Default is `false`"

### Start with no options; add tunables in follow-ups
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3736705277) — @firewave **[REGULAR]** — no options for now; basic functionality first
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3735420162) — @firewave **[REGULAR]** — exclude assignments for now; have a tunable in follow-up

### Check with many FP sources needs configuration options
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3648566510) — @PiotrZSL **[REGULAR]** — lots of config options to deal with FPs; options to exclude types

### Document option defaults and format consistently
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2453081118) — @EugeneZelenko **[REGULAR]** — Specify extra functions ... semicolon-delimited list. Default is empty string
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2453082324) — @EugeneZelenko **[REGULAR]** — same for memcpy option
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2453082961) — @EugeneZelenko **[REGULAR]** — same for memcmp option
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2452283943) — @vbvictor **[REGULAR]** — only say new functions via semicolon-delimited list; default empty
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2456141851) — @vbvictor **[REGULAR]** — alphabetical order

### Document custom option syntax with examples and defaults
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347181626) — @vbvictor **[REGULAR]** — Example: `MyPairType;OtherPairType`. Default is std::pair
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347184407) — @vbvictor **[REGULAR]** — reference option via :option:
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2352731790) — @EugeneZelenko **[REGULAR]** — semicolon-separated list wording

### Offer an option instead of dropping/hardcoding relaxations (IgnoreInClasses)
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2071807369) — @vbvictor **[REGULAR]** — create option like IgnoreInClasses to relax
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2071817346) — @vbvictor **[REGULAR]** — edit into option or remove completely
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2073586151) — @aaronpuchert — option sounds good for scope-only users

### Provide exclusion options for generic checks (ExcludeRegexp)
- [PR #131455 (open)](https://github.com/llvm/llvm-project/pull/131455#issuecomment-2727016505) — @PiotrZSL **[REGULAR]** — add ExcludeRegexp to make it work for all objects except some

### Document options: Options heading, default format, alphabetical order
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082001812) — @vbvictor **[REGULAR]** — add "Options" header before options
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082031361) — @vbvictor **[REGULAR]** — "Default is `false`" is preferred way
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2081977053) — @vbvictor **[REGULAR]** — alphabetical order

### Tests must cover options (check-suffix)
- [PR #142839 (merged)](https://github.com/llvm/llvm-project/pull/142839#discussion_r2159210598) — @5chmidti **[REGULAR]** — combine files with check-suffix and RUN lines to test options true-negatives
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082035147) — @vbvictor **[REGULAR]** — break long RUN line with config
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2127155915) — @carlosgalvezp **[REGULAR]** — merge test files; CHECK-MESSAGES-FULL for option disabled

### Document all options (e.g. IsQtApplication) and their effect
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825287849) — @5chmidti **[REGULAR]** — option IsQtApplication must be documented
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818106143) — @5chmidti **[REGULAR]** — provide header and namespace as options for generic check

### Options per check vs global (IncludeStyle)
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1823273936) — @carlosgalvezp **[REGULAR]** — duplicated per check; should be top-level

### Make hard-coded thresholds configurable and document options
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#pullrequestreview-1721916312) — @PiotrZSL **[REGULAR]** — precision 0.001 should be a configuration option
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1414422652) — @PiotrZSL **[REGULAR]** — document IncludeStyle and DiffThreshold options
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1421607784) — @PiotrZSL **[REGULAR]** — add StrictMode option; true warns also for templates/static/anon namespace

### Document defaults and list syntax of options
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355048612) — @PiotrZSL **[REGULAR]** — add info at the end about the default value
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355049448) — @PiotrZSL **[REGULAR]** — spaces shouldn't be used in this list
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362567323) — @PiotrZSL **[REGULAR]** — single backtick fine for option values
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355043516) — @PiotrZSL **[REGULAR]** — maybe name option RAIITypesList

### Reuse existing name matchers for list options
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355038122) — @PiotrZSL **[REGULAR]** — utilize MatchesAnyListedNameMatcher or make NameMatcher public

## 5. AST matcher idioms, language-mode guards, traversal mode, performance

### Use getCheckTraversalKind TK_IgnoreUnlessSpelledInSource to avoid duplicate diagnostics in template instantiations
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4265908890) — @unterumarmung **[REGULAR]** — override getCheckTraversalKind; template instantiations diagnosed more than once

### Put as much logic as possible in the AST matcher; assert for bound nodes
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3220864771) — @unterumarmung **[REGULAR]** — all of this should be in AST matcher
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3220896295) — @unterumarmung **[REGULAR]** — assert(Lambda && "lambda should be bound by the matcher")

### Common code vs conditional InsertLoc computation
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3229273945) — @unterumarmung **[REGULAR]** — common code; only InsertLoc conditional

### Avoid Lexer where possible; extract into separate function
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3269900768) — @unterumarmung **[REGULAR]** — can we do without lexer? separate function

### Don't insert spaces in fix-its; formatter handles it
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3269896793) — @unterumarmung **[REGULAR]** — check should not insert spaces; formatting tool; personal opinion

### Language mode: constexpr exists in C23 too
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3018628499) — @localspook **[REGULAR]** — constexpr variables added to C23; LangOpts.CPlusPlus11 || C23; update docs

### Reduce parameters: pass SourceManager and context, not whole result
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3544676370) — @vbvictor **[REGULAR]** — pass only Source manager and context

### Use isValid() instead of double negation
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3564269335) — @vbvictor **[REGULAR]** — use isValid/Valid to avoid double negation
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3035914825) — @localspook **[REGULAR]** — if (FileRange.isInvalid())

### Helpers in headers: follow existing checks' uniform style
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3054355558) — @unterumarmung **[REGULAR]** — move to header to make them inline?
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3544547580) — @vbvictor **[REGULAR]** — usually kept in headers; keep uniform; compile time negligible
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3544556453) — @vbvictor **[REGULAR]** — favor readability over possible compile-time perf
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3054376538) — @unterumarmung **[REGULAR]** — same about inline

### Handle language-standard differences in aggregate rules (C++11 vs C++14)
- [PR #182061 (open)](https://github.com/llvm/llvm-project/pull/182061#discussion_r2904877110) — @zeyi2 **[REGULAR]** — aggregate definition differs C++11/14; handle or raise to C++14

### Use llvm::all_of and direct ctor ranges
- [PR #182061 (open)](https://github.com/llvm/llvm-project/pull/182061#discussion_r2904936286) — @zeyi2 **[REGULAR]** — use Record->ctors() directly
- [PR #182061 (open)](https://github.com/llvm/llvm-project/pull/182061#discussion_r2904950386) — @zeyi2 **[REGULAR]** — use llvm::all_of

### Use getAsTemplateSpecializationType per Type class docs
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2793478847) — @zwuis **[REGULAR]** — use getAsTemplateSpecializationType; Type class internals manual

### Remove unnecessary IncludeInserter machinery
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2794375064) — @localspook **[REGULAR]** — include unnecessary; std::vector range ctor available; remove IncludeInserter

### Use matchers instead of ifs in check(); use assert where guaranteed
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2779241324) — @zeyi2 **[REGULAR]** — make a matcher for these ifs
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2779237267) — @zeyi2 **[REGULAR]** — TSI checked non-null; assert
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2779237714) — @zeyi2 **[REGULAR]** — assert(Target)
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2796541632) — @zwuis **[REGULAR]** — use assert; check called only on match
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2879807556) — @vbvictor **[REGULAR]** — check in matchers
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2791571619) — @zeyi2 **[REGULAR]** — pseudocode for matcher
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2794646864) — @zwuis **[REGULAR]** — see ASTMatchersMacros.h for matcher macros

### Use TK_IgnoreUnlessSpelledInSource via getCheckTraversalKind to avoid scanning instantiations
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2869913002) — @localspook **[REGULAR]** — getCheckTraversalKind returning TK_IgnoreUnlessSpelledInSource

### Understand Type class API (getAs strips sugar) when matching alias/typedef types
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2794705504) — @zwuis **[REGULAR]** — getAs may cause issue; read InternalsManual Type class

### Naming/API: avoid misleading terms ("Nominal")
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2879768148) — @vbvictor **[REGULAR]** — what does Nominal mean in TypeLoc?
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2912450815) — @vbvictor **[REGULAR]** — Nominal left here
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2879770861) — @vbvictor **[REGULAR]** — TypePtr() always non-null?
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2879788829) — @vbvictor **[REGULAR]** — TypeAliasDecl is NamedDecl; pass two NamedDecls
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2879794469) — @vbvictor **[REGULAR]** — isa<TranslationUnitDecl, NamespaceDecl>

### Overloaded operators: binaryOperation also matches CXXOperatorCallExpr
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2777299845) — @vbvictor **[REGULAR]** — add overloaded operator tests; getNodeAs<BinaryOperator> may fail

### Use llvm::TypeSwitch / immediately invoked lambda; drop redundant template args
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2778901758) — @zwuis **[REGULAR]** — immediately called lambda or llvm::TypeSwitch to simplify
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2825750392) — @zwuis **[REGULAR]** — Case<Type> template arg can be omitted

### Use assert when matchers guarantee match
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2778908454) — @zwuis **[REGULAR]** — use assert; check called only if matcher matched

### Avoid needless casts and nested ifs
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2831430645) — @vbvictor **[REGULAR]** — ParenExpr already an Expr; no cast
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2831471163) — @vbvictor **[REGULAR]** — avoid nesting ifs via if-init

### Use StringRef
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2777305712) — @vbvictor **[REGULAR]** — could we use StringRef

### Use RecursiveASTVisitor rather than getParents for scope analysis (performance)
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3648566510) — @PiotrZSL **[REGULAR]** — do not use getParents; too slow; write RecursiveASTVisitor
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3647831611) — @zwuis **[REGULAR]** — use (Dynamic)RecursiveASTVisitor to find innermost scope
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2680307703) — @PiotrZSL **[REGULAR]** — reply: no, it may not

### Reuse utils (allDeclRefExprs) instead of wrapping
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679527431) — @zeyi2 **[REGULAR]** — use utils::decl_ref_expr::allDeclRefExprs
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2724773492) — @zwuis **[REGULAR]** — why wrapper of allDeclRefExprs

### Move logic from check() into matcher; use assert when matcher guarantees
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679532517) — @zeyi2 **[REGULAR]** — add unless(hasParent(declStmt(hasParent(forStmt)))) in matcher
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679677021) — @zwuis **[REGULAR]** — use assert; check called only if matcher matched
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679677977) — @zwuis **[REGULAR]** — put this logic in matcher
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679681201) — @zwuis **[REGULAR]** — exclude parameters only in this part?

### Redundant matchers (CXXMemberCallExpr derived from CallExpr)
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2724780074) — @zwuis **[REGULAR]** — derived classes of CallExpr; no need
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2724780626) — @zwuis **[REGULAR]** — two matchers do same thing

### Use cast<> when type known, dyn_cast otherwise
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2724781362) — @zwuis **[REGULAR]** — use cast

### Consider excluding implicit templates
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3648566510) — @PiotrZSL **[REGULAR]** — consider excluding implicit templates

### Override isLanguageVersionSupported
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2604365712) — @vbvictor **[REGULAR]** — override isLanguageVersionSupported returning LangOpts.CPlusPlus

### Tests when renaming: move relevant cases instead of duplicating tests
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2595920623) — @zeyi2 **[REGULAR]** — duplicating tests unnecessary; move relevant test case

### Keep logic in matchers; avoid hasParent/getParents in check()
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2364868879) — @5chmidti **[REGULAR]** — move logic out of check into matchers
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2352780241) — @vbvictor **[REGULAR]** — place inside regular matchers with Cxx20 ? notCapturedByLambda() : anything()
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366199764) — @vbvictor **[REGULAR]** — match compoundStmt once and pass ID; avoid getParents; see UseStartsEndsWithCheck
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2364863810) — @5chmidti **[REGULAR]** — matchers for statements immediately following each other
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2362095737) — @vbvictor **[REGULAR]** — CompoundStmt matcher for sequences; ok to move logic out of matchers if more readable

### Complicated matchers should be refactored for maintainability
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2361527017) — @HerrCai0907 **[REGULAR]** — hasPreTwoVarDecl/matchTwoVarDecl too complicated; corner cases
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2361532402) — @HerrCai0907 **[REGULAR]** — inline matchTwoVarDecl
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2361536280) — @HerrCai0907 **[REGULAR]** — clarify DS1/DS2 conditions
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366363128) — @vbvictor **[REGULAR]** — make it work, make it right, make it fast; no benchmarks so accept
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2398303604) — @vbvictor **[REGULAR]** — InnerMatcher on arg 0 -> class name
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2398305000) — @vbvictor **[REGULAR]** — extra ignoringImpCasts needed?
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2402350546) — @vbvictor **[REGULAR]** — name of the matcher
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2693672646) — @zwuis **[REGULAR]** — ignoring matcher semantics with getNumArgs()==1

### Reusable helpers belong in utils
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366203414) — @vbvictor **[REGULAR]** — function useful in other checks; place in utils; template param

### Reuse existing LLVM ADT helpers (reverse_conditionally, llvm::find, Twine)
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2640483697) — @zwuis **[REGULAR]** — llvm::reverse_conditionally exists now
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2640674542) — @zwuis **[REGULAR]** — remove Backwards param (later retracted)
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2352783827) — @vbvictor **[REGULAR]** — use llvm::Twine
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366201960) — @vbvictor **[REGULAR]** — save range then traverse
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2369438725) — @localspook **[REGULAR]** — immediately invoked lambda
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2640737883) — @EugeneZelenko **[REGULAR]** — StringRef?

### Avoid capturing everything in lambdas; avoid duplicated code
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2352793094) — @vbvictor **[REGULAR]** — do we need to capture everything?
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2352755768) — @vbvictor **[REGULAR]** — use lambda with parameter to avoid duplicates
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2694173360) — @zwuis **[REGULAR]** — extract matcher to deduplicate
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2694177735) — @zwuis **[REGULAR]** — duplicate here

### Static helper functions outside anonymous namespace
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347503092) — @vbvictor **[REGULAR]** — make static, out of anon namespace

### Prefer getCheckTraversalKind override over per-matcher traverse
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2071798503) — @vbvictor **[REGULAR]** — remove traverse call; override getCheckTraversalKind
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2073297102) — @aaronpuchert — AsIs simpler if no filter needed; policy question
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2073672182) — @vbvictor **[REGULAR]** — UnlessSpelledInSource skips implicit instantiations; faster; default
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2077829808) — @aaronpuchert — implicit instantiations could emit diagnostic multiple times

### Language-mode via isLanguageVersionSupported
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2071813912) — @vbvictor **[REGULAR]** — return LangOpts.CPlusPlus11

### Do as much as possible inside the matchers
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#pullrequestreview-2548106879) — @5chmidti **[REGULAR]** — move more into matchers; case discrimination by bound nodes
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r1893265719) — @5chmidti **[REGULAR]** — do checking inside matchers

### Exclude template instantiations via unless(isInTemplateInstantiation)
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r1893276759) — @5chmidti **[REGULAR]** — only template declarations matter; instantiation may substitute non-string_view

### Language-mode guard for library types (std::string_view needs C++17)
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r1893264236) — @5chmidti **[REGULAR]** — string_view added in C++17; add isLanguageVersionSupported

### Use fixit helpers (clang::tooling::fixit::getText)
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r2836079103) — @zeyi2 **[REGULAR]** — use clang::tooling::fixit::getText
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r2836082079) — @zeyi2 **[REGULAR]** — llvm::formatv might be better

### Matcher cleanups: don't wrap binaryOperator in expr; use hasOperands; remove unused bindings
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818116389) — @5chmidti **[REGULAR]** — wrapping binaryOperator in expr unnecessary
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818119853) — @5chmidti **[REGULAR]** — use hasOperands
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818117238) — @5chmidti **[REGULAR]** — bound node only asserted; remove binding
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818107524) — @5chmidti **[REGULAR]** — traverse AsIs has no effect; default

### Language-mode guard in isLanguageVersionSupported not in check()
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1876010197) — @carlosgalvezp **[REGULAR]** — move to IsLanguageVersionSupported
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818113140) — @5chmidti **[REGULAR]** — return (IsQt && CPlusPlus17) || CPlusPlus20
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1814724245) — @HerrCai0907 **[REGULAR]** — put C++20 first and QT/C++17 in else

### Use static free functions / StringRef / Twine instead of members and std::string
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818106619) — @5chmidti **[REGULAR]** — could be a free static function
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818108149) — @5chmidti **[REGULAR]** — return llvm::StringRef not std::string
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825278290) — @5chmidti **[REGULAR]** — wrapping in std::string not needed
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825278695) — @5chmidti **[REGULAR]** — use Twine
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818113389) — @5chmidti **[REGULAR]** — add STATIC at end of line; changed few days ago

### Prefer matchers over RecursiveASTVisitor unless there is measured benefit
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#pullrequestreview-2241401837) — @PiotrZSL **[REGULAR]** — original matcher version way better; performance reasoning
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#pullrequestreview-2364922488) — @5chmidti **[REGULAR]** — benchmarked RAV vs matcher: same; matchers preferred, shorter
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1798444552) — @5chmidti **[REGULAR]** — RAV and matcher perform same; 173 s on clang-tools-extra
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#issuecomment-2277270716) — @njames93 — ASTVisitor approach could be better for transitive inheritance
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#issuecomment-2308411498) — @5chmidti **[REGULAR]** — isDerivedFrom exists; check performance of the implementation
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#pullrequestreview-2232523871) — @5chmidti **[REGULAR]** — use pointer set instead of saving names; canonical decl
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#pullrequestreview-2297822223) — @5chmidti **[REGULAR]** — Traverse/WalkUpFrom/Visit naming; calling Visit from Traverse may cause issues
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1719041681) — @PiotrZSL **[REGULAR]** — try traverse instead of visit
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706833730) — @PiotrZSL **[REGULAR]** — hasAnyBase(cxxBaseSpecifier(...).bind) to avoid loop
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#issuecomment-2276473538) — @PiotrZSL **[REGULAR]** — use isDerivedFrom

### Exclude system headers / non-definitions early for speed
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706831886) — @PiotrZSL **[REGULAR]** — consider excluding system headers
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706882896) — @PiotrZSL **[REGULAR]** — unless(isExpansionInSystemHeader())
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1719044353) — @PiotrZSL **[REGULAR]** — exclude non-definitions to avoid processing class multiple times
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1900418101) — @PiotrZSL **[REGULAR]** — may speed up analysis

### Use proper AST APIs (isInStdNamespace/getName, definition vs canonical decl) not string comparisons
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706836924) — @PiotrZSL **[REGULAR]** — no need for getNameAsString
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1719043268) — @PiotrZSL **[REGULAR]** — getQualifiedNameAsString ugly; typedef handling?
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1719043727) — @PiotrZSL **[REGULAR]** — prefer definition; canonical decl is first declaration
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1719046306) — @PiotrZSL **[REGULAR]** — "using namespace std" users; missing std:: separate check
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1719049161) — @PiotrZSL **[REGULAR]** — function too complicated; use isInStdNamespace and getName
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1719044940) — @PiotrZSL **[REGULAR]** — why no ::std::

### Don't recompute the same value twice
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1755126617) — @5chmidti **[REGULAR]** — isStdEnableSharedFromThis called twice; save result
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1755127149) — @5chmidti **[REGULAR]** — same for contains()
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1757654614) — @5chmidti **[REGULAR]** — conditions can be merged

### Handle indirect/transitive inheritance, private base, struct keyword
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#pullrequestreview-2225516656) — @njames93 — what about classes deriving privately from class implementing enable_shared_from_this
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#issuecomment-2276206711) — @njames93 — recursively check inheritance
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1707253545) — @njames93 — add test with struct keyword
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706841304) — @PiotrZSL **[REGULAR]** — add test: private std::enable_shared_from_this
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#pullrequestreview-2241401837) — @PiotrZSL **[REGULAR]** — boost::enable_shared_from_this should be supported, maybe configurable

### Language mode guard
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706837271) — @PiotrZSL **[REGULAR]** — CPlusPlus11
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1900418874) — @PiotrZSL **[REGULAR]** — use -std=c++11-or-later in tests

### Null-safety of matched nodes
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1573294486) — @SimplyDanny **[REGULAR]** — is it safe to assume R valid not nullptr?

### Where to implement small virtual methods (header vs cpp)
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1573295888) — @SimplyDanny **[REGULAR]** — isLanguageVersionSupported implemented in header; where to put?

### Put local helpers/matchers in an anonymous namespace to avoid ODR issues
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1322696718) — @PiotrZSL **[REGULAR]** — put into anonymous namespace to avoid ODR issues
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362570201) — @PiotrZSL **[REGULAR]** — put into anonymous namespace before constructor
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1421606103) — @PiotrZSL **[REGULAR]** — put this matcher in anonymous namespace

### Specify language-mode guard and traversal mode (TK_IgnoreUnlessSpelledInSource or TK_AsIs)
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1322715022) — @PiotrZSL **[REGULAR]** — specify supported language and traversal mode; TK_IgnoreUnlessSpelledInSource skips implicit code
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362340335) — @PiotrZSL **[REGULAR]** — specify TK_IgnoreUnlessSpelledInSource or TK_AsIs to avoid confusion
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1401845674) — @PiotrZSL **[REGULAR]** — use TK_IgnoreUnlessSpelledInSource instead of unless(isImplicit())
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1403983946) — @PiotrZSL **[REGULAR]** — check LangOpts; do not register matcher if inline variables not available
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#issuecomment-1817921684) — @PiotrZSL **[REGULAR]** — TK_IgnoreUnlessSpelledInSource should do the trick

### Null-check nodes/types and results of getAs*/getClass before dereferencing
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1322711952) — @PiotrZSL **[REGULAR]** — what if getAsCXXRecordDecl or getClass returns nullptr?
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1382031327) — @PiotrZSL **[REGULAR]** — verify Node is not null in matcher
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1382031732) — @PiotrZSL **[REGULAR]** — verify Type isn't null in both

### Use canonical types to see through typedefs
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1382033211) — @PiotrZSL **[REGULAR]** — consider CanonicalType to ignore typedefs

### Don't match the same thing twice; bind sub-matchers once and reuse
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1322708259) — @PiotrZSL **[REGULAR]** — avoid matching same thing twice
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1322767773) — @PiotrZSL **[REGULAR]** — bind Direct/IndirectMemberPointer and binaryOperator once
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1322709783) — @PiotrZSL **[REGULAR]** — use IgnoreImpCasts

### Prefer reusable custom AST matchers over nested loops/match functions
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#pullrequestreview-1671323544) — @PiotrZSL **[REGULAR]** — 3 nested for-loops/ifs need refactor
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#pullrequestreview-1682682401) — @PiotrZSL **[REGULAR]** — redesign hasHostileRAII; make generic, remove extra matchers
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355033243) — @PiotrZSL **[REGULAR]** — write custom matcher or split into functions
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362312268) — @PiotrZSL **[REGULAR]** — replace with declStmt(forEach(varDecl(isHostileRAII)))
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362315692) — @PiotrZSL **[REGULAR]** — more inner matchers cut AST matcher cost
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362324960) — @PiotrZSL **[REGULAR]** — matcher should be reusable; no match function needed
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362326121) — @PiotrZSL **[REGULAR]** — merge coawait/coyield matchers into one
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362791764) — @sam-mccall — quadratic walk per suspend point; matchers rarely efficient but no action

### Reuse existing utilities (LexerUtils) and avoid changing shared matchers
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1401844599) — @PiotrZSL **[REGULAR]** — there is findNextToken in LexerUtils
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1401853615) — @PiotrZSL **[REGULAR]** — don't change shared code; introduce local matcher isInlineSpecified
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1421606446) — @PiotrZSL **[REGULAR]** — SourceLocation has isValid; no std::optional
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1403980406) — @PiotrZSL **[REGULAR]** — remove isExpansionInSystemHeader, was optimization
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355036626) — @PiotrZSL **[REGULAR]** — reserve vector

### Be careful with lambdas/implicit definitions inside matched code
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1401846833) — @PiotrZSL **[REGULAR]** — lambdas: class definition can be inside lambda; exclude lambda invokers
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1401849248) — @PiotrZSL **[REGULAR]** — unsure about cxxConstructorDecl
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1401849918) — @PiotrZSL **[REGULAR]** — isStaticStorageClass isn't necessarily "static" in code

### Registration should handle node kind/macro semantic checks
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#issuecomment-1780474770) — @PiotrZSL **[REGULAR]** — use MacroExpands at macro usage rather than MacroDefined

## 6. Diagnostic message wording

### Release notes entry required
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4261478257) — @zeyi2 **[REGULAR]** — please add release notes entry

### Warning messages: apostrophes not backticks; no trailing period; say why
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3035904159) — @localspook **[REGULAR]** — messages use apostrophes, no period
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3024576582) — @localspook **[REGULAR]** — say 'constexpr' already implies 'const' in message or note
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3054399929) — @unterumarmung **[REGULAR]** — 'const' qualifier is redundant because 'constexpr' implies 'const'

### Diagnostics should be lowercase
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2777303379) — @vbvictor **[REGULAR]** — diagnostics lower-case

### Add notes telling the user what to do
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2777304995) — @vbvictor **[REGULAR]** — add notes like AssignmentInIfConditionCheck

### Diagnostic should point to new preferred scope
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3648566510) — @PiotrZSL **[REGULAR]** — diagnostic should also point to new preferred scope

### Diagnostic: lowercase, no "should", singular/plural
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347182766) — @vbvictor **[REGULAR]** — no capital letter; should unnecessary
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2364866519) — @5chmidti **[REGULAR]** — use "a structured binding" or plural

### Diagnostics wording: readable, quote the enum name
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2071812574) — @vbvictor **[REGULAR]** — "enum %0 is unscoped, use 'enum class' instead"

### Diagnostics: say whats wrong and why, how to fix; avoid implementation details
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706836650) — @PiotrZSL **[REGULAR]** — there is no public/private class; its inheritance

### Diagnostics: say whats wrong and how to fix; avoid implementation details
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1719038489) — @PiotrZSL **[REGULAR]** — nobody cares about internal weak_ptr; say what happens to user; lower caps; shorter

### Diagnostics: name the class in message with quotes; use %select; stream pointers
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1755131496) — @5chmidti **[REGULAR]** — name class instead of this; quote names with '
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1755132862) — @5chmidti **[REGULAR]** — same diagnostic comment
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1755139709) — @5chmidti **[REGULAR]** — use %select to merge both cases
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1757676320) — @5chmidti **[REGULAR]** — don't stream names; stream pointers to get quotes automatically
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1798345135) — @5chmidti **[REGULAR]** — shared part outside %select

### Diagnostics: use ';' not full stops between parts; improve wording
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1757659245) — @5chmidti **[REGULAR]** — two parts separated by ';' not '.'
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1757655707) — @5chmidti **[REGULAR]** — "on" -> "when using"
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1757675085) — @5chmidti **[REGULAR]** — wording of case can be improved
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1798345693) — @5chmidti **[REGULAR]** — missing .

### Diagnostics are normally not copy-pasted into docs
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1713472393) — @5chmidti **[REGULAR]** — diagnostics of check not normally copy-pasted to docs

### Diagnostic from a message should not exaggerate (crash vs exception)
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706839798) — @PiotrZSL **[REGULAR]** — won't crash, throws std::bad_weak_ptr

### Diagnostic: 'may' vs 'will'; accuracy about use-after-free
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1573844813) — @5chmidti **[REGULAR]** — use-after-free only if value is used; may or will?

### Diagnostic message: lowercase start, say what is wrong and how to fix
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1324204542) — @PiotrZSL **[REGULAR]** — start with small letter; "what's wrong, how should it be done"
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1324197431) — @PiotrZSL **[REGULAR]** — note: "potential member virtual function is declared here"
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#pullrequestreview-1624080780) — @PiotrZSL **[REGULAR]** — improve documentation and diagnostic message

### Diagnostic should name the suggested replacement and distance
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#pullrequestreview-1721916312) — @PiotrZSL **[REGULAR]** — warning should say which std::numbers constant and how far values are
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1382035635) — @PiotrZSL **[REGULAR]** — list all possible replacements

### Add notes for secondary locations and avoid duplicate diagnostics
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355041128) — @PiotrZSL **[REGULAR]** — add note where suspension point is
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355040112) — @PiotrZSL **[REGULAR]** — return to avoid 2 diags for same variable

## 7. Fix-it safety and correctness

### Fix-it: remove single token using token location; no need for manual range
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3035947058) — @localspook **[REGULAR]** — remove SourceLoc directly; << ConstRange unnecessary
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3054365893) — @unterumarmung **[REGULAR]** — pointer-aware name begin loc
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3025976803) — @localspook **[REGULAR]** — prefer shorter version

### Fix-its should be minimal token removal; preserve comments
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#issuecomment-3944128600) — @zwuis **[REGULAR]** — FixItHint::CreateRemoval on token; remove = and identifier; simplify
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2867966801) — @localspook **[REGULAR]** — removal token by token; comment shouldn't be deleted
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2867973218) — @localspook **[REGULAR]** — remove this exclusion; does check malfunction?

### Future improvement: using typename NS::Type
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2796537100) — @zwuis **[REGULAR]** — support using typename later

### Unify variable-modification detection in a helper
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3703160227) — @zeyi2 **[REGULAR]** — step 5 only UnaryOperator; step 9 only BinaryOperator; unify helper

### Tests must verify both declarations are removed by fix
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347190935) — @vbvictor **[REGULAR]** — does test fail if removal hint removed?
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2398227462) — @vbvictor **[REGULAR]** — use // REMOVE1 and CHECK-NEXT to check both lines deleted

### Don't create fix-its that break code in many places; fix all usages or drop fix
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2071811002) — @vbvictor **[REGULAR]** — should not create fix-its that break code in hundreds of places
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2073699395) — @vbvictor **[REGULAR]** — enum class values need ::; breaks almost every time
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2073705181) — @vbvictor **[REGULAR]** — if fix-its, convert all usages with A::
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2073310517) — @aaronpuchert — fix-its on notes may break code and need follow-up
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2077823565) — @aaronpuchert — notes' fix-its not applied automatically; drop or migrate uses

### Prefer surgical fixes (insert/replace small ranges) over large replacements; avoid overlapping fix ranges
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818111735) — @5chmidti **[REGULAR]** — be surgical: insert before LHS, replace operator with comma; no Lexer query; overlap
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818120727) — @5chmidti **[REGULAR]** — replacement includes explicit cast; could remove it
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825276420) — @5chmidti **[REGULAR]** — 3-range replacement approach for explicit casts
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825277906) — @5chmidti **[REGULAR]** — solution for explicit cast replacement
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1853113253) — @5chmidti **[REGULAR]** — no getSourceText needed; passes tests

### Fix output formatting: normal whitespace if straightforward, no need for pretty
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825268279) — @5chmidti **[REGULAR]** — pretty formatting not required, but use normal whitespace if easy

### Don't add parentheses fix doesn't produce
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1864993781) — @5chmidti **[REGULAR]** — remove outer parens; not added by check
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1851022150) — @5chmidti **[REGULAR]** — missing semicolon; outer parens not added by check

### When no fix possible say so explicitly
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1864993681) — @5chmidti **[REGULAR]** — expects the user to fix it manually

### Fix-its must preserve macros: replace only the specifier range
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1818098493) — @5chmidti **[REGULAR]** — base type from macro expanded; replace only 'public ' range
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1835344473) — @5chmidti **[REGULAR]** — macros similar to aliases; replacement works
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1835359629) — @5chmidti **[REGULAR]** — SourceRange vs CharSourceRange explained

### Do not offer a fix when it may change behavior transitively
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1818098838) — @5chmidti **[REGULAR]** — only emit fix for direct base; transitive may change behavior

### Handle existing explicit access specifier in fix
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706834722) — @PiotrZSL **[REGULAR]** — already explicit private => "private public" invalid

### Reduce overlapping fix-it ranges
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1818098493) — @5chmidti **[REGULAR]** — less potential overlapping fixit ranges

### Avoid fix-its that change semantics or shape of usage
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#issuecomment-1783398753) — @PiotrZSL **[REGULAR]** — no need to change sink(...) to sink(std::numbers::phi); just replace numbers

### Fix-it must add needed headers properly
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#pullrequestreview-1721916312) — @PiotrZSL **[REGULAR]** — works for M_PI macros and adds missing header

### Removing keywords can change performance/linkage; verify fix safety
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1421607202) — @PiotrZSL **[REGULAR]** — inline removal may change linkage/emission
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#pullrequestreview-1773901616) — @PiotrZSL **[REGULAR]** — removing inline may reduce performance

## 8. Macros, templates, system headers, implicit code

### Tests where const comes from a macro
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3024610648) — @localspook **[REGULAR]** — add tests where const comes from macro

### Handle macros by not firing/fixing when locations in macros
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2879796906) — @vbvictor **[REGULAR]** — isMacroID return

### Add tests for macro-related cases (typo Marco)
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2702220236) — @vbvictor **[REGULAR]** — typo Marco -> Macro
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2702226597) — @vbvictor **[REGULAR]** — add tests for macro
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2702241992) — @vbvictor **[REGULAR]** — more tests

### Add tests where templates and macros are involved
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818117367) — @5chmidti **[REGULAR]** — please add tests with templates and macros

### Add tests with macros involved
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1757673904) — @5chmidti **[REGULAR]** — add tests with macros
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1818098493) — @5chmidti **[REGULAR]** — add macro tests for base from macro

### Handle macros by matching macro usage, not definitions
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#issuecomment-1780474770) — @PiotrZSL **[REGULAR]** — flag usage of macros like M_PI via MacroExpands without checking value
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#pullrequestreview-1721916312) — @PiotrZSL **[REGULAR]** — works fine for M_PI macros and adds header

### Test functions in macros and inline keyword under macro
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1403983234) — @PiotrZSL **[REGULAR]** — add test where function is in macro and inline under macro

### Handle templates instantiations and implicit code
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355045728) — @PiotrZSL **[REGULAR]** — test mutex as template argument with instantiation
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1322715022) — @PiotrZSL **[REGULAR]** — IgnoreUnlessSpelledInSource may also skip template instances

## 9. Tests

### Tests: template instantiation duplicates, generic lambdas, consteval, macro STATIC
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4265908890) — @unterumarmung **[REGULAR]** — add tests: templated, generic, explicit template param, consteval, STATIC macro

### Tests: don't write obvious comments; avoid {{}} regexes unnecessarily
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3221062088) — @unterumarmung **[REGULAR]** — no such comments in tests unless non-obvious
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3221075875) — @unterumarmung **[REGULAR]** — not sure useful
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3225578969) — @zwuis **[REGULAR]** — no need for "A corner case is handled correctly"
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3269823028) — @unterumarmung **[REGULAR]** — why {{}} for attribute matching?
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3225528732) — @zwuis **[REGULAR]** — what is "C++23 (form 4)"?

### Tests: comments in different parts of declaration; multiple decls; qualifiers order
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#pullrequestreview-4078453883) — @unterumarmung **[REGULAR]** — add test cases with comments in different parts of declaration
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3544668350) — @vbvictor **[REGULAR]** — test constexpr int const p2 and const const
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036632768) — @vbvictor **[REGULAR]** — test auto string

### Tests: C23 tests
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3018628499) — @localspook **[REGULAR]** — add a couple of basic C23 tests

### Tests: use -std=c++11-or-later in RUN
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3018637945) — @localspook **[REGULAR]** — RUN with -std=c++11-or-later

### Tests: CHECK-MESSAGES-NOT is not recommended; lines without CHECK-MESSAGES imply no warning
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036136127) — @unterumarmung **[REGULAR]** — check negative cases with CHECK-MESSAGES-NOT
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036542089) — @vbvictor **[REGULAR]** — we usually don't; bloats tests; same style as clang expected-warning

### Tests: remove obvious comments; comment only non-obvious edge cases
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036631219) — @vbvictor **[REGULAR]** — remove redundant obvious comments; describe non-obvious edge cases
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036634279) — @vbvictor **[REGULAR]** — ditto comments
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036638292) — @vbvictor **[REGULAR]** — remove this everywhere
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036635812) — @vbvictor **[REGULAR]** — remove; obvious

### Test under multiple -std versions (Contributing.html#testing-checks)
- [PR #182061 (open)](https://github.com/llvm/llvm-project/pull/182061#discussion_r2904896314) — @zeyi2 **[REGULAR]** — test under various standards; see Contributing testing checks

### Tests must not #include headers outside the test folder
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2793490769) — @zwuis **[REGULAR]** — do not #include headers out of test folder

### Tests: exact column numbers, CHECK-MESSAGES-NOT, CHECK-FIXES only when code changes
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2779337690) — @vbvictor **[REGULAR]** — use exact column numbers
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2779338138) — @vbvictor **[REGULAR]** — negative cases: write nothing or CHECK-MESSAGES-NOT; CHECK-FIXES only when changing
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2912487907) — @vbvictor **[REGULAR]** — omit [check-name] after first usage

### Tests: RUN lines with check-suffixes for different standards
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2835988039) — @vbvictor **[REGULAR]** — check-suffixes=,CXX23
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2835988135) — @vbvictor **[REGULAR]** — check-suffixes=NS,NS-CXX23
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2869954577) — @localspook **[REGULAR]** — #endif comment suggestion

### Tests: cover enum/enum class/nested struct aliases
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2835993612) — @vbvictor **[REGULAR]** — add tests with enum/enum class and nested struct

### Tests must actually fail when the behavior is broken
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2867888893) — @localspook **[REGULAR]** — test would pass even if check failed; use attribute on alias

### Tests: transitive includes (header-insertion=Never)
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2912423469) — @vbvictor **[REGULAR]** — some must be obsolete; use header-insertion=Never
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2779279942) — @irishrover — TODO suggestion in tests
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2779280294) — @irishrover — TODO?

### Tests: switch, lambdas in conditions, cxx98 mode, overloaded operators
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2777304052) — @vbvictor **[REGULAR]** — tests with switch, lambda in conditions, cxx98-or-later
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2777299845) — @vbvictor **[REGULAR]** — overloaded operator tests
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2866320758) — @vbvictor **[REGULAR]** — RUN with -std=c++17-or-later
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2839518393) — @vbvictor **[REGULAR]** — should probably be it
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2776511843) — @EugeneZelenko **[REGULAR]** — suggestion removal

### Tests should use realistic code that uses variables; avoid numbering; use namespaces; avoid keyword identifiers
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2680053096) — @firewave **[REGULAR]** — no need to number test cases
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2680055776) — @firewave **[REGULAR]** — code should actually use variable; put in namespace
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2680056902) — @firewave **[REGULAR]** — add empty scope afterwards
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2680058818) — @firewave **[REGULAR]** — lambda in scope should be suggested to move
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2680063686) — @firewave **[REGULAR]** — test reusing variable in loop body
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2680064908) — @firewave **[REGULAR]** — complex is a keyword; use another name
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679505292) — @zeyi2 **[REGULAR]** — put CHECK-MESSAGES on new line
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3735420162) — @firewave **[REGULAR]** — tests only use literals; add func() test

### Tests: naming consistency and simplicity
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2609008791) — @jvoung — f3 renamed function_template_with_user
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2609010578) — @jvoung — simpler to use value()

### Tests when renaming: move relevant cases instead of duplicating tests
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2595920623) — @zeyi2 **[REGULAR]** — duplicating test unnecessary
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2597970578) — @vbvictor **[REGULAR]** — small test as alias sanity check
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2595572679) — @vbvictor **[REGULAR]** — obsolete lines; remove

### Merge test files with multiple RUN lines per standard (C++17 vs C++20)
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347185814) — @vbvictor **[REGULAR]** — merge test files; one RUN for c++17, one for c++20-or-later
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2398222506) — @vbvictor **[REGULAR]** — omit ALL suffix; check-suffix=,CPP20ORLATER
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347186173) — @vbvictor **[REGULAR]** — don't need {{^}} in CHECK-FIXES
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347188579) — @vbvictor **[REGULAR]** — forRangeNoWarnCases like stdTieNotWarnCases

### Tests: -std=c++11-or-later, forward declarations, enum struct, no CHECK-MESSAGES-NOT
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2071817847) — @vbvictor **[REGULAR]** — RUN: -std=c++11-or-later
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082037884) — @vbvictor **[REGULAR]** — add test with forward decl
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2127156766) — @carlosgalvezp **[REGULAR]** — add test with enum struct
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2127153856) — @carlosgalvezp **[REGULAR]** — we do not use CHECK-MESSAGES-NOT
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082052929) — @vbvictor **[REGULAR]** — remove [check-name] from check-messages
- [PR #142839 (merged)](https://github.com/llvm/llvm-project/pull/142839#discussion_r2159210598) — @5chmidti **[REGULAR]** — combine files with suffix

### Tests: realistic examples; standard types; fixes with explicit casts
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825287124) — @5chmidti **[REGULAR]** — example with int a, uint b simpler than uninitialized var
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1876523491) — @carlosgalvezp **[REGULAR]** — uint isn't standard C++; use unsigned int
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1865966304) — @HerrCai0907 **[REGULAR]** — add tests for char types
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1853113253) — @5chmidti **[REGULAR]** — also add explicit-cast test
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818117367) — @5chmidti **[REGULAR]** — templates and macros tests

### Tests: add struct, private, macro, typedef cases; cleanup unused classes
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706843803) — @PiotrZSL **[REGULAR]** — classes add nothing; remove
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1707247542) — @njames93 — new line missing

### Tests: clang-format is disabled for test files
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1707245542) — @njames93 — clang-format disabled for tests
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1707125636) — @EugeneZelenko **[REGULAR]** — reviewer asked to format with clang-format

### Add tests for each edge case reviewers raise
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355045728) — @PiotrZSL **[REGULAR]** — test mutex as template argument
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355056729) — @PiotrZSL **[REGULAR]** — test mutex ref/pointer
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355057549) — @PiotrZSL **[REGULAR]** — test function argument
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355059320) — @PiotrZSL **[REGULAR]** — test higher scope
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1405169985) — @PiotrZSL **[REGULAR]** — add both those as tests and we can see
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1403983234) — @PiotrZSL **[REGULAR]** — test macros

## 10. Documentation (.rst, examples, options docs, list.rst, alias docs, sphinx warnings)

### Docs: don't repeat first paragraph
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3221077545) — @unterumarmung **[REGULAR]** — already stated in first paragraph

### Docs: learn the language feature (cppreference lambda) before writing docs/check
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4263913446) — @zwuis **[REGULAR]** — read cppreference lambda page

### Docs: description of why bitwise ops on signed ints is bad
- [PR #190449 (merged)](https://github.com/llvm/llvm-project/pull/190449#discussion_r3035371958) — @zeyi2 **[REGULAR]** — add short description with examples
- [PR #190449 (merged)](https://github.com/llvm/llvm-project/pull/190449#discussion_r3035627190) — @EugeneZelenko **[REGULAR]** — option wording suggestion

### Docs: mention const redundant when constexpr; example clarity
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036636083) — @vbvictor **[REGULAR]** — add sentence const can be redundant when variable is constexpr
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3018651798) — @localspook **[REGULAR]** — show before/after example so {} init isn't thought significant
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3037340410) — @vbvictor **[REGULAR]** — only "// Finds:" part unneeded
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3018891606) — @EugeneZelenko **[REGULAR]** — title underline

### Docs: update language requirement line
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3018628499) — @localspook **[REGULAR]** — "Requires C++11 or above" must match

### Docs: Markdown format
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3651053098) — @EugeneZelenko **[REGULAR]** — convert to Markdown format

### Docs: sync first statement with release notes
- [PR #182061 (open)](https://github.com/llvm/llvm-project/pull/182061#discussion_r2823442723) — @EugeneZelenko **[REGULAR]** — synchronize with first statement in documentation
- [PR #182081 (open)](https://github.com/llvm/llvm-project/pull/182081#discussion_r2867706161) — @EugeneZelenko **[REGULAR]** — synchronize with first statement in documentation
- [PR #182081 (open)](https://github.com/llvm/llvm-project/pull/182081#discussion_r2834692257) — @EugeneZelenko **[REGULAR]** — wording; same in rest of docs and release notes
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2779381054) — @EugeneZelenko **[REGULAR]** — synchronize with first statement in docs

### Docs: 80-column fill and example alignment
- [PR #182061 (open)](https://github.com/llvm/llvm-project/pull/182061#discussion_r2834828918) — @EugeneZelenko **[REGULAR]** — fill 80 characters; same in rest of docs
- [PR #182061 (open)](https://github.com/llvm/llvm-project/pull/182061#discussion_r2823447304) — @EugeneZelenko **[REGULAR]** — comment alignment suggestion
- [PR #182081 (open)](https://github.com/llvm/llvm-project/pull/182081#discussion_r2825062031) — @EugeneZelenko **[REGULAR]** — fill 80 characters

### Docs: add more description, remove leading + in lines
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2793060640) — @zeyi2 **[REGULAR]** — remove + at beginning of lines; more description

### Docs: title underline length
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2794382855) — @localspook **[REGULAR]** — underline same length

### Docs: use familiar examples like std::string rather than internal names
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2869909042) — @localspook **[REGULAR]** — use std::string example instead of CommentToken

### Docs examples: split into warning and non-warning snippets; simplify comments
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2777640870) — @EugeneZelenko **[REGULAR]** — split snippet to reduce warning/no warning comments
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#issuecomment-4170491956) — @EugeneZelenko **[REGULAR]** — example should be split into two parts, comments simpler
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-3869309368) — @EugeneZelenko **[REGULAR]** — fix two documentation comments before merge
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-4050800402) — @EugeneZelenko **[REGULAR]** — documentation OK

### Docs terminology: conditional operator is name of ?:
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2778684547) — @zwuis **[REGULAR]** — conditional operator is another name of ? :
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2776511443) — @EugeneZelenko **[REGULAR]** — ternary?

### Docs wording
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r2866407577) — @EugeneZelenko **[REGULAR]** — rewording suggestion
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#discussion_r3023151950) — @EugeneZelenko **[REGULAR]** — The check emits a warning in the following cases

### Docs: sync first statement; references to coding standards at end
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679753183) — @EugeneZelenko **[REGULAR]** — sync with release notes; references at end

### Docs: describe limitations accurately
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2691662656) — @EugeneZelenko **[REGULAR]** — wording: cannot currently detect
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2691664637) — @EugeneZelenko **[REGULAR]** — accumulator pattern wording

### Docs: title underline lengths
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679503384) — @zeyi2 **[REGULAR]** — underline length
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679504090) — @zeyi2 **[REGULAR]** — underline length

### Use correct domain terminology (StatusOr not nullopt)
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2608997706) — @jvoung — is nullopt right term for StatusOr?
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2608974663) — @jvoung — list sorted?

### Docs examples must be correct and consistent
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2609000872) — @jvoung — get.get() -> foo.get()

### Docs should explain why the flagged construct is bad
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2595577974) — @vbvictor **[REGULAR]** — add description why anon namespaces are bad
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2596827251) — @zeyi2 **[REGULAR]** — add description of why C-style cast is bad
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2604355922) — @vbvictor **[REGULAR]** — "Finds anonymous namespaces in headers. ... can lead to"

### Docs should have a first line summary
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2602100364) — @vbvictor **[REGULAR]** — forgot initial line "Finds usages of C-style casts."

### Docs: put the check description before comparison with compiler warning
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2601946820) — @localspook **[REGULAR]** — swap paragraphs; intro first, then relation to -Wold-style-cast
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2599103438) — @EugeneZelenko **[REGULAR]** — similar to -Wold-style-cast but suggests automated fixes
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2599102774) — @EugeneZelenko **[REGULAR]** — generated by -Wold-style-cast

### Docs: manual formatting needed (doc8 not yet in CI); 80 chars
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2598296212) — @zeyi2 **[REGULAR]** — doc8 coming; manual formatting for now
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#discussion_r2596825805) — @zeyi2 **[REGULAR]** — maintain 80 chars

### Docs: broken link/reference target in release notes
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2595911859) — @zeyi2 **[REGULAR]** — link target missing in release note

### Release notes: renamed entries must link to old doc
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2595911859) — @zeyi2 **[REGULAR]** — Renamed :doc:`google-build-namespaces <...>`

### Default behavior description goes above Options section, not inside option docs
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2446441146) — @EugeneZelenko **[REGULAR]** — move default behavior statements above Options section
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2452184467) — @EugeneZelenko **[REGULAR]** — list of functions checked by default stays in description; extra funcs in options
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2452296680) — @EugeneZelenko **[REGULAR]** — list of default functions in docs, not options section
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2452283943) — @vbvictor **[REGULAR]** — do we need to document before options

### Docs: title underline length; double backticks
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2406947323) — @EugeneZelenko **[REGULAR]** — same length as check name
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2406950616) — @EugeneZelenko **[REGULAR]** — memset, std::memset in double backticks
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2406952564) — @EugeneZelenko **[REGULAR]** — ditto
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2406954353) — @EugeneZelenko **[REGULAR]** — ditto

### Docs: sync first sentence with release notes; 80 col; double-ticks
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347181835) — @vbvictor **[REGULAR]** — same as ReleaseNotes
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347184526) — @vbvictor **[REGULAR]** — 80-character limit everywhere in docs
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347184676) — @vbvictor **[REGULAR]** — language constructs in double-ticks
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2352734858) — @EugeneZelenko **[REGULAR]** — use as much of 80 chars as possible
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2702493300) — @EugeneZelenko **[REGULAR]** — other wording for "check doesn't check"

### Docs: sync first sentence across docs, release notes, class comment
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2071831327) — @vbvictor **[REGULAR]** — first statement same as ReleaseNotes
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2094133229) — @vbvictor **[REGULAR]** — make sentence same as .rst
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2125942900) — @vbvictor **[REGULAR]** — sync with docs and ReleaseNotes
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2125944441) — @vbvictor **[REGULAR]** — only release note sentence needed here
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082031599) — @vbvictor **[REGULAR]** — use cppreference "unscoped"; declarations not definitions; no "could use"

### Docs: C++ Core Guidelines checks: link style and placement
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2072421053) — @vbvictor **[REGULAR]** — "This check implements Enum.3 ..." wording like other guideline checks
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2072406566) — @EugeneZelenko **[REGULAR]** — references at end of docs
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2126573025) — @EugeneZelenko **[REGULAR]** — should be at end
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2126591054) — @vbvictor **[REGULAR]** — most cppcoreguidelines checks put it at beginning
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2126614940) — @vbvictor **[REGULAR]** — prefers up front
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2126619271) — @EugeneZelenko **[REGULAR]** — make link location consistent

### list.rst entries and title underlines
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082062259) — @vbvictor **[REGULAR]** — doc list entry format
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082104554) — @vbvictor **[REGULAR]** — title underline length
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082086122) — @vbvictor **[REGULAR]** — alphabetical by check name
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082341611) — @EugeneZelenko **[REGULAR]** — should be after bugprone-unintended-char-ostream-output

### Docs: 80 columns
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082032844) — @vbvictor **[REGULAR]** — no more than 80 chars
- [PR #142839 (merged)](https://github.com/llvm/llvm-project/pull/142839#discussion_r2159187361) — @5chmidti **[REGULAR]** — nit on docs formatting for static specifier
- [PR #142839 (merged)](https://github.com/llvm/llvm-project/pull/142839#discussion_r2172097828) — @EugeneZelenko **[REGULAR]** — add newline

### Docs: note boundary safety
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#pullrequestreview-3835478110) — @zeyi2 **[REGULAR]** — notes about boundary safety in docs

### Docs: sync first sentence, class comment, release notes; mention standard dependency
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818114764) — @5chmidti **[REGULAR]** — sync release note, first doc sentence, class description; one sentence
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1810830334) — @EugeneZelenko **[REGULAR]** — synchronize with Release Notes
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1853113879) — @5chmidti **[REGULAR]** — same as release note sentence
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1825285757) — @5chmidti **[REGULAR]** — mirror modernize description; delete "The check assumes" sentence

### Docs: double backticks, list functions, formatting
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1810826515) — @EugeneZelenko **[REGULAR]** — list std::cmp_ functions
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1815166287) — @EugeneZelenko **[REGULAR]** — enclose function names in double backticks
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1810825195) — @EugeneZelenko **[REGULAR]** — same length as closing comment line
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1810832659) — @EugeneZelenko **[REGULAR]** — fits in single line
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1810827920) — @EugeneZelenko **[REGULAR]** — ditto
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1848567019) — @EugeneZelenko **[REGULAR]** — excessive new line

### Docs first sentence: be accurate about what is detected ("Checks that" vs "Detects if")
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1818099355) — @5chmidti **[REGULAR]** — "Detects if" implies bad case; use "Checks that"
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1819782394) — @5chmidti **[REGULAR]** — negate first half; detect classes that do not publically inherit
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1798346356) — @5chmidti **[REGULAR]** — sync with header description and documentation
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1757661467) — @5chmidti **[REGULAR]** — "Checks if a class or struct"
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1787090384) — @EugeneZelenko **[REGULAR]** — continuation of previous statement, "check checks" bad
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1798586383) — @EugeneZelenko **[REGULAR]** — sync with Release Notes
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1706838414) — @PiotrZSL **[REGULAR]** — "Check if class publicly derive..."; wrap 80

### Docs formatting: 80 cols, double backticks, name underline length
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1707106534) — @EugeneZelenko **[REGULAR]** — 80 characters limit
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1707110341) — @EugeneZelenko **[REGULAR]** — 80 chars; double backticks
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1707111208) — @EugeneZelenko **[REGULAR]** — 80 chars
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1713465273) — @5chmidti **[REGULAR]** — wrap on 80 columns
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1713823200) — @EugeneZelenko **[REGULAR]** — underline same length as check name
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1757650984) — @5chmidti **[REGULAR]** — (see coding std)

### Docs: do not repeat info in list of checks
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1709590689) — @EugeneZelenko **[REGULAR]** — last statement not needed; info in list of checks

### Docs: use correct terms
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1787091055) — @EugeneZelenko **[REGULAR]** — libstdc++?
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1798346865) — @5chmidti **[REGULAR]** — do you mean libstdc++?
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1755157794) — @5chmidti **[REGULAR]** — missing leading backtick
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1757661467) — @5chmidti **[REGULAR]** — nit wording

### Docs wording: avoid "Detects statements"; consistent const vs constant
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1573849186) — @5chmidti **[REGULAR]** — "return statements"; avoid might potential; 116 const vs 91 constants in docs
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1573685301) — @SimplyDanny **[REGULAR]** — const vs constant; be consistent with project text
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1573298954) — @SimplyDanny **[REGULAR]** — suggested wording
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1573300501) — @SimplyDanny **[REGULAR]** — suggested explanation about xvalues
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1573301322) — @EugeneZelenko **[REGULAR]** — const reference parameter wording

### First paragraph of docs, release notes and class comment must match
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1573763042) — @EugeneZelenko **[REGULAR]** — synchronize with first statement in documentation
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1322716285) — @PiotrZSL **[REGULAR]** — sync with release notes and documentation
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355020664) — @PiotrZSL **[REGULAR]** — first paragraph same as release notes and .h class description
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362338412) — @PiotrZSL **[REGULAR]** — sync with release notes and documentation
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1402301935) — @EugeneZelenko **[REGULAR]** — synchronize with Release Notes
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1403831692) — @EugeneZelenko **[REGULAR]** — synchronize with Release Notes
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1405147438) — @EugeneZelenko **[REGULAR]** — make first statement in doc and release note same
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1328041621) — @EugeneZelenko **[REGULAR]** — synchronize first statement with Release Notes

### Explain why the pattern is bad and how to fix it in the docs
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1324219242) — @PiotrZSL **[REGULAR]** — docs miss why comparison is bad; vtable offsets explanation suggested
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1324221581) — @PiotrZSL **[REGULAR]** — add nullptr as solution entry
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1402168734) — @bjosv — clarify in example that constexpr functions are implicitly inline

### Docs wording: avoid "This check"/"The check", use double backticks for code
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1324506599) — @PiotrZSL **[REGULAR]** — avoid "This check"; write "Provide warnings on..."
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1324505710) — @PiotrZSL **[REGULAR]** — nullptr -> ``nullptr``
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1324637256) — @PiotrZSL **[REGULAR]** — maybe "Does not"
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362334586) — @PiotrZSL **[REGULAR]** — avoid "The check"
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362333869) — @PiotrZSL **[REGULAR]** — first sentence should start with "Detects when ..."
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355125934) — @EugeneZelenko **[REGULAR]** — double backticks for language constructs
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1402304120) — @EugeneZelenko **[REGULAR]** — double backticks for language constructs
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1328041287) — @EugeneZelenko **[REGULAR]** — double backticks for `numbers`
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1416090955) — @EugeneZelenko **[REGULAR]** — enclose each constant in double backticks
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1328041626) — @EugeneZelenko **[REGULAR]** — `fix-it` spelling
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1416089965) — @EugeneZelenko **[REGULAR]** — `C++20` spelling
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1416136687) — @EugeneZelenko **[REGULAR]** — uppercase C in C++ per cppreference
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1414910926) — @PiotrZSL **[REGULAR]** — true -> `true`
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1401850640) — @PiotrZSL **[REGULAR]** — start description with small letter

### Docs: do not add fix-it badges for "No"/"Yes" incorrectly
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355050336) — @PiotrZSL **[REGULAR]** — check has no auto-fixes; remove "Yes"
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362568437) — @PiotrZSL **[REGULAR]** — remove "No"; checks without fixes put nothing

### Docs: RST formatting (line width, dash length, wrapping)
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355048247) — @PiotrZSL **[REGULAR]** — do not wrap line on "Do"
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362564784) — @PiotrZSL **[REGULAR]** — wrap by 80 columns
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362565575) — @PiotrZSL **[REGULAR]** — wrap by 80 columns
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355115193) — @EugeneZelenko **[REGULAR]** — title underline same length
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355122615) — @EugeneZelenko **[REGULAR]** — add one more dash
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1328041075) — @EugeneZelenko **[REGULAR]** — make same length as similar line
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1328126846) — @EugeneZelenko **[REGULAR]** — follow 80 character limit
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1416091548) — @EugeneZelenko **[REGULAR]** — follow 80 character limit
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#discussion_r1414910835) — @PiotrZSL **[REGULAR]** — continue on previous line

## 11. Release notes

### Release notes entry
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4261478257) — @zeyi2 **[REGULAR]** — add release notes entry

### Release notes wording must match docs
- [PR #182081 (open)](https://github.com/llvm/llvm-project/pull/182081#discussion_r2834692257) — @EugeneZelenko **[REGULAR]** — same in Release Notes

### Release notes alphabetical order, rationale
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#discussion_r2604362994) — @vbvictor **[REGULAR]** — 5-10 checks and 20-40 fixes per release; alphabetical order easier to read

### Release note required before approval
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#pullrequestreview-2548678104) — @HerrCai0907 **[REGULAR]** — LGTM, please update release note

### Release notes alphabetical order
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1810829010) — @EugeneZelenko **[REGULAR]** — keep alphabetical order by check name

### Release notes: alphabetical order, sync, resolve conflicts
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1816819932) — @EugeneZelenko **[REGULAR]** — keep alphabetical order by check name
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#pullrequestreview-2400263074) — @5chmidti **[REGULAR]** — conflict on release notes must be resolved before merge

### Release notes entries: alphabetical order, sync text
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355125161) — @EugeneZelenko **[REGULAR]** — keep alphabetical order by check name in section
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1402295899) — @EugeneZelenko **[REGULAR]** — sync with release notes

## 12. LLVM coding standards, clang-format, comments, naming, auto, includes

### Add license header; newline at EOF
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3217016154) — @zeyi2 **[REGULAR]** — add license comments
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3219155079) — @zwuis **[REGULAR]** — newline at EOF

### Run clang-format and clang-tidy on changed sources before updating the patch
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4265908890) — @unterumarmung **[REGULAR]** — run clang-format and clang-tidy on changed sources

### 2-space indent for code in docs
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3564266894) — @vbvictor **[REGULAR]** — use 2-space indent for code

### Header comment style deprecated; use new style
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2793082998) — @zeyi2 **[REGULAR]** — style deprecated; use new line

### Include order per LLVM style
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2793467139) — @zwuis **[REGULAR]** — wrong include order; CodingStandards include style

### Single using namespace clang::ast_matchers; no excessive blank lines
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2794377304) — @localspook **[REGULAR]** — one using namespace
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#discussion_r2794381174) — @localspook **[REGULAR]** — excessive spacing between declarations

### Language mode: LangOpts.CPlusPlus11 is known; no extra comment
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2835994440) — @vbvictor **[REGULAR]** — no need to specify in comment

### Naming consistency for bool flags (HasComment)
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#discussion_r2835995700) — @vbvictor **[REGULAR]** — HasComment like HasQualifier

### Remove unnecessary comments like // early exit
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3647831611) — @zwuis **[REGULAR]** — remove unnecessary comment `// early exit`

### Use const auto * / avoid auto
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679747927) — @EugeneZelenko **[REGULAR]** — const auto *
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2679749355) — @EugeneZelenko **[REGULAR]** — auto not used unless type explicit

### Class comment wording consistency
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#discussion_r2724768097) — @EugeneZelenko **[REGULAR]** — comment wording suggestion

### Newline at EOF (POSIX)
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#discussion_r2597571326) — @zeyi2 **[REGULAR]** — newline at EOF per POSIX

### New line at EOF
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#discussion_r2434541421) — @zwuis **[REGULAR]** — add newline at EOF

### Use the new header comment style
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347300103) — @EugeneZelenko **[REGULAR]** — new header style
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347300249) — @EugeneZelenko **[REGULAR]** — new header style
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2369440122) — @localspook **[REGULAR]** — new doc link style in header comment

### const-qualify locals; naming iterators It
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347301260) — @EugeneZelenko **[REGULAR]** — const DynTypedNodeList
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347302795) — @EugeneZelenko **[REGULAR]** — const optional
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347302871) — @EugeneZelenko **[REGULAR]** — const optional
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2347302949) — @EugeneZelenko **[REGULAR]** — const optional
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366221219) — @vbvictor **[REGULAR]** — auto for iterators OK; name It
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366221615) — @vbvictor **[REGULAR]** — const auto *It
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366203836) — @vbvictor **[REGULAR]** — use real type name instead of auto
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366203902) — @vbvictor **[REGULAR]** — real type
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366204069) — @vbvictor **[REGULAR]** — real type

### Remove stray review comments/redundant trailing return types
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366355781) — @vbvictor **[REGULAR]** — remove my comments left for discussion
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2643443610) — @zwuis **[REGULAR]** — trailing return types can be removed
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366200449) — @vbvictor **[REGULAR]** — place outside of the loop
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2643417439) — @zwuis **[REGULAR]** — suggested code
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2352881920) — @vbvictor **[REGULAR]** — member function with 5 args fine
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366355349) — @vbvictor **[REGULAR]** — general Stmt; leave as VarDecl-specific

### Remove unrelated changes in the PR (whitespace) or combine them
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082344625) — @vbvictor **[REGULAR]** — unrelated change? undo it

### Use current file header comment style (===----===//)
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r2822384620) — @zeyi2 **[REGULAR]** — old style deprecated; use plain line
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r2822385776) — @zeyi2 **[REGULAR]** — same here

### Early return for readability; naming IsFullCopy
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r1913894547) — @5chmidti **[REGULAR]** — invert condition and return early
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r1913894718) — @5chmidti **[REGULAR]** — nit: IsFullCopy

### Clean code in suggested change
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#discussion_r1949363989) — @EugeneZelenko **[REGULAR]** — const SourceRange

### Don't use auto unless type explicit; const; remove braces for single statements
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1810822525) — @EugeneZelenko **[REGULAR]** — no auto
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1815164306) — @EugeneZelenko **[REGULAR]** — no auto
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1810821267) — @EugeneZelenko **[REGULAR]** — const?
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818107007) — @5chmidti **[REGULAR]** — LLVM avoids braces for single statements

### Naming: LHS vs Lhs; Code vs code
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1814715683) — @HerrCai0907 **[REGULAR]** — LHS more used in LLVM than Lhs
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1818109439) — @5chmidti **[REGULAR]** — code -> Code

### Formatting nits: default case last, blank lines, braces
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1822730531) — @EugeneZelenko **[REGULAR]** — default should be separate statement at the end
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1822731201) — @EugeneZelenko **[REGULAR]** — separate with newline
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#discussion_r1810820514) — @EugeneZelenko **[REGULAR]** — return {};

### Don't use auto unless type explicit; const-correctness via misc-const-correctness
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1707108430) — @EugeneZelenko **[REGULAR]** — no auto unless type explicit
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1770646557) — @EugeneZelenko **[REGULAR]** — auto should not be used
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1709582345) — @EugeneZelenko **[REGULAR]** — run misc-const-correctness to find other variables to be const

### LLVM naming: CamelCase variables, no braces for single statement, sort includes
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1757650415) — @5chmidti **[REGULAR]** — variables CamelCase; IsBaseStdEnableSharedFromThis
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1757650984) — @5chmidti **[REGULAR]** — single statement control flow no braces
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1713463112) — @5chmidti **[REGULAR]** — sort include correctly

### Formatting nits: newlines, indentation, merge lines
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1707115418) — @EugeneZelenko **[REGULAR]** — reduce indentation
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1707115975) — @EugeneZelenko **[REGULAR]** — separate with newlines
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1709579926) — @EugeneZelenko **[REGULAR]** — merge to previous line
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1709589031) — @EugeneZelenko **[REGULAR]** — separate with newline
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1709592243) — @EugeneZelenko **[REGULAR]** — excessive newline
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1713473071) — @5chmidti **[REGULAR]** — missing newline
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#discussion_r1900418407) — @PiotrZSL **[REGULAR]** — line not needed

### Doc/comment suggestion applied across class, release notes, docs
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1575664730) — @SimplyDanny **[REGULAR]** — suggestion header comment
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1575665186) — @SimplyDanny **[REGULAR]** — suggestion release notes
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1575665719) — @SimplyDanny **[REGULAR]** — suggestion docs

### Anonymous namespace / static helpers placement
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1322696718) — @PiotrZSL **[REGULAR]** — ODR avoidance

### Use const auto * when type is explicit in same statement
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1325351955) — @EugeneZelenko **[REGULAR]** — const auto * could be used; type explicit
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1355120474) — @EugeneZelenko **[REGULAR]** — const VarDecl *?
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1402295899) — @EugeneZelenko **[REGULAR]** — don't use auto unless type explicit

### No else after return; const -> constexpr
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1322710629) — @PiotrZSL **[REGULAR]** — no need for else, just return
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1324208363) — @PiotrZSL **[REGULAR]** — const -> constexpr

### Remove excess newlines and merge lines; run clang-format
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1325352209) — @EugeneZelenko **[REGULAR]** — merge with previous line
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#discussion_r1325352567) — @EugeneZelenko **[REGULAR]** — excessive newline
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#issuecomment-1766926721) — @PiotrZSL **[REGULAR]** — run git-clang-format on code
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1402163524) — @bjosv — file header comment dashes to satisfy formatter
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#discussion_r1402306901) — @EugeneZelenko **[REGULAR]** — not needed

### Comments for local matchers explaining contract
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#discussion_r1362777758) — @sam-mccall — comment what matcher does; "before" non-obvious

## 13. PR hygiene (scope, title/description format, one check per PR, rebase, unrelated changes, responsiveness, AI-use disclosure, author understanding of own code)

### Respond to reviewers; wait for guidance on categorization before more work
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#issuecomment-4429397882) — @iamaayushrivastava — author: made changes, please review
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#issuecomment-4487270068) — @iamaayushrivastava — author pings five reviewers

### Merge after ~2 weeks without objections for rename PRs
- [PR #190449 (merged)](https://github.com/llvm/llvm-project/pull/190449#issuecomment-4249000049) — @zeyi2 **[REGULAR]** — nearly two weeks since last review; merging; revert if broke
- [PR #190449 (merged)](https://github.com/llvm/llvm-project/pull/190449#pullrequestreview-4059156916) — @zeyi2 **[REGULAR]** — LGTM but wait for other reviewers; overlooked tests

### Author should understand own code and the language feature
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4263913446) — @zwuis **[REGULAR]** — read cppreference for lambda
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3229262781) — @unterumarmung **[REGULAR]** — due diligence; test combos
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3225555857) — @zwuis **[REGULAR]** — please read cppreference again

### Reviewer bandwidth: ping once a week
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#issuecomment-4904600269) — @vbvictor **[REGULAR]** — reviewer lost among dozens of PRs per week; ping weekly
- [PR #189733 (open)](https://github.com/llvm/llvm-project/pull/189733#discussion_r3036542089) — @vbvictor **[REGULAR]** — rationale requested for non-standard test style

### Format code with clang-format before pushing (bot flags formatting)
- [PR #194622 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/194622#issuecomment-4335726324) — @github-actions[bot] — bot: run git-clang-format --diff

### Author fixes lint failures promptly; respond to reviewers
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#issuecomment-3883779566) — @victorvianna — author: fix lint failures, new patchset coming
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#issuecomment-3884464051) — @victorvianna — author: done

### Keep PR focused: solid foundation, defer extensions
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#pullrequestreview-3873475501) — @localspook **[REGULAR]** — solid foundation; nitpicks not worth holding up

### Approvals with nits
- [PR #180404 (merged)](https://github.com/llvm/llvm-project/pull/180404#pullrequestreview-3923159978) — @vbvictor **[REGULAR]** — LGTM couple of nits

### Pinging reviewer who requested changes blocks merge until resolved
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#issuecomment-4168620053) — @zeyi2 **[REGULAR]** — ping reviewer who requested changes; blocks merging

### Approval after open comments are addressed
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-3870089104) — @zeyi2 **[REGULAR]** — LGTM after addressing open comments
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#pullrequestreview-3823571668) — @zwuis **[REGULAR]** — LGTM if other reviewers happy

### Post-merge buildbot failures
- [PR #180219 (merged)](https://github.com/llvm/llvm-project/pull/180219#issuecomment-4229415659) — @llvm-ci — buildbot failure
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#issuecomment-3828680271) — @llvm-ci — buildbot failure after merge
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#issuecomment-2983838130) — @llvm-ci — buildbot failure
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#issuecomment-2537449838) — @llvm-ci — buildbot failure after merge

### Edit PR title/description in the GitHub UI instead of force-pushing; squash takes message from there
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3748779347) — @NagyDonat **[REGULAR]** — title/description editable on GitHub; squash commit uses it

### Resolve conflicts so CI runs
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3766562079) — @zeyi2 **[REGULAR]** — resolve conflicts for CI
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3703160227) — @zeyi2 **[REGULAR]** — resolve conflicts for CI to run

### Keep PR simple: very basic functionality first, follow-ups later
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3736705277) — @firewave **[REGULAR]** — basic functionality as start; enhancements in follow-ups

### Reviewer burden on large complicated implementations
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3648566510) — @PiotrZSL **[REGULAR]** — current code looks too complicated

### Approval w/ nits from non-regular domain expert
- [PR #171188 (merged)](https://github.com/llvm/llvm-project/pull/171188#pullrequestreview-3565435298) — @jvoung — mostly nits, nice work

### Respond to reviews; abandoned PRs get pinged
- [PR #170986 (open)](https://github.com/llvm/llvm-project/pull/170986#issuecomment-3664441575) — @zeyi2 **[REGULAR]** — are you still working on this?

### Pre-merge: wait for other reviewers
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#pullrequestreview-3551922736) — @zeyi2 **[REGULAR]** — LGTM; wait for other reviewers
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#pullrequestreview-3556672269) — @zeyi2 **[REGULAR]** — will help merge later

### Don't merge too soon: premature merge broke CI; follow-up PRs needed
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#issuecomment-3631590955) — @zeyi2 **[REGULAR]** — merged too soon; follow-up PR #171413
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#issuecomment-3631905224) — @vbvictor **[REGULAR]** — follow-up PR for link failures
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#issuecomment-3642094368) — @vbvictor **[REGULAR]** — why not caught in precommit CI? static vs dynamic libs linking
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#issuecomment-3631767202) — @llvm-ci — buildbot failure after merge
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#issuecomment-3631809933) — @llvm-ci — buildbot failure build-unified-tree
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#issuecomment-3639143362) — @llvm-ci — buildbot failure
- [PR #171058 (merged)](https://github.com/llvm/llvm-project/pull/171058#issuecomment-3641706284) — @localspook **[REGULAR]** — CI Linux vs local Windows toolchain difference

### Update PR title and description when check is renamed/moved
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#issuecomment-3424229454) — @zwuis **[REGULAR]** — LGTM if PR title and description updated

### Rebase so CI jobs (clang-tidy/clang-format) pass before landing
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#issuecomment-3453193754) — @vbvictor **[REGULAR]** — rebase on latest main so jobs pass

### Make the commit author email public (DeveloperPolicy email addresses)
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#issuecomment-3478381988) — @vbvictor **[REGULAR]** — make email public per DeveloperPolicy

### Approval with open comment
- [PR #162039 (merged)](https://github.com/llvm/llvm-project/pull/162039#pullrequestreview-3371295095) — @vbvictor **[REGULAR]** — LGTM minus open comment

### Review for large PRs: tests/docs first; wait for other reviewers
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#pullrequestreview-3221896359) — @vbvictor **[REGULAR]** — looked only at tests/docs
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#pullrequestreview-3665291136) — @zwuis **[REGULAR]** — LGTM but wait for other reviewers
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#pullrequestreview-3675322477) — @vbvictor **[REGULAR]** — looks good, typo, more tests
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#issuecomment-3772981519) — @vbvictor **[REGULAR]** — wait for others; merge in 1-2 weeks

### Keep PR small: defer extensions (N-types) to follow-ups
- [PR #158462 (merged)](https://github.com/llvm/llvm-project/pull/158462#discussion_r2366170309) — @vbvictor **[REGULAR]** — PR quite big already

### Remove unrelated changes in the PR (whitespace) or combine them
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082373616) — @EugeneZelenko **[REGULAR]** — trailing whitespace fix doesn't need dedicated commit
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#discussion_r2082380733) — @vbvictor **[REGULAR]** — can go with reordering; dedicated commit too big hassle

### Rebase on fresh main; resolve conflicts and conversations
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#issuecomment-2852272667) — @vbvictor **[REGULAR]** — branch way behind main; ReleaseNotes from released 20; rebase
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#issuecomment-2940924554) — @carlosgalvezp **[REGULAR]** — rebase conflicts; mark conversations resolved

### Wait for maintainer approval; ping once every 1-2 weeks
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#issuecomment-2888428480) — @vbvictor **[REGULAR]** — wait for maintainer approval; ping 1-2 weeks; no rush before release
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#pullrequestreview-2895694057) — @vbvictor **[REGULAR]** — ping other reviewers; land in 1-2 weeks
- [PR #138282 (merged)](https://github.com/llvm/llvm-project/pull/138282#pullrequestreview-2930151576) — @carlosgalvezp **[REGULAR]** — wait couple days for other reviewers

### Review comments by various reviewers on open PR: wait for multiple opinions
- [PR #120055 (open)](https://github.com/llvm/llvm-project/pull/120055#discussion_r2836102964) — @zeyi2 **[REGULAR]** — would like to hear other reviewers

### Resolve fixed review comments
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#issuecomment-2435471452) — @EugeneZelenko **[REGULAR]** — don't forget to resolve fixed comments

### Meaningful commit messages instead of fixup!; GitHub squashes for you
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#issuecomment-2511719787) — @carlosgalvezp **[REGULAR]** — fixup! in commit messages distracting
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#issuecomment-2536505034) — @HerrCai0907 **[REGULAR]** — GitHub will squash; don't squash manually in further PRs
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#issuecomment-2530645698) — @HerrCai0907 **[REGULAR]** — LGTM how a patch is accepted; ask to merge on your behalf

### Ask for merge help and show patience
- [PR #113144 (merged)](https://github.com/llvm/llvm-project/pull/113144#pullrequestreview-2472876868) — @HerrCai0907 **[REGULAR]** — thanks for patience; LGTM with nits

### Resolve fixed review comments and rebase on current main before merge
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#issuecomment-2435491433) — @EugeneZelenko **[REGULAR]** — resolve all fixed comments; rebase from main
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#issuecomment-2436758020) — @EugeneZelenko **[REGULAR]** — sure you rebased, not merged main?
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#issuecomment-2436770749) — @EugeneZelenko **[REGULAR]** — commits from August; git fetch --prune; force push after rebase
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#issuecomment-2436797336) — @EugeneZelenko **[REGULAR]** — branch still outdated main
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#issuecomment-2498216558) — @EugeneZelenko **[REGULAR]** — rebase again before merge, let others see changes
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#pullrequestreview-2400263074) — @5chmidti **[REGULAR]** — outdated PRs should, conflicting PRs must be updated; merge or rebase

### Branch update strategy: PR is squashed on merge; incremental commits OK
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#pullrequestreview-2397551421) — @5chmidti **[REGULAR]** — squashed anyway; incremental commits show progress; merge vs rebase

### Ask for second approval / wait before merging
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#pullrequestreview-2364922488) — @5chmidti **[REGULAR]** — would like second approval
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#issuecomment-2498045497) — @5chmidti **[REGULAR]** — merge tomorrow unless someone wants to review

### Post-merge buildbot failures need follow-up
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#issuecomment-2585759934) — @llvm-ci — buildbot failure on windows msvc after merge

### Reviewers expect responsiveness; reviews can be slow
- [PR #102299 (merged)](https://github.com/llvm/llvm-project/pull/102299#pullrequestreview-2364922488) — @5chmidti **[REGULAR]** — sorry for delay

### Separate unrelated changes in distinct PRs
- [PR #89497 (merged)](https://github.com/llvm/llvm-project/pull/89497#discussion_r1573301812) — @SimplyDanny **[REGULAR]** — this should be separate changes

### Squash commits and set correct commit author email before merge
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#pullrequestreview-1764010277) — @PiotrZSL **[REGULAR]** — fix GitHub email settings, squash into one commit with correct author

### Use "Start review" to batch comments (reviewer etiquette discussion)
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#issuecomment-1822529415) — @philnik777 — use Start review button to avoid email spam
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#issuecomment-1822546864) — @PiotrZSL **[REGULAR]** — response: unsubscribe if disliked
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#issuecomment-1822596071) — @philnik777 — want one email per review

### Reviewers merge once approved when check is complicated so users test it
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#pullrequestreview-1763291744) — @PiotrZSL **[REGULAR]** — should be merged so llvm users could test

## 14. AI-assisted / LLM-generated patch remarks (any reviewer remark about AI/LLM/Copilot/ChatGPT/generated code, low-effort PRs, reviewer burden)

### Reviewers ask directly if AI generated the patch
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#issuecomment-4434185115) — @unterumarmung **[REGULAR]** — do you use AI to generate this?
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#issuecomment-4434328297) — @iamaayushrivastava — author: haven't used AI; will mention if so

### Disclose AI use in PR description or commit message per LLVM AI Tool Use Policy
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4271277947) — @zwuis **[REGULAR]** — if AI used, disclose in PR description
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#pullrequestreview-4265908890) — @unterumarmung **[REGULAR]** — if AI tools used for substantial part, state explicitly in PR description or commit message

### Reviewers detect likely-AI patches by wrong/odd code, obvious test comments, "corner case handled correctly" phrases
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3225578969) — @zwuis **[REGULAR]** — no need to write "A corner case is handled correctly"
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3221062088) — @unterumarmung **[REGULAR]** — don't write such comments unless non-obvious
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3229262781) — @unterumarmung **[REGULAR]** — do your due diligence and test every possible combination
- [PR #196893 (open)](https://github.com/llvm/llvm-project/pull/196893#discussion_r3219141769) — @zwuis **[REGULAR]** — this is wrong

### Reviewers suggest using Copilot/LLM tools for mechanical fixes (80-col wrapping) — before pushing, run formatting/lint yourself
- [PR #182081 (open)](https://github.com/llvm/llvm-project/pull/182081#discussion_r2825062031) — @EugeneZelenko **[REGULAR]** — fill 80 chars; GitHub Copilot could do this on request

### Reviewers ask whether AI-generated code was manually reviewed (LLVM AI Tool Policy)
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#pullrequestreview-3785012527) — @zwuis **[REGULAR]** — did you manually review AI-generated code? links AIToolPolicy

### Disclose AI use (and extent) in the PR; put it in the PR description/commit message
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#pullrequestreview-3647831611) — @zwuis **[REGULAR]** — if AI was used, please disclose it and to what extent
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3741477764) — @firewave **[REGULAR]** — commit message says Claude Sonnet 4.5 used as co-pilot
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3743686715) — @firewave **[REGULAR]** — first-comment text is part of commit message; visible after merge
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3743747080) — @zeyi2 **[REGULAR]** — thanks for the info

### Don't post unreviewed AI-generated text in the PR; follow the LLVM AI Tool Policy
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3794941719) — @vbvictor **[REGULAR]** — should not post probably unreviewed AI text; links AIToolPolicy

### Reviewers should be able to see AI use up front in the PR title/description (edit on GitHub, not by force push)
- [PR #175429 (open)](https://github.com/llvm/llvm-project/pull/175429#issuecomment-3748779347) — @NagyDonat **[REGULAR]** — edit title/description in GitHub UI; no force push needed

## 15. Closed-unmerged PRs: why rejected or abandoned (per PR: number, title, reason, evidence links)

### PR #194622 Migrate explicit-constructor check from google to misc — closed unmerged: no human review; only bot comments (clang-format failures)
- [PR #194622 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/194622#issuecomment-4335726324) — @github-actions[bot] — bot: clang-format found issues; no reviewer comments recorded
- [PR #194622 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/194622#issuecomment-4335716918) — @llvmbot — bot summary: 16 files; truncated 22 KiB patch

### PR #180868 modernize-use-from-range-container-constructor — closed unmerged: author out of time; reviewers wanted it folded into modernize-use-ranges, AI-use questioned
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#issuecomment-4235207956) — @victorvianna — author: no cycles to work on this; closing so someone else can pick up
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#issuecomment-3884811107) — @vbvictor **[REGULAR]** — should be part of modernize-use-ranges
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#issuecomment-3888920414) — @zwuis **[REGULAR]** — +1 modernize-use-ranges
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#pullrequestreview-3785012527) — @zwuis **[REGULAR]** — AI policy question
- [PR #180868 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/180868#issuecomment-3889930626) — @victorvianna — author asks for mailing list feedback on default fix-it

### PR #126425 modernize-nlohmann-json-explicit-conversions — closed unmerged: maintainers reject third-party library checks; author converted to plugin
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2648022924) — @mikecrowe — author: library authors could use clang-tidy for breaking changes migration
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2676321155) — @mikecrowe — author: turned check into plugin; will propose to nlohmann/json

### PR #77586 do-not-return-0-at-end-of-main — closed unmerged: no use case, nano-optimization, issue was wontfix
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885127135) — @11happy — author: will take up another issue
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885650485) — @carlosgalvezp **[REGULAR]** — reviewer encourages looking at recent issues
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885095044) — @PiotrZSL **[REGULAR]** — closing; won't be merged
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#pullrequestreview-1813078543) — @PiotrZSL **[REGULAR]** — no use case
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1884797232) — @AaronBallman **[REGULAR]** — no motivation
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885058640) — @carlosgalvezp **[REGULAR]** — opposite of readability
- [PR #77586 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/77586#issuecomment-1885092466) — @EugeneZelenko **[REGULAR]** — original issue wontfix

### PR #126425 modernize-nlohmann-json-explicit-conversions — closed unmerged: third-party library check unwelcome
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2646766113) — @HerrCai0907 **[REGULAR]** — maintainers questioned third-party library checks
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2647126655) — @carlosgalvezp **[REGULAR]** — keep clang-tidy STL-only; plugin instead
- [PR #126425 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/126425#issuecomment-2647890683) — @AaronBallman **[REGULAR]** — AaronBallman: not niche fit

## 16. Other

### Renames of checks (cert-err58-cpp -> bugprone-throwing-static-initialization): simple approvals
- [PR #158151 (merged)](https://github.com/llvm/llvm-project/pull/158151#pullrequestreview-3213703626) — @EugeneZelenko **[REGULAR]** — approval, no comments
- [PR #158151 (merged)](https://github.com/llvm/llvm-project/pull/158151#issuecomment-3316278768) — @vbvictor **[REGULAR]** — code-lint failure fixed in follow-up PR

### Renames of checks (cert-env33-c -> bugprone-command-processor): simple approvals
- [PR #160275 (merged)](https://github.com/llvm/llvm-project/pull/160275#pullrequestreview-3260602732) — @HerrCai0907 **[REGULAR]** — approval
- [PR #160275 (merged)](https://github.com/llvm/llvm-project/pull/160275#pullrequestreview-3261550726) — @vbvictor **[REGULAR]** — approval

### Reviewer optional notes are acceptable to defer
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#pullrequestreview-1683345591) — @sam-mccall — sam-mccall: solid, all comments optional, follow-up stamp

### Small nits reviews
- [PR #66055 (merged)](https://github.com/llvm/llvm-project/pull/66055#pullrequestreview-1621728308) — @PiotrZSL **[REGULAR]** — not bad, just basic nits
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#pullrequestreview-1744084814) — @PiotrZSL **[REGULAR]** — just few nits
- [PR #73069 (merged)](https://github.com/llvm/llvm-project/pull/73069#pullrequestreview-1744546570) — @bjosv — nit/low-prio comments
- [PR #68738 (merged)](https://github.com/llvm/llvm-project/pull/68738#pullrequestreview-1683057586) — @PiotrZSL **[REGULAR]** — approval except doc nits
- [PR #66583 (merged)](https://github.com/llvm/llvm-project/pull/66583#issuecomment-1843523139) — @PiotrZSL **[REGULAR]** — reviewer compiling locally and recommitting
