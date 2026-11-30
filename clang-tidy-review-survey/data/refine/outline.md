# Outline: final checklist (48 items, 10 groups)


Generated from refine/clusters.json + scores.json. Order: groups by score desc, items by best merged-cluster score desc (hand-adjusted inside merged groups). Refs are verbatim URLs from clusters.json.


## Group 1: Scope and need for the check  (items 6, top score 74.8)

### 1. Tidy vs analyzer vs compiler warning vs other tools  [74.8; clusters g-03, g-02]
Source titles: Decide between clang-tidy, the Static Analyzer and compiler warnings; justify analyzer ports; Check whether a Clang warning, clang-format or other tool already covers the pattern
- https://github.com/llvm/llvm-project/pull/130421#issuecomment-2966275387 (top-severity; @vbvictor, PR 130421 closed-unmerged) Lots of manual node traversing/ExecutionVisitor; should this be a CSA check instead?
- https://github.com/llvm/llvm-project/pull/206349#issuecomment-4826911303 (top-severity; @vbvictor, PR 206349 closed-unmerged) Use -fsanitize=unsigned-integer-overflow; check noisy and misses simple cases
- https://github.com/llvm/llvm-project/pull/110471#issuecomment-2384122319 (merged, regular; whisperity, PR 110471 merged) even omniscient oracle can't prove determinism; propose archetypes (printed, sent to network)

### 2. Search prior issues, PRs and closed attempts first  [74.0; clusters g-08, g-09]
Source titles: Search for prior issues, PRs and discussions before starting; Learn from why check PRs were closed or stalled
- https://github.com/llvm/llvm-project/pull/183384#issuecomment-3980644993 (top-severity; @unterumarmung, PR 183384 closed-unmerged) Non-maintainer reviewer flags risks maintainers inherit
- https://github.com/llvm/llvm-project/pull/206349#issuecomment-4833236486 (top-severity; @Harald-R, PR 206349 closed-unmerged) Author understands delay
- https://github.com/llvm/llvm-project/pull/174288#pullrequestreview-3685198670 (merged, regular; zeyi2, PR 174288 merged) code LGTM but wait for other reviewers' approval

### 3. Justify the check  [72.3; clusters g-04]
Source titles: Justify the check: real motivation, guideline backing, genuine bug, maintenance cost
- https://github.com/llvm/llvm-project/pull/183384#issuecomment-3980644993 (top-severity; @unterumarmung, PR 183384 closed-unmerged) Declaration-level heuristic, very noisy, warns on valid hierarchies; XY problem; successful checks map to major style guides
- https://github.com/llvm/llvm-project/pull/77586#pullrequestreview-1813078543 (top-severity; PiotrZSL, PR 77586 closed-unmerged) no use case; explicit return is more readable; not readability, at most misc
- https://github.com/llvm/llvm-project/pull/82403#discussion_r1496389288 (merged, regular; @PiotrZSL, PR 82403 merged) Not a bug; someone may want class not constructible, e.g. boost::noncopyable

### 4. No duplicate checks  [69.2; clusters g-01]
Source titles: Do not duplicate an existing or in-flight check
- https://github.com/llvm/llvm-project/pull/183384#issuecomment-3980644993 (top-severity; @unterumarmung, PR 183384 closed-unmerged) Non-maintainer: declaration-level heuristic noisy, XY problem
- https://github.com/llvm/llvm-project/pull/118120#discussion_r2094524450 (top-severity; denzor200, PR 118120 closed-unmerged) make_unique/make_shared should not be in this check or hidden behind option
- https://github.com/llvm/llvm-project/pull/72385#issuecomment-1812801402 (merged, regular; @PiotrZSL, PR 72385 merged) We already have readability-container-contains; unclear how it applies to std::string

### 5. No third-party-library-specific checks  [58.5; clusters g-05]
Source titles: Do not add checks specific to a third-party library or framework
- https://github.com/llvm/llvm-project/pull/126425#issuecomment-2648022924 (top-severity; @mikecrowe, PR 126425 closed-unmerged) author: library authors could use clang-tidy for breaking changes migration

### 6. One focused concern  [55.6; clusters g-06]
Source titles: Keep the check focused on one concern with a tight, generic scope
- https://github.com/llvm/llvm-project/pull/131455#pullrequestreview-2687908104 (top-severity; PiotrZSL, PR 131455 open) not easy: modification, move, reassign, thread safety; default config should include STL classes
- https://github.com/llvm/llvm-project/pull/126425#discussion_r1949428354 (top-severity; AaronBallman, PR 126425 closed-unmerged) handle wchar_t/std::wstring and string_view?
- https://github.com/llvm/llvm-project/pull/86129#pullrequestreview-1970097074 (merged, regular; PiotrZSL, PR 86129 merged) ideas for separate check: sorted enums, duplicate values


## Group 2: False positives and real-world validation  (items 4, top score 67.9)

### 7. Run on large codebases, report numbers  [67.9; clusters g-15]
Source titles: Run the check on large real-world codebases and report results in the PR
- https://github.com/llvm/llvm-project/pull/146553#issuecomment-3064089259 (top-severity; @5chmidti, PR 146553 closed-unmerged) Author fixed erase_if, volatile; still open: VTK, DeclStmt, duplicate constexpr
- https://github.com/llvm/llvm-project/pull/125420#issuecomment-2631874259 (top-severity; firewave, PR 125420 closed-unmerged) Ran on Cppcheck: several false positives and awkward-to-fix cases
- https://github.com/llvm/llvm-project/pull/72385#issuecomment-1836822778 (merged, regular; @PiotrZSL, PR 72385 merged) Ran on LLVM: 3 issues, no false positives

### 8. No warning where semantics differ  [66.0; clusters g-16]
Source titles: Do not warn when semantics differ; think through tricky language cases and legitimate idioms
- https://github.com/llvm/llvm-project/pull/90043#discussion_r1579846269 (top-severity; PiotrZSL, PR 90043 closed-unmerged) someMap[key]=10 -> at() changes behavior
- https://github.com/llvm/llvm-project/pull/114244#issuecomment-2575295829 (top-severity; @AaronBallman, PR 114244 open) successive sprintf calls with buffer pointer incremented by return value
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1449273945 (merged, regular; @PiotrZSL, PR 77816 merged) int vs short: std::min template argument may need to be explicit

### 9. Prefer false negatives; document limits  [64.0; clusters g-17]
Source titles: Prefer false negatives over false positives, avoid noisy heuristics and document limitations
- https://github.com/llvm/llvm-project/pull/183384#issuecomment-3980644993 (top-severity; @unterumarmung, PR 183384 closed-unmerged) Safe by construction hierarchy example with value semantics and unique_ptr<Derived>
- https://github.com/llvm/llvm-project/pull/160150#issuecomment-3538935410 (top-severity; @denzor200, PR 160150 open) STL false-positive concern
- https://github.com/llvm/llvm-project/pull/90830#discussion_r1629617441 (merged, regular; @HerrCai0907, PR 90830 merged) Tolerate false negatives instead of false positives; check all redecls in main file

### 10. Unusual layouts/platforms; typedefs, aliases, canonical types  [52.5; clusters g-18, g-19]
Source titles: Consider unusual project layouts, platforms and library differences; Handle inheritance, typedefs, aliases, canonical types and null results of the target type
- https://github.com/llvm/llvm-project/pull/131455#pullrequestreview-2687908104 (top-severity; PiotrZSL, PR 131455 open) need const-only usage, no move/reassign; thread_local for threads
- https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2035200868 (top-severity; @PiotrZSL, PR 90830 merged) Add support for unity builds, isInMainFile not sufficient
- https://github.com/llvm/llvm-project/pull/97764#discussion_r1667001401 (merged, regular; @5chmidti, PR 97764 merged) iota in <numeric> not <algorithm>
- https://github.com/llvm/llvm-project/pull/180868#discussion_r2793478847 (closed-unmerged example; zwuis, PR 180868 closed-unmerged) use getAsTemplateSpecializationType; Type class internals manual


## Group 3: Fix-its  (items 3, top score 69.1)

### 11. Fix-its compile and preserve semantics  [69.1; clusters g-21]
Source titles: Fix-its must compile and preserve semantics
- https://github.com/llvm/llvm-project/pull/74663#discussion_r1421373267 (top-severity; @PiotrZSL, PR 74663 closed-unmerged) Code wrong: use std::copy_n instead of std::copy; sizeof not good; cast needed
- https://github.com/llvm/llvm-project/pull/118120#discussion_r2094524450 (top-severity; denzor200, PR 118120 closed-unmerged) better FixItHint with std::pair
- https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1837972014 (merged, regular; @PiotrZSL, PR 77816 merged) Functional bugs remain; safer to postpone check to next release

### 12. Build fix-its from ranges; includes; minimal edits  [59.3; clusters g-22, g-23]
Source titles: Build fix-its from source ranges with lexer utilities; keep edits minimal and preserve user formatting; Handle include insertion correctly
- https://github.com/llvm/llvm-project/pull/74663#discussion_r1421370670 (top-severity; @PiotrZSL, PR 74663 closed-unmerged) Use MemcpyNode->getCallee()->getSourceRange() and remove extra paren
- https://github.com/llvm/llvm-project/pull/157213#discussion_r2346157713 (top-severity; @vbvictor, PR 157213 open) Typedef: append const in front and & in back, don't rewrite whole type
- https://github.com/llvm/llvm-project/pull/72385#discussion_r1395305487 (merged, regular; @PiotrZSL, PR 72385 merged) Avoid getSourceText mess with multiple fixes; use multiple CreateReplacement/Insertion

### 13. Decide deliberately whether to offer a fix-it  [56.7; clusters g-20]
Source titles: Decide deliberately whether to offer a fix-it; ambiguity means no fix
- https://github.com/llvm/llvm-project/pull/183384#issuecomment-3985509166 (top-severity; @unterumarmung, PR 183384 closed-unmerged) Two possible solutions; clang-tidy cannot guess; users should think or suppress
- https://github.com/llvm/llvm-project/pull/146970#issuecomment-3034213726 (top-severity; @jj-marr, PR 146970 open) Argues float/double fix is unambiguous (IEEE754)
- https://github.com/llvm/llvm-project/pull/78022#discussion_r1451668758 (merged, regular; PiotrZSL, PR 78022 merged) remove 'Yes' from docs: this check does not provide fixes


## Group 4: AI use and reviewer burden  (items 3, top score 63.9)

### 14. Strip AI artifacts, self-review output  [63.9; clusters g-63]
Source titles: Strip AI artifacts and review generated output yourself; heed bot feedback
- https://github.com/llvm/llvm-project/pull/160150#issuecomment-3538935410 (top-severity; @denzor200, PR 160150 open) STL false-positive concern
- https://github.com/llvm/llvm-project/pull/203474#issuecomment-4688940740 (top-severity; zeyi2, PR 203474 closed-unmerged) AI policy bans automated review tools publishing comments without human review; disable Copilot review
- https://github.com/llvm/llvm-project/pull/174288#pullrequestreview-3648576043 (merged, regular; PiotrZSL, PR 174288 merged) would personally remove most comments; they make code less readable

### 15. Disclose AI assistance  [59.0; clusters g-61]
Source titles: Disclose AI assistance in the PR
- https://github.com/llvm/llvm-project/pull/203474#issuecomment-4688940740 (top-severity; @zeyi2, PR 203474 closed-unmerged) Copilot review ban
- https://github.com/llvm/llvm-project/pull/181558#issuecomment-3943864960 (merged, regular; zwuis, PR 181558 merged) if AI was used, disclose in PR description and extent; ditto all your other PRs
- https://github.com/llvm/llvm-project/pull/190438#issuecomment-4209756823 (merged, regular; unterumarmung, PR 190438 merged) Not regular reviewer so won't approve; reviewer shortage, may take a while

### 16. Understand every line, respect reviewer time  [58.8; clusters g-62]
Source titles: Understand and be able to explain every line; respect reviewer time
- https://github.com/llvm/llvm-project/pull/203474#issuecomment-4845311330 (top-severity; vbvictor, PR 203474 closed-unmerged) start small with false-positive bugfixes; other open PRs may be seen as extractive
- https://github.com/llvm/llvm-project/pull/191218#pullrequestreview-4086120343 (top-severity; unterumarmung, PR 191218 open) useful prototype but too fragile; textual heuristics, must be AST-driven; narrow body shape
- https://github.com/llvm/llvm-project/pull/164566#issuecomment-3430963393 (merged, regular; @vbvictor, PR 164566 merged) please don't place AI generated PR descriptions. It's just white noise


## Group 5: Matcher and AST correctness  (items 6, top score 63.8)

### 17. Predicates in matchers, idiomatic matchers/utilities, no text parsing  [63.8; clusters g-24, g-25, g-29]
Source titles: Put predicates in matchers, simplify and merge them, avoid redundant re-checks; Use idiomatic matchers and existing utilities and frameworks; Never parse source text manually; use the AST and Lexer
- https://github.com/llvm/llvm-project/pull/118120#discussion_r2094524450 (top-severity; denzor200, PR 118120 closed-unmerged) refactor with TransformerClangTidyCheck; see abseil-cleanup-ctad
- https://github.com/llvm/llvm-project/pull/142324#discussion_r2150103593 (top-severity; PiotrZSL, PR 142324 closed-unmerged) Return NamedDecl and use %select; getNameAsString may fail
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1462103210 (merged, regular; @PiotrZSL, PR 77816 merged) unless(hasAncestor(ifStmt())) blocks valid nested else-if cases

### 18. Traversal kind, language guards, C support  [63.1; clusters g-28]
Source titles: Choose traversal kind and language-version guards deliberately; support C where applicable
- https://github.com/llvm/llvm-project/pull/118074#pullrequestreview-2485996089 (top-severity; 5chmidti, PR 118074 open) Explains what the traversal kind does and performance/readability impact
- https://github.com/llvm/llvm-project/pull/207604#issuecomment-5092767521 (top-severity; @vbvictor, PR 207604 open) Emit only in C++26 mode for attribute on binding
- https://github.com/llvm/llvm-project/pull/72385#discussion_r1397227540 (merged, regular; @PiotrZSL, PR 72385 merged) Limit it to C++ only
- https://github.com/llvm/llvm-project/pull/74663#discussion_r1421365535 (closed-unmerged example; @PiotrZSL, PR 74663 closed-unmerged) Use isLanguageVersionSupported returning CPlusPlus

### 19. Macros, templates, system headers, implicit code  [61.8; clusters g-31]
Source titles: Handle macros, templates, system headers and implicit code explicitly
- https://github.com/llvm/llvm-project/pull/67467#issuecomment-1838775631 (top-severity; @5chmidti, PR 67467 open) Hint: search other checks for unresolvedLookupExpr and OverloadExpr::decls
- https://github.com/llvm/llvm-project/pull/168406#discussion_r2653650820 (top-severity; @vbvictor, PR 168406 open) Already handled; remove redundant isExpansionInSystemHeader elsewhere
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1469110143 (merged, regular; @PiotrZSL, PR 77816 merged) Try unless(isTypeDependent()) matcher
- https://github.com/llvm/llvm-project/pull/74663#discussion_r1421369861 (closed-unmerged example; @PiotrZSL, PR 74663 closed-unmerged) Exclude implicit code with TK_IgnoreUnlessSpelledInSource

### 20. Keep matchers cheap  [56.8; clusters g-26]
Source titles: Keep matchers and check() cheap
- https://github.com/llvm/llvm-project/pull/139525#discussion_r2514253494 (top-severity; @vbvictor, PR 139525 open) Redundant location comparison conditions
- https://github.com/llvm/llvm-project/pull/121291#discussion_r1899508921 (top-severity; @5chmidti, PR 121291 merged) return inside this if; other case never happens
- https://github.com/llvm/llvm-project/pull/72385#discussion_r1397220764 (merged, regular; @PiotrZSL, PR 72385 merged) Put anyOf first to exclude calls with more than 1 argument

### 21. Cover all node kinds, know matcher limits  [56.1; clusters g-27]
Source titles: Cover all relevant AST node kinds and know matcher limits, spelled form and else-if nesting
- https://github.com/llvm/llvm-project/pull/86448#discussion_r1612295069 (top-severity; isuckatcs, PR 86448 open) dropping coverage to prevent false positives is fine
- https://github.com/llvm/llvm-project/pull/191218#pullrequestreview-4086120343 (top-severity; unterumarmung, PR 191218 open) find('<'), lhs. prefix checks, special-casing (): brittle
- https://github.com/llvm/llvm-project/pull/162361#discussion_r2467172616 (merged, regular; @localspook, PR 162361 merged) Matcher may miss if inside brace-less if

### 22. Dataflow framework idioms  [54.5; clusters g-30]
Source titles: Follow dataflow framework idioms and avoid expensive solving
- https://github.com/llvm/llvm-project/pull/84166#discussion_r1615904315 (top-severity; @martinboehme, PR 84166 open) don't change value of prvalue origin; reflect new info in flow condition


## Group 6: Naming, module placement and aliases  (items 5, top score 63.8)

### 23. Right module; new modules need RFC  [63.8; clusters g-11]
Source titles: Place the check in the module matching its purpose; new modules need an RFC
- https://github.com/llvm/llvm-project/pull/77586#pullrequestreview-1813078543 (top-severity; PiotrZSL, PR 77586 closed-unmerged) many projects enable all readability checks; this controversial one would be misc
- https://github.com/llvm/llvm-project/pull/117529#pullrequestreview-2479857079 (top-severity; 5chmidti, PR 117529 open) misc or readability, not modernize: not necessarily modernization
- https://github.com/llvm/llvm-project/pull/72385#issuecomment-1812758452 (merged, regular; @PiotrZSL, PR 72385 merged) Name 'startswith' too narrow if ends_with also supported; suggests modernize-use-starts-ends-with

### 24. Precise name  [62.1; clusters g-10]
Source titles: Name the check precisely after the problem it detects
- https://github.com/llvm/llvm-project/pull/153428#issuecomment-3197129265 (top-severity; EugeneZelenko, PR 153428 open) At least name should be generic now
- https://github.com/llvm/llvm-project/pull/74663#pullrequestreview-1773628211 (top-severity; @PiotrZSL, PR 74663 closed-unmerged) Suggests broader name modernize-use-std-copy-fill and covering memset too
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1449268998 (merged, regular; @PiotrZSL, PR 77816 merged) Name should be readability-use-min-max / use-std-min-max / modernize-use-min-max

### 25. Rename/move with rename_check.py  [57.3; clusters g-13]
Source titles: Rename and move checks with rename_check.py, keeping history, references and old name aliases
- https://github.com/llvm/llvm-project/pull/118120#pullrequestreview-3073009300 (top-severity; carlosgalvezp, PR 118120 closed-unmerged) use rename_check.py, wait for consensus before churn
- https://github.com/llvm/llvm-project/pull/173484#discussion_r2646640929 (top-severity; @zeyi2, PR 173484 merged) Fix compile issue with include path
- https://github.com/llvm/llvm-project/pull/157285#discussion_r2327913645 (merged, regular; @EugeneZelenko, PR 157285 merged) Opposite is true per implementation; maybe entry in renamed checks

### 26. Aliases correct and documented  [50.0; clusters g-14]
Source titles: Provide and document aliases (CERT, CppCoreGuidelines, renames) correctly
- https://github.com/llvm/llvm-project/pull/130421#issuecomment-2767171484 (top-severity; @carlosgalvezp, PR 130421 closed-unmerged) If this is a CERT check, add aliases towards the CERT module
- https://github.com/llvm/llvm-project/pull/167143#discussion_r2506958535 (top-severity; @zeyi2, PR 167143 merged) Document in ReleaseNotes under New check aliases
- https://github.com/llvm/llvm-project/pull/194807#discussion_r3179564275 (merged, regular; @vbvictor, PR 194807 merged) all aliases should be placed to alias section like hicpp

### 27. Scaffold with add_new_check.py; registrations consistent  [38.0; clusters g-12]
Source titles: Scaffold with add_new_check.py and keep registrations, CMake and lists consistent and alphabetical
- https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374586 (top-severity; @PiotrZSL, PR 74663 closed-unmerged) Wrong check link in list.rst; use add_new_check.py
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1459061209 (merged, regular; @5chmidti, PR 77816 merged) Sort registration alphabetically in module, as in CMakeLists.txt
- https://github.com/llvm/llvm-project/pull/162361#discussion_r2466730524 (merged, regular; @localspook, PR 162361 merged) add_check.py got overzealous in list.rst entry; verify generated list.rst


## Group 7: Options and configuration  (items 3, top score 64.7)

### 28. Add options only when justified  [64.7; clusters g-32]
Source titles: Add options only when justified; design them minimally and configurably
- https://github.com/llvm/llvm-project/pull/118120#discussion_r2094525369 (top-severity; denzor200, PR 118120 closed-unmerged) must be option for list of template types and make functions
- https://github.com/llvm/llvm-project/pull/65189#pullrequestreview-1607880468 (top-severity; @PiotrZSL, PR 65189 closed-unmerged) Put differences under configuration option of existing check, or separate check
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1452634463 (merged, regular; @PiotrZSL, PR 77816 merged) No need for option with header name; copy IncludeInserter from InitVariablesCheck

### 29. Implement options correctly  [56.3; clusters g-34]
Source titles: Implement options correctly: constructor init, storeOptions, matchesAnyListedName, IgnoreMacros
- https://github.com/llvm/llvm-project/pull/117529#discussion_r1856830797 (top-severity; PiotrZSL, PR 117529 open) duplicate
- https://github.com/llvm/llvm-project/pull/153428#discussion_r2285547814 (top-severity; balazske, PR 153428 open) Author: can pre-construct Regex objects
- https://github.com/llvm/llvm-project/pull/72385#discussion_r1397149907 (merged, regular; @nicovank, PR 72385 merged) Author considers option OrderedStartsWithFunctions for configurable function names
- https://github.com/llvm/llvm-project/pull/74663#discussion_r1421366029 (closed-unmerged example; @PiotrZSL, PR 74663 closed-unmerged) IncludeStyle is uninitialized

### 30. Name and document options  [33.8; clusters g-33, g-35]
Source titles: Name options clearly with unambiguous boolean semantics; Document every option with default, type and :option: roles
- https://github.com/llvm/llvm-project/pull/146553#discussion_r2178055553 (top-severity; @denzor200, PR 146553 closed-unmerged) Never changes to static constexpr; intended?
- https://github.com/llvm/llvm-project/pull/139525#discussion_r2351494106 (top-severity; @segoon, PR 139525 open) Author explains default strict => no false positives
- https://github.com/llvm/llvm-project/pull/121291#discussion_r1966847946 (merged, regular; @vbvictor, PR 121291 merged) prefer defaults with 100% correct fixes


## Group 8: Tests  (items 4, top score 62.1)

### 31. Test every documented behaviour and edge case  [62.1; clusters g-39]
Source titles: Test every documented behavior, including edge cases and variants
- https://github.com/llvm/llvm-project/pull/118120#discussion_r2178162930 (top-severity; denzor200, PR 118120 closed-unmerged) negative test: make_tuple with cref must not warn
- https://github.com/llvm/llvm-project/pull/160150#discussion_r2417631471 (top-severity; @vbvictor, PR 160150 open) test capture syntax forms from cppreference
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1449271743 (merged, regular; @PiotrZSL, PR 77816 merged) Add test with {} under if and ternary

### 32. RUN lines and every supported standard  [58.8; clusters g-41]
Source titles: Write RUN lines correctly and test each supported standard
- https://github.com/llvm/llvm-project/pull/99713#discussion_r1685270275 (top-severity; @njames93, PR 99713 open) if you emit fixes, you must demonstrate in test with CHECK-FIXES
- https://github.com/llvm/llvm-project/pull/160150#discussion_r2433857916 (top-severity; @localspook, PR 160150 open) two ways: separate cxx20 file or suffixes with #if guards
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1468939293 (merged, regular; @PiotrZSL, PR 77816 merged) Add -fno-delayed-template-parsing and -std=c++11-or-later
- https://github.com/llvm/llvm-project/pull/142324#discussion_r2191882728 (closed-unmerged example; denzor200, PR 142324 closed-unmerged) Author: requested test becomes obsolete in future

### 33. Negative tests; TODO/FIXME for gaps  [45.9; clusters g-40]
Source titles: Add negative tests and mark known gaps with TODO/FIXME
- https://github.com/llvm/llvm-project/pull/65189#issuecomment-1703683392 (top-severity; @PiotrZSL, PR 65189 closed-unmerged) Existing check yields same warnings on same code
- https://github.com/llvm/llvm-project/pull/106061#issuecomment-2314719701 (merged, regular; @whisperity, PR 106061 merged) added deliberately failing tests for missed patterns
- https://github.com/llvm/llvm-project/pull/156763#discussion_r2326708501 (merged, regular; @vbvictor, PR 156763 merged) add test for `long int a = 1L` to check no warning on long literal

### 34. Lit conventions, shared headers, ship tests with check  [31.7; clusters g-42, g-43, g-44]
Source titles: Use precise lit CHECK lines and conventions; Reuse shared test headers; keep stubs minimal and free of debug leftovers; Ship tests and docs with the check
- https://github.com/llvm/llvm-project/pull/191218#pullrequestreview-4086120343 (top-severity; unterumarmung, PR 191218 open) tests cover one happy path; need near-miss, macros, templates, concepts, <=>
- https://github.com/llvm/llvm-project/pull/176430#pullrequestreview-3765124166 (top-severity; @vbvictor, PR 176430 merged) Keep tests for all standards to protect refactoring
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1452633514 (merged, regular; @PiotrZSL, PR 77816 merged) Fixes don't work per line; put right under CHECK-MESSAGES or new line
- https://github.com/llvm/llvm-project/pull/203474#discussion_r3401690685 (closed-unmerged example; zeyi2, PR 203474 closed-unmerged) CHECK-MESSAGES line offsets


## Group 9: Diagnostics and documentation  (items 8, top score 61.7)

### 35. Docs: rationale, accurate examples, limits  [61.7; clusters g-46]
Source titles: Write docs that explain rationale with accurate examples and limits
- https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374759 (top-severity; @PiotrZSL, PR 74663 closed-unmerged) Docs should cover check name
- https://github.com/llvm/llvm-project/pull/130421#discussion_r2119238876 (top-severity; @EugeneZelenko, PR 130421 closed-unmerged) Doc suggestion
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1449266867 (merged, regular; @EugeneZelenko, PR 77816 merged) Run snippets through clang-format

### 36. Diagnostics: what/why/how  [56.4; clusters g-37]
Source titles: Make diagnostics say what is wrong, why and how to fix it
- https://github.com/llvm/llvm-project/pull/82403#discussion_r1496412033 (top-severity; @PiotrZSL, PR 82403 merged) Merge note with warning in way what's wrong, how to fix
- https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2035200868 (top-severity; @PiotrZSL, PR 90830 merged) Diagnostic needs more detail; many cases are forgotten header includes
- https://github.com/llvm/llvm-project/pull/72385#discussion_r1395307835 (merged, regular; @PiotrZSL, PR 72385 merged) Point diagnostic at where find/rfind call happens

### 37. Anchor diagnostics; notes  [54.2; clusters g-38]
Source titles: Anchor diagnostics at the right range; use notes and stream ranges and entities
- https://github.com/llvm/llvm-project/pull/160150#discussion_r2534463235 (top-severity; @vbvictor, PR 160150 open) notes help third-party tools that can't show fix-its
- https://github.com/llvm/llvm-project/pull/114244#discussion_r1835542701 (top-severity; @5chmidti, PR 114244 open) stream source range of both args so underlined
- https://github.com/llvm/llvm-project/pull/82403#discussion_r1501193155 (merged, regular; @PiotrZSL, PR 82403 merged) CRTPDeclaration incorrect; argument not used by diag

### 38. Release note  [38.8; clusters g-49]
Source titles: Add a correctly formatted, alphabetical release note
- https://github.com/llvm/llvm-project/pull/157213#discussion_r2391307734 (top-severity; @EugeneZelenko, PR 157213 open) Duplicated entry; incorrect merge/rebase?
- https://github.com/llvm/llvm-project/pull/118074#discussion_r1863721539 (top-severity; EugeneZelenko, PR 118074 open) Wrong section and format; see New checks section
- https://github.com/llvm/llvm-project/pull/72385#discussion_r1394382604 (merged, regular; @PiotrZSL, PR 72385 merged) No need for 'both readability and performance' in release notes
- https://github.com/llvm/llvm-project/pull/118120#discussion_r2140922596 (closed-unmerged example; vbvictor, PR 118120 closed-unmerged) format alphabetically

### 39. RST, 80 cols, build docs  [37.9; clusters g-47]
Source titles: Follow RST formatting, 80 columns, and build the docs locally
- https://github.com/llvm/llvm-project/pull/130421#discussion_r2138642168 (top-severity; @vbvictor, PR 130421 closed-unmerged) Code block works inside option directive; example avoid-do-while
- https://github.com/llvm/llvm-project/pull/198237#discussion_r3386527882 (top-severity; vbvictor, PR 198237 merged) 80-column limit no longer enforced in docs; one sentence per line (RFC and CodingStandards)
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1449265903 (merged, regular; @EugeneZelenko, PR 77816 merged) Enclose std::min and std::max in double back-ticks in release notes

### 40. Same first sentence everywhere  [37.3; clusters g-45]
Source titles: Keep the first sentence identical across docs, release notes and header comment
- https://github.com/llvm/llvm-project/pull/118120#discussion_r2140925087 (top-severity; vbvictor, PR 118120 closed-unmerged) sync with docs first sentence, identical
- https://github.com/llvm/llvm-project/pull/102299#discussion_r1706838414 (top-severity; PiotrZSL, PR 102299 merged) "Check if class publicly derive..."; wrap 80
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1459965022 (merged, regular; @5chmidti, PR 77816 merged) First sentence must be same as in header

### 41. Diagnostic wording style  [37.1; clusters g-36]
Source titles: Write short, lowercase diagnostics without trailing period, consistent with sibling checks
- https://github.com/llvm/llvm-project/pull/142324#discussion_r2120889092 (top-severity; vbvictor, PR 142324 closed-unmerged) Message should say which operator to use; unambiguous for users reading only warnings
- https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2035200868 (top-severity; @PiotrZSL, PR 90830 merged) Diagnostic needs more detail so developers can find missing include
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1449278667 (merged, regular; @PiotrZSL, PR 77816 merged) Message format: use `std::max` instead of `<`

### 42. list.rst entry  [30.7; clusters g-48]
Source titles: Add the check to list.rst correctly (fix-it marker, alphabetical)
- https://github.com/llvm/llvm-project/pull/67467#discussion_r1414160049 (top-severity; @PiotrZSL, PR 67467 open) Remove 'Yes' from list.rst and do not provide fixes for this check
- https://github.com/llvm/llvm-project/pull/160150#discussion_r2433177725 (top-severity; @localspook, PR 160150 open) move up alphabetical; 'Yes' since fixes
- https://github.com/llvm/llvm-project/pull/156763#discussion_r2322118260 (merged, regular; @HerrCai0907, PR 156763 merged) this check does not provide fixit


## Group 10: Process, PR hygiene and code style  (items 6, top score 63.0)

### 43. One change per PR  [63.0; clusters g-55]
Source titles: Keep the PR to one change; split follow-ups into separate PRs
- https://github.com/llvm/llvm-project/pull/146553#pullrequestreview-3030402445 (top-severity; @vbvictor, PR 146553 closed-unmerged) Could we break this PR into multiple ones? Also repeated visitor methods
- https://github.com/llvm/llvm-project/pull/172611#issuecomment-3675116704 (top-severity; zeyi2, PR 172611 closed-unmerged) Reassignment policy: ping assignee; after one week may reassign
- https://github.com/llvm/llvm-project/pull/72385#pullrequestreview-1759713327 (merged, regular; @PiotrZSL, PR 72385 merged) Consider adding ends_with in separate PR after merge

### 44. Respond to every comment; review etiquette  [38.2; clusters g-58, g-59]
Source titles: Respond to every review comment promptly and ping politely; Understand review etiquette: expect rounds, wait for approvals and watch buildbots after landing
- https://github.com/llvm/llvm-project/pull/125420#issuecomment-2650777612 (top-severity; firewave, PR 125420 closed-unmerged) Asked whether comment deleted accidentally
- https://github.com/llvm/llvm-project/pull/162741#issuecomment-3581397904 (top-severity; @vbvictor, PR 162741 open) Author hasn't had time; next review round after update
- https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1837972014 (merged, regular; @PiotrZSL, PR 77816 merged) Postpone to next release when bugs remain

### 45. clang-format  [36.9; clusters g-52]
Source titles: Run clang-format; keep comments, includes and formatting clean
- https://github.com/llvm/llvm-project/pull/180868#discussion_r2793467139 (top-severity; zwuis, PR 180868 closed-unmerged) wrong include order; CodingStandards include style
- https://github.com/llvm/llvm-project/pull/146553#discussion_r2213903866 (top-severity; @vbvictor, PR 146553 closed-unmerged) Do we need all headers? DeclBase.h part of Decl.h; include as little as possible
- https://github.com/llvm/llvm-project/pull/86129#discussion_r1536287398 (merged, regular; 5chmidti, PR 86129 merged) leading e typo

### 46. LLVM style: auto/const/braces, naming, ADT, simplicity  [36.7; clusters g-50, g-53, g-54, g-51]
Source titles: Follow LLVM rules for auto, const and braces; Use LLVM naming conventions and meaningful comments; Use LLVM ADT and APIs; assert and dyn_cast for invariants, avoid dead null checks; Keep code simple and clean: static helpers, anonymous namespaces, no dead code
- https://github.com/llvm/llvm-project/pull/146553#issuecomment-3064089259 (top-severity; @5chmidti, PR 146553 closed-unmerged) Const removal from lambda param bug remains
- https://github.com/llvm/llvm-project/pull/130421#discussion_r2025640436 (top-severity; @vbvictor, PR 130421 closed-unmerged) Avoid duplicate casts
- https://github.com/llvm/llvm-project/pull/72385#discussion_r1394440572 (merged, regular; @EugeneZelenko, PR 72385 merged) Do not use auto unless type spelled in same statement or iterator

### 47. Rebase, CI green, PR metadata  [36.0; clusters g-57, g-56]
Source titles: Rebase cleanly and get CI green before requesting review; Write an accurate PR title, description and commit metadata; set a public commit email
- https://github.com/llvm/llvm-project/pull/67467#discussion_r1446474565 (top-severity; @PiotrZSL, PR 67467 open) list.rst incorrectly rebased; regenerate it
- https://github.com/llvm/llvm-project/pull/130421#issuecomment-2981467209 (top-severity; @vbvictor, PR 130421 closed-unmerged) Close PR and create branch for CSA checker; can reopen later
- https://github.com/llvm/llvm-project/pull/77816#discussion_r1451551831 (merged, regular; @EugeneZelenko, PR 77816 merged) Run clang-format on file

### 48. Self-review diff  [29.1; clusters g-60]
Source titles: Self-review the diff before requesting review
- https://github.com/llvm/llvm-project/pull/190580#issuecomment-4207872070 (top-severity; @vbvictor, PR 190580 open) review shortage; ping once a week
- https://github.com/llvm/llvm-project/pull/167158#issuecomment-3508834023 (top-severity; @vbvictor, PR 167158 open) remove unrelated changes/comments to proceed


Total items: 48

---

## Item to policy cross-links (cite the policy ID in each item's "Rule" line)
- Scope 1-6: T-3 (Contributing.rst "Choosing the Right Place"), R-6/D-51 (RFC), T-22 (no MISRA/AUTOSAR), D-52/D-53 (small incremental).
- False positives: T-12, T-15, T-16, T-17, T-37, T-38.
- Fix-its: T-13, T-14, T-33, I-3.
- AI: AI-1..AI-9, AI-14..AI-16.
- Matcher/AST: T-8, T-9, T-10, T-11, T-33, S-16, S-31.
- Naming/module: T-1, T-2, T-6, T-25, I-1.
- Options: T-17, T-26.
- Tests: D-2, D-10, D-15, T-27..T-34.
- Diagnostics/docs: S-9, T-18..T-24, N-1..N-8, S-12.
- Process/style: C-1..C-8, C-12, G-2..G-9, G-11, G-15, R-9..R-12, R-17..R-18, D-7, D-28..D-39, S-1..S-42 (selected: S-22, S-23, S-27, S-28, S-40, S-41, S-11).

## LLVM policy section: what to extract (from parts/policy.md)
Use current paths (the .rst names are 404): llvm/docs/{Contributing,DeveloperPolicy,CodeReview,GitHub,CodingStandards}.md, clang-tools-extra/docs/ReleaseNotes.md, plus still-.rst clang-tools-extra/docs/clang-tidy/{Contributing,index}.rst. Link GH base https://github.com/llvm/llvm-project/blob/main/<path> and rendered https://llvm.org/docs/<Name>.html or https://clang.llvm.org/extra/clang-tidy/Contributing.html. Anchors are derived, not fetched: say so in the doc.

Keep as a compact table "Requirement | Source (link) | Checklist item it backs", ~25 rows, grouped:
1. Patch shape: C-1..C-5, C-7, C-8, D-2, D-10 (test required), D-53 (small), G-2, G-4 (72-char title), G-11, G-12 (squash only), D-32/D-38/D-39 (title tag, no @user, keep description current).
2. Review conduct: R-7 (explicit approval), R-9..R-12 (acknowledge all feedback, re-request review), R-15, R-17/C-12 (ping once/week), R-18 (wait 24h), G-5/G-8 (avoid force-push during review), D-3/C-10 (pick 2-3 reviewers from clang-tools-extra/Maintainers.md), C-13/G-13 (ask reviewer to merge).
3. Quality gates: D-21, D-22 (no warnings), D-24, G-15 (CI), D-25 (public links only), D-26/G-16/D-60 (you own post-merge breakage), D-27 (revert risk), D-7/G-1 (public email).
4. Coding standard subset relevant to checks: S-1 (C++17), S-9 (diagnostic wording), S-11/S-12 (80 col code; docs one sentence per line), S-22/S-23 (auto), S-27/S-28, S-40 (anonymous namespace/static), S-41 (no braces on simple bodies), S-16 (no RTTI), S-31 (assert), S-30 (naming), S-10 (include order).
5. clang-tidy specific (Contributing.rst): T-1, T-3, T-6, T-9, T-12..T-17, T-19..T-24 (incl. T-22 MISRA/AUTOSAR ban, T-20 avoid "this check"), T-26, T-28, T-29, T-32, T-35 (clang-tidy-diff + git clang-format before PR), T-37, T-38.
6. Release notes (ReleaseNotes.md): N-1 alphabetical New checks, N-2 entry format, N-6 same first sentence, N-8 MyST `{doc}` roles; D-18/D-19 triggers. Note ReleaseNotesTemplate.txt exists.
7. Other: D-51/R-6 RFC for new modules or major behaviour change (links to item "Right module"), D-56 potentially breaking changes, D-57 no attribution in source, C-14..C-15 linear history.
Omit: bans, commit-access, reverts etiquette detail, copyright text (one line pointing at D-63), buildbot minutiae.

## AI-assisted section: what to extract (from parts/policy.md; source llvm/docs/AIToolPolicy.md, DeveloperPolicy `#ai-generated-contributions` is only a pointer)
- Core rules (quote short): AI-1 human in the loop; AI-2 read and review all AI output before requesting review; AI-3 you are the author and accountable; AI-4 able to answer questions; AI-5 start small.
- Disclosure: AI-7 label substantial tool-generated content in PR description or commit (give the example trailer from policy.md line for AI-7, verify exact text before copying).
- PR text: AI-9 write PR descriptions yourself (motivation, approach, impact, open questions).
- Banned: AI-10 autonomous agents (e.g. @claude), AI-11 unreviewed auto-review bots, AI-13 AI for good-first-issues. Acceptable: AI-12 reviewed docs.
- Extractive contributions: AI-14, golden rule AI-15, AI-16 shrink or improve usefulness.
- Consequences: AI-18 canned response, AI-19 `extractive` label, AI-20 escalation to lock. AI-21 copyright.
- Link the survey evidence to these: items in Group 4 (AI use and reviewer burden), plus an internal pre-submit gate list: "can I explain every line", "did I run it on a real codebase myself", "did I strip generated comments/boilerplate".

## Build notes for the writer step
- 48 items, 10 groups. Group order by score: Scope 70.3, False positives 65.0, Fix-its 63.1, AI 62.6, Matcher 61.5, Naming 60.0, Options 57.7, Tests 54.6, Diagnostics+Docs (merged, ~53.5), Process+Style (merged, ~50). Do not show numeric scores to readers beyond a High/Medium/Low tag (thresholds High>=62, Medium>=45); keep numbers in the raw/appendix file.
- Items below 45 (g-49, g-58, g-12, g-47, g-45, g-36, style/process mechanical clusters) are kept only because they are cheap-to-check "mechanical" boxes; render them as a compact sub-list "Mechanical checks" within their group rather than full items.
- Refs: generated automatically (top-severity per distinct PR, then merged-by-regular, then a closed-unmerged example); the same PR comment can appear under two items (e.g. #183384 in items 2-4), the writer should swap the duplicate for another ref from clusters.json for that cluster when a distinct one exists. All URLs are verbatim from clusters.json, 0 unmatched.
- Keep raw files (user request 3): do not delete clusters*.json, scores.json, analysis-*.md, policy.md; link them in an appendix.
- Reviewer weighting: blocking (CHANGES_REQUESTED) is only 10% of ref severity; rejection language and closed-unmerged outcome dominate.
