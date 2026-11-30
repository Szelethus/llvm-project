# Analysis fragment 1 (shard-1: 30 PRs)

Raw catalog; references link to individual review comments. `[REGULAR]` marks regular reviewers per reviewers.json.

## 1. Check naming, module placement, aliases

### Pick the check name and module by primary purpose; modernize vs readability vs performance is debated, so justify placement

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1812758452) — @PiotrZSL **[REGULAR]** — Name 'startswith' too narrow if ends_with also supported; suggests modernize-use-starts-ends-with
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1812801402) — @PiotrZSL **[REGULAR]** — Suggests readability instead of modernize since otherwise all checks become modernize
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1812900777) — @PiotrZSL **[REGULAR]** — Performance category is fine, go ahead
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1822947291) — @EugeneZelenko **[REGULAR]** — modernize is a better fit for the check
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1823155887) — @PiotrZSL **[REGULAR]** — modernize overlaps other categories; lacks tags/aliases so categories are fuzzy
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1823313251) — @EugeneZelenko **[REGULAR]** — modernize historically meant migration to newer C++ features, primary purpose trumps perf/readability
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1834527021) — @carlosgalvezp **[REGULAR]** — Either modernize or readability suitable; performance can be negligible
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451677555) — @PiotrZSL **[REGULAR]** — Still thinks this should be a modernize check
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1830651646) — @PiotrZSL **[REGULAR]** — Should be modernize since main purpose is to change code, but not a blocker
- [PR #210548 (open)](https://github.com/llvm/llvm-project/pull/210548#pullrequestreview-4731023902) — @EugeneZelenko **[REGULAR]** — Should be in portability module
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496419099) — @PiotrZSL **[REGULAR]** — Name should be narrowed to crtp+constructor, e.g. bugprone-crtp-public-constructor
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496515345) — @isuckatcs — Author proposes bugprone-crtp-constructor-accessibility; renamed later
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496602493) — @PiotrZSL **[REGULAR]** — Reviewer accepts proposed name
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499334022) — @whisperity **[REGULAR]** — Name/header description 'too generic'
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1511555657) — @isuckatcs — Renamer script ignores character count (rename tooling caveat)
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2035200868) — @PiotrZSL **[REGULAR]** — Wrong/too generic check name; maybe readability-unnecessary-external-linkage or performance
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2090576460) — @EugeneZelenko **[REGULAR]** — Suggests readability-use-static
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2090713846) — @carlosgalvezp **[REGULAR]** — Not readability but misc; proposes misc-use-internal-linkage
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1589994759) — @EugeneZelenko **[REGULAR]** — Keep alphabetical order in release notes after rename
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666910706) — @njames93 — Base utils::UseRangesCheck already requires C++11
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#pullrequestreview-3409104291) — @vbvictor **[REGULAR]** — Purely readability; keep bugprone for patterns that almost certainly have a bug
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2470073656) — @vbvictor **[REGULAR]** — Leaning readability; no modernize value in it
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#pullrequestreview-3415511269) — @localspook **[REGULAR]** — No strong opinion but agree on message and category before merging
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#issuecomment-3488195349) — @vbvictor **[REGULAR]** — LLVM-specific guideline has caveats; start small rather than an llvm-* check
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2470192990) — @vbvictor **[REGULAR]** — Propose merging braced-list checks into one readability check
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2470192433) — @localspook **[REGULAR]** — Reasoning for readability placement of redundant-typename
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#issuecomment-3506107452) — @capitan-davide — Author renamed to readability-*
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514157795) — @vbvictor **[REGULAR]** — Consider options for boost::string_view in C++11/14
- [PR #157285 (merged)](https://github.com/llvm/llvm-project/pull/157285#issuecomment-3262614257) — @carlosgalvezp **[REGULAR]** — Commit title misleading; direction of alias (bugprone to cert) unclear
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#pullrequestreview-3400497231) — @vbvictor **[REGULAR]** — Name should preserve meaning of the CERT rule: bugprone-default-operator-new-on-overaligned-type
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#issuecomment-3471428210) — @zeyi2 **[REGULAR]** — Author renames per reviewer
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#discussion_r2483762242) — @vbvictor **[REGULAR]** — Place list.rst entry alphabetically; wants automation
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#pullrequestreview-3733020991) — @vbvictor **[REGULAR]** — Confused by check name; suggests bugprone-exception-unsafe-functions
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#issuecomment-3861601946) — @balazske — Author explains name: finds explicit throw-allowed marking, not unsafe functions
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#pullrequestreview-3765124166) — @vbvictor **[REGULAR]** — After explanation, name makes sense; approves
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#issuecomment-3980330009) — @unterumarmung **[REGULAR]** — Would put it under modernize; similar to modernize-return-braced-init-list
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#issuecomment-3980353311) — @vbvictor **[REGULAR]** — Stayed in misc for different benefits; may move to modernize
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4101670325) — @EugeneZelenko **[REGULAR]** — Suggests generic name bugprone-unsafe-api-functions-calls
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4106154496) — @mkindahl — Renamed; unclear if api implies C API; mentions POSIX calls
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#pullrequestreview-4634578273) — @zwuis **[REGULAR]** — Name modernize-unused-variables to support more cases; default fix-it as maybe_unused
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#issuecomment-5092767521) — @vbvictor **[REGULAR]** — Happy with modernize-unused-variables naming; different fix-its
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#issuecomment-4893625250) — @zwuis **[REGULAR]** — Name direction is long-term, other reviewers may differ
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3537139148) — @EugeneZelenko **[REGULAR]** — Title underline must match check name length
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#issuecomment-4024363596) — @serge-sans-paille — Name chosen for future <bit> functionality
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2971614335) — @EugeneZelenko **[REGULAR]** — Rst title must match renamed check
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2971615152) — @EugeneZelenko **[REGULAR]** — General one-sentence description; section per function family
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#pullrequestreview-3705307150) — @zeyi2 **[REGULAR]** — Code LGTM; wait for other reviewers

### Name the check with a verb-phrase that matches what it does and scope (include use-/replace- naming, no vague CamelCase mismatches)

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449268998) — @PiotrZSL **[REGULAR]** — Name should be readability-use-min-max / use-std-min-max / modernize-use-min-max
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449265343) — @EugeneZelenko **[REGULAR]** — Suggests readability-conditional-to-std-min-max naming consistency
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449262519) — @EugeneZelenko **[REGULAR]** — Class identifier ConditionalToStdMinMaxCheck more readable than Conditionaltostdminmax
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1861556289) — @PiotrZSL **[REGULAR]** — Wonders whether std is needed in name; maybe just use-min-max
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#pullrequestreview-1773628211) — @PiotrZSL **[REGULAR]** — Suggests broader name modernize-use-std-copy-fill and covering memset too
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1812795643) — @PiotrZSL **[REGULAR]** — Maybe modernize-use-starts-ends-with

### Register the check consistently: sorted in module, CMakeLists.txt, release notes, list.rst

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459061209) — @5chmidti **[REGULAR]** — Sort registration alphabetically in module, as in CMakeLists.txt
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459065777) — @5chmidti **[REGULAR]** — list.rst entry must be sorted alphabetically
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414153382) — @PiotrZSL **[REGULAR]** — Duplicated file in CMakeLists.txt, remove
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414159671) — @PiotrZSL **[REGULAR]** — Duplicated check in list.rst, remove
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374586) — @PiotrZSL **[REGULAR]** — Wrong check link in list.rst; use add_new_check.py
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374657) — @PiotrZSL **[REGULAR]** — Wrong check name in list.rst
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446474565) — @PiotrZSL **[REGULAR]** — list.rst incorrectly rebased; run add_new_check.py --update-docs to regenerate
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1451678277) — @PiotrZSL **[REGULAR]** — Remove trailing comma in list.rst entry
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2466730524) — @localspook **[REGULAR]** — add_check.py got overzealous in list.rst entry; verify generated list.rst
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2467197715) — @vbvictor **[REGULAR]** — Script bug should be fixed by #159927; maybe old script used

### Generate the check skeleton with add_new_check.py instead of hand-writing registration

- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374586) — @PiotrZSL **[REGULAR]** — Asks if add_new_check.py was used because list link was wrong
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446474565) — @PiotrZSL **[REGULAR]** — Run add_new_check.py --update-docs to regenerate list.rst
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1394403255) — @nicovank **[REGULAR]** — Author suggests adding isLanguageVersionSupported to the add_new_check template

### Do not provide a fix-it column in list.rst when check provides no fixes

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414160049) — @PiotrZSL **[REGULAR]** — Remove 'Yes' from list.rst and do not provide fixes for this check

### Check whether alias/rename direction and release-notes placement are clear for renamed checks

- [PR #157285 (merged)](https://github.com/llvm/llvm-project/pull/157285#discussion_r2327913645) — @EugeneZelenko **[REGULAR]** — Opposite is true per implementation; maybe entry in renamed checks
- [PR #157285 (merged)](https://github.com/llvm/llvm-project/pull/157285#discussion_r2328114230) — @vbvictor **[REGULAR]** — New wording points out original cert check is not deleted
- [PR #157285 (merged)](https://github.com/llvm/llvm-project/pull/157285#issuecomment-3262880412) — @vbvictor **[REGULAR]** — Rename wording chosen to be clear
- [PR #157285 (merged)](https://github.com/llvm/llvm-project/pull/157285#discussion_r2327911993) — @EugeneZelenko **[REGULAR]** — Title underline length must match for renamed rst
- [PR #157285 (merged)](https://github.com/llvm/llvm-project/pull/157285#discussion_r2327890226) — @vbvictor **[REGULAR]** — Header mostly copy-paste of old check; say so in review
- [PR #157285 (merged)](https://github.com/llvm/llvm-project/pull/157285#discussion_r2327892375) — @vbvictor **[REGULAR]** — Doc is copy-paste of previous err34-c.rst
- [PR #157285 (merged)](https://github.com/llvm/llvm-project/pull/157285#issuecomment-3262947385) — @vbvictor **[REGULAR]** — Tracking issue created for related renames
- [PR #157285 (merged)](https://github.com/llvm/llvm-project/pull/157285#pullrequestreview-3194552088) — @carlosgalvezp **[REGULAR]** — LGTM on rename
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#pullrequestreview-3407567777) — @vbvictor **[REGULAR]** — Needs small touches on docs and tests

## 2. Belongs in clang-tidy vs static analyzer vs compiler warning (scope/need/duplication of existing checks)

### Check whether an existing check already covers the case (look for options/overlap) before proposing a new check

- [PR #152970 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/152970#issuecomment-3173808830) — @vbvictor **[REGULAR]** — performance-for-range-copy has WarnOnAllAutoCopies option, is that what you want?
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1812801402) — @PiotrZSL **[REGULAR]** — We already have readability-container-contains; unclear how it applies to std::string
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1822894259) — @nicovank **[REGULAR]** — Author mirrors readability-container-contains macro handling
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2090076571) — @firewave **[REGULAR]** — Isn't this already covered by -Wmissing-prototypes?
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2090088712) — @PiotrZSL **[REGULAR]** — Not covered: -Wmissing-prototypes silent when declaration and definition both in .cpp
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#pullrequestreview-3227806404) — @HerrCai0907 **[REGULAR]** — Differences from modernize-pass-by-value? Essentially similar
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#issuecomment-3296641885) — @segoon — Author distinguishes last-usage move from pass-by-value
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#issuecomment-2871995564) — @firewave **[REGULAR]** — See also existing issues for the idea
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2467202857) — @vbvictor **[REGULAR]** — Already have modernize-return-braced-init-list for similar things
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#pullrequestreview-3409104291) — @vbvictor **[REGULAR]** — readability-misleading-indentation already catches likely-bug brace cases
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#issuecomment-3488195349) — @vbvictor **[REGULAR]** — clang-format RemoveBracesLLVM implements part of it
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#issuecomment-3517165681) — @vbvictor **[REGULAR]** — Conflicts with performance-move-const-arg on const& params
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3643541334) — @Spixmaster — Request for if constexpr extension
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2775136728) — @balazske — Complement of bugprone-exception-escape; documents relationship
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705483400) — @NagyDonat **[REGULAR]** — Docs of complementary checks should link to each other
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2773330777) — @vbvictor **[REGULAR]** — What about functions without explicit exception spec?
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705374091) — @balazske — Text copied from exception-escape docs
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535203864) — @vbvictor **[REGULAR]** — Compare performance against other checks via profiling
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2869224837) — @vbvictor **[REGULAR]** — Doc: correspond to C++ Core Guidelines rule
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#issuecomment-3980342834) — @vbvictor **[REGULAR]** — Existing return-braced-init-list has init-list bug
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#issuecomment-4024579655) — @localspook **[REGULAR]** — Future extension: bitset count to popcount
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#pullrequestreview-3917181600) — @localspook **[REGULAR]** — Future extension for C23 stdbit.h
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2910550954) — @zwuis **[REGULAR]** — Extend matcher like PositiveComparison in readability-container-contains

### Check whether the compiler already has an attribute/warning that does the job before adding a check

- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#issuecomment-5065628009) — @zwuis **[REGULAR]** — Points to warn_unused attribute as the existing mechanism
- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#pullrequestreview-4769418939) — @EugeneZelenko **[REGULAR]** — Maybe Clang diagnostics should be extended instead of a tidy check
- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#issuecomment-5070597723) — @steakhal — Author closes PR in favour of alternative after warn_unused suggestion
- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#issuecomment-5062413344) — @steakhal — Author admits niche use case, fine if it does not pull its weight
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2090076571) — @firewave **[REGULAR]** — Asks if compiler warning covers it
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2090088712) — @PiotrZSL **[REGULAR]** — Explains the gap versus -Wmissing-prototypes

### Clang-tidy cannot do runtime or dataflow reasoning cheaply; point to static analyzer when path-sensitivity is needed

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-2971364517) — @vbvictor **[REGULAR]** — Modelling assert(use_count()==1) is hard in clang-tidy; analyzer has assert modelling
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-2569570883) — @pizzud — Author: use_count()==1 is runtime check needing dataflow
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-2564824819) — @denzor200 **[REGULAR]** — Suggests staying silent for use_count()==1
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-2569913443) — @denzor200 **[REGULAR]** — Suggests detecting assert(use_count()==1) preceding line
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2265256389) — @whisperity **[REGULAR]** — Aliasing of begin/end across symbols; mention analyzer iterator checkers in docs
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4164493558) — @localspook **[REGULAR]** — Flow-based safe-use detection suggests Clang Static Analyzer
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#pullrequestreview-4022811978) — @vbvictor **[REGULAR]** — Check has false positives when buffer is used safely; need safe-usage analysis
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4157750927) — @mkindahl — Author argues NOLINT is enough for rare safe cases
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3800193323) — @kuhar — auto handling impossible without resolved types

### Explain why a niche check is worth the maintenance cost

- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#issuecomment-5062400935) — @steakhal — Author notes check already found two real bugs

### Search for similar upstream checks or other-language linter (pylint) when proposing a new check

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457663741) — @11happy — Author cites pylint consider-using-min-builtin as reference

### Be sure the 'bug' is really a bug: legitimate designs (non-constructible base, noncopyable) must not be flagged

- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496389288) — @PiotrZSL **[REGULAR]** — Not a bug; someone may want class not constructible, e.g. boost::noncopyable
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496611511) — @PiotrZSL **[REGULAR]** — Private constructor may be intentional (factory, static methods); do not nag about friend
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496607105) — @PiotrZSL **[REGULAR]** — Some projects consider friend too invasive or forbid it
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#pullrequestreview-1891380085) — @PiotrZSL **[REGULAR]** — Not a fan of friends; exposes private members to derived class
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499347837) — @whisperity **[REGULAR]** — Protected constructor legit in hierarchies mixing CRTP and non-CRTP
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496382301) — @PiotrZSL **[REGULAR]** — Fix gives access to all private members, not only constructor

### Mention related Static Analyzer checkers in documentation when they overlap

- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2265256389) — @whisperity **[REGULAR]** — Docs should mention CSA iterator checkers which model ranges path-sensitively

### Look at earlier attempts (Phabricator reviews) for tests and design when re-implementing a check

- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#pullrequestreview-2858106146) — @vbvictor **[REGULAR]** — Check all test cases of previous attempt D137205 are covered; otherwise document Limitations
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2100563001) — @vbvictor **[REGULAR]** — Look at D137205 for reference on describing when check fires
- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#issuecomment-3152641715) — @kazutakahirata — Downstream user warns changing std::sort to llvm::sort changes tie order and breaks tests

### Check the policy for new llvm-* checks: top-level .clang-tidy enables all llvm-* checks

- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3808338763) — @kuhar — Asks if cleanup PR is expected for new llvm-* checks
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3808469718) — @EugeneZelenko **[REGULAR]** — Suggests disabling the new check in top-level .clang-tidy before merging then fix per subproject
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3812260832) — @EugeneZelenko **[REGULAR]** — Better fix warnings first
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3813952412) — @kuhar — Author fixed across llvm, clang, mlir, flang then landed
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3812227355) — @kuhar — Posted gist of LLVM warnings

## 3. False positives and real-world validation on large codebases

### Run the check over LLVM (or another large codebase) and report findings and false positives in the PR

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1836822778) — @PiotrZSL **[REGULAR]** — Ran on LLVM: 3 issues, no false positives
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1904971117) — @felix642 — Running on LLVM revealed a clang-tidy crash
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1836650719) — @felix642 — Ran on llvm project, found invalid fix with vector value_type
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462796887) — @PiotrZSL **[REGULAR]** — Problem visible in LLVM: unsigned char/unsigned int std::min template arg changes semantics
- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#issuecomment-5062400935) — @steakhal — Author reports check already found two real bugs
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1812781342) — @firewave **[REGULAR]** — Contributors want to evaluate performance impact of rewrites on real code
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#pullrequestreview-1898978940) — @PiotrZSL **[REGULAR]** — Needs to be run on existing code base like llvm
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#issuecomment-1970246476) — @isuckatcs — Author ran on LLVM/Clang/Clang-Tidy; 33 warnings listed with analysis
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#pullrequestreview-1914519548) — @PiotrZSL **[REGULAR]** — Fine to merge and fix in follow-up PR so others test it
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501133178) — @isuckatcs — Path-sensitive analysis would be needed; document as limitation
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2039736953) — @5chmidti **[REGULAR]** — Nice, looks like few instances of the issue in LLVM too
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2108552731) — @PiotrZSL **[REGULAR]** — Reviewer ran similar check on own project: 1000+ issues; quick static fix worked mostly
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2254227192) — @njames93 — Ran on llvm and clang, posted gist; analysed intentional out-of-bounds slices
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#pullrequestreview-2202288399) — @5chmidti **[REGULAR]** — Reviewer has not yet run check on code bases
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2256309861) — @5chmidti **[REGULAR]** — Reviewer: log shows check works well; integral begin/end still bugprone
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#issuecomment-3517165681) — @vbvictor **[REGULAR]** — Ran on clang-tidy itself; found check ignores existing std::move and conflicts with move-const-arg
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#pullrequestreview-3559916450) — @vbvictor **[REGULAR]** — Did you run on codebases? Suggested run-clang-tidy command on LLVM
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2506352970) — @capitan-davide — Author ran on clang+clang-tools-extra: 6013 findings, no crashes
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#issuecomment-3689301164) — @capitan-davide — Author reports matches look correct, attaches patch
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777861521) — @5chmidti **[REGULAR]** — Reviewer tests partial specializations on godbolt
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#pullrequestreview-3447968833) — @vbvictor **[REGULAR]** — Complex check under-tested; think of more edge cases
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3387580257) — @5chmidti **[REGULAR]** — Author ran on VTK and found a duplicate constexpr issue
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3580927928) — @Jens0mat — User waits to test the check
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-6195779247) — @seanm — Asks for rebase so people can test more easily
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2539947975) — @denzor200 **[REGULAR]** — Author profiles check over clang-tidy dir: not slow
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535203864) — @vbvictor **[REGULAR]** — Use --enable-check-profiling; memoize if among slowest
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3807831941) — @EugeneZelenko **[REGULAR]** — Did you run this over LLVM code base?
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3808328702) — @EugeneZelenko **[REGULAR]** — How about rest of LLVM to estimate cleanup effort?
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3808324324) — @kuhar — Yes, see PR description
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3812227355) — @kuhar — Gist of LLVM warnings
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#issuecomment-5092767521) — @vbvictor **[REGULAR]** — Test on some projects to find FP/FN/crashes; add template tests
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4164493558) — @localspook **[REGULAR]** — Reviewer ran check on local repos; wants bug-rate evidence
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2906546460) — @vbvictor **[REGULAR]** — List covered cases so bug vs feature is clear

### Guard against over-broad matchers (hasDescendant, unaryOperator) that match unrelated code

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414916734) — @PiotrZSL **[REGULAR]** — unaryOperator too wide: would match std::move(*a) on a raw pointer
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446482125) — @PiotrZSL **[REGULAR]** — hasDescendant could cause false positives when used as a function argument
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1709021636) — @PiotrZSL **[REGULAR]** — hasDescendant would match std::move(*getSomething(obj, shared_ptr_obj))
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#pullrequestreview-2227296382) — @PiotrZSL **[REGULAR]** — Matchers need simplification: hasDescendant and declRefExpr need to go
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1451679345) — @PiotrZSL **[REGULAR]** — Nested call expression std::move(getSomething(y).field) could false-positive
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-2993722226) — @vbvictor **[REGULAR]** — Reviewer shows diff eliminating hasDescendant using on(hasType(...))
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#pullrequestreview-2972689944) — @vbvictor **[REGULAR]** — Try to eliminate second hasDescendant(declRefExpr()) too
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457674291) — @felix642 — Fairly certain matcher flags code it should not; add a negative test
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462103210) — @PiotrZSL **[REGULAR]** — unless(hasAncestor(ifStmt())) blocks valid nested else-if cases
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1587300506) — @PiotrZSL **[REGULAR]** — Reviewer shares complete matcher with many exclusions from a private check
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2254227192) — @njames93 — Classes with begin/end returning non-iterators (integral) may false-positive
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667095756) — @5chmidti **[REGULAR]** — Add argumentCountIs(0) to avoid uncompilable code for special begin-like members

### Test that a check does not warn on code where both branches/variables differ (negative cases)

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457535588) — @felix642 — Add test with if/else assigning different variables
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457636872) — @felix642 — Add test where if body has extra statements and must not be flagged
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1461133051) — @felix642 — Add test for if / else-if chain that must not be flagged
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1900609183) — @5chmidti **[REGULAR]** — Reviewer verified claimed behaviour by adding case; check did not behave as author stated

### Handle checks matching nodes inside inheritance hierarchies (class inherits from std type)

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1463966276) — @pizzud — Author finds types inheriting from shared_ptr base not caught
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1981309710) — @PiotrZSL **[REGULAR]** — Reviewer asks about progress
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1981459000) — @PiotrZSL **[REGULAR]** — Use hasType instead of ofClass to solve base-class issue
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1712267640) — @pizzud — Author explains implementation inherits get() from __shared_ptr in libstdc++
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395300564) — @PiotrZSL **[REGULAR]** — std::string-derived classes will not match; use callee(cxxMethodDecl(ofClass(...)))

### Handle types that are aliases/typedefs/references of the target type

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414926222) — @PiotrZSL **[REGULAR]** — Handle typedef to shared_ptr (canonical type) and reference to shared_ptr
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468501491) — @felix642 — Compare canonical types; typedef myInt* vs int* flagged as different
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1467193433) — @felix642 — float vs const float considered different types; strip qualifiers
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468916237) — @PiotrZSL **[REGULAR]** — Compare getCanonicalType().getNonReferenceType().getUnqualifiedType() instead of overengineering
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1847880427) — @PiotrZSL **[REGULAR]** — Multi-level typedef size_type; add test with custom size_type alias
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460638935) — @5chmidti **[REGULAR]** — Do not use canonical type in fix; use the type the user wrote

### Support or explicitly skip dependent types/templates

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#pullrequestreview-1645313885) — @5chmidti **[REGULAR]** — Type-dependent shared_ptr<T> not handled: UnresolvedLookupExpr and UnaryOperator
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1838775631) — @5chmidti **[REGULAR]** — Hint: search other checks for unresolvedLookupExpr and OverloadExpr::decls
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414926222) — @PiotrZSL **[REGULAR]** — Detailed AST for dependent call: callExpr(callee(unresolvedLookupExpr()))
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1467192453) — @felix642 — Dependent types: no implicit cast, canonical type of nothing invalid; skip warning
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1469110143) — @PiotrZSL **[REGULAR]** — Try unless(isTypeDependent()) matcher
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496424903) — @PiotrZSL **[REGULAR]** — Missing test with template<typename T1, typename T2>
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496603936) — @PiotrZSL **[REGULAR]** — Add test with variadic templates
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501181524) — @PiotrZSL **[REGULAR]** — Exclude classes where Derived is passed as variadic template instead of warning
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501093246) — @isuckatcs — Author unsure how variadic works; adds test to confirm no crash

### Do not warn when exact semantics differ (integer promotion, narrowing, signedness)

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449273945) — @PiotrZSL **[REGULAR]** — int vs short: std::min template argument may need to be explicit
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460606338) — @felix642 — Different types makes template deduction fail; produce std::max<int>
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462796887) — @PiotrZSL **[REGULAR]** — unsigned char vs unsigned int: std::min<unsigned char> changes meaning; use wider type
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#pullrequestreview-1805693193) — @PiotrZSL **[REGULAR]** — Worries about integer overflow issues when converting casts to literals
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460637491) — @felix642 — Only specify the template type if compiler cannot deduce it
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1836650719) — @felix642 — a[0] value_type vs int yields invalid std::max<value_type>

### Do not warn when removing code may drop side effects (function calls evaluated twice)

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1452803928) — @felix642 — If bar() has side effects, fix calls it once instead of twice
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449279986) — @PiotrZSL **[REGULAR]** — Expression-independent comparison needed e.g. x+y < z
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451677150) — @PiotrZSL **[REGULAR]** — Compare expressions with areStatementsIdentical instead of strings
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458039838) — @PiotrZSL **[REGULAR]** — Use isStatementIdenticalToBoundNode in matcher
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1900609183) — @5chmidti **[REGULAR]** — Reviewer retests author's claim on equal-LHS else-branch

### Consider that matching deliberately in headers/templates can matter for real-world coverage

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414631684) — @pizzud — Author says IgnoreUnlessSpelledInSource was warned against since it skips headers
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414915743) — @PiotrZSL **[REGULAR]** — Reviewer clarifies: it matches headers, only skips implicit code like instantiations

### Document limitations that need path-sensitive analysis instead of trying to detect them

- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501133178) — @isuckatcs — Add example to docs as limitation
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501118908) — @isuckatcs — Doc must explain why pattern is bad

### Prefer false negatives over false positives for corner cases

- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1629617441) — @HerrCai0907 **[REGULAR]** — Tolerate false negatives instead of false positives; check all redecls in main file
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1599314076) — @HerrCai0907 **[REGULAR]** — Keeps conservative to avoid false positives
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1612597418) — @HerrCai0907 **[REGULAR]** — No warning for header definitions; adding static in header is dangerous (static locals)
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2119249012) — @vbvictor **[REGULAR]** — Strongly opposes known false positives; better false negatives
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2119391790) — @vbvictor **[REGULAR]** — Skip cases rather than false positives; long functions make FPs hard to verify
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2119368095) — @segoon — Author: skipping every reference binding loses too many cases
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2119631600) — @Febbe — Compromise: option disabled by default; no auto-fix for risky cases
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2137931790) — @vbvictor **[REGULAR]** — Suggests StrictMode option
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2349329732) — @segoon — Author adds StrictMode
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2389009291) — @vbvictor **[REGULAR]** — Reviewer admits semantic of StrictMode inverted in earlier advice

### Think about unusual project layouts (unity builds, .inc/.cpp includes, header-as-main-file)

- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2035200868) — @PiotrZSL **[REGULAR]** — Add support for unity builds, isInMainFile not sufficient
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2090030933) — @HerrCai0907 **[REGULAR]** — Unity build is project decision; option for extensions
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2090089480) — @PiotrZSL **[REGULAR]** — Clang-tidy already has such options, just use them
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1608826382) — @PiotrZSL **[REGULAR]** — Two use cases: header as main file and unity cpp
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1617834631) — @PiotrZSL **[REGULAR]** — Still won't work for unity files
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1625677971) — @PiotrZSL **[REGULAR]** — Source files included from main should be treated as main
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1627060553) — @PiotrZSL **[REGULAR]** — Use source file extension config rather than header
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2053419797) — @PiotrZSL **[REGULAR]** — Missing proper handling of unity files
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2039736953) — @5chmidti **[REGULAR]** — Points to google-global-names-in-headers that handles file extensions
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1598881700) — @PiotrZSL **[REGULAR]** — isSpellingLocInFile with source/header extensions
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1629378031) — @PiotrZSL **[REGULAR]** — Use isSpellingLocInHeaderFile or add isSpellingLocInSourceFile
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1629275741) — @HerrCai0907 **[REGULAR]** — Author proposes tracking include chain
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1629627321) — @HerrCai0907 **[REGULAR]** — Recursive search due to macro/inc patterns widely used in llvm-project
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3387580257) — @5chmidti **[REGULAR]** — On VTK: constexpr added to primary template for each specialization
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3663066768) — @zwuis **[REGULAR]** — Fix-it should not add constexpr to primary template when specialization is changed

### Check that begin/end style members are really iterators and handle special members

- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667095756) — @5chmidti **[REGULAR]** — Narrow method decl with argument count
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667243182) — @njames93 — Author asks how it plays with C++23 deducing this
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2265256389) — @whisperity **[REGULAR]** — V.begin() vs V2.end() reference alias case
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r2161698873) — @denzor200 **[REGULAR]** — Add test: begin(get_data())/end(get_data()) should warn

### Do not capture local variables in static lambdas; crashes appeared after merge

- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#issuecomment-2394769636) — @HighCommander4 — New boost-use-ranges check is crashy in clangd
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#issuecomment-2394920846) — @hia3 — Crash likely from local variable captured in static lambda
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#issuecomment-2395305490) — @HighCommander4 — Fix posted in follow-up PR

### Consider what the standard says (explicit vs partial specialization) before claiming semantics

- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777840137) — @isuckatcs — Cites standard on explicit specialization member instantiation
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777785587) — @5chmidti **[REGULAR]** — Only ignore full specializations; partial still templates
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777851756) — @5chmidti **[REGULAR]** — Reviewer concedes after standard quote
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777874136) — @5chmidti **[REGULAR]** — Reviewer corrects own understanding

### Do not make recommendations that may break code semantics like std::sort -> llvm::sort

- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#issuecomment-3153884385) — @vbvictor **[REGULAR]** — Author removed std::sort from check in favour of stable_sort

### Cover tricky C++ semantics (virtual bases, anonymous unions, deleted functions, null statements)

- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2422368955) — @zwuis **[REGULAR]** — Virtual base class constructors: use getNumVBases
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#pullrequestreview-3326435688) — @zwuis **[REGULAR]** — Add tests with anonymous union members and constructors
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3663066768) — @zwuis **[REGULAR]** — Still missing tests; fix-it must not touch primary template
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418596254) — @zwuis **[REGULAR]** — Do not suggest constexpr on = delete functions
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2578976373) — @5chmidti **[REGULAR]** — Author adds isDeleted to matcher
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418571651) — @zwuis **[REGULAR]** — Null statements allowed in C++11 constexpr
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2422373805) — @HerrCai0907 **[REGULAR]** — C++20 supports more constexpr; condition reversed?
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#pullrequestreview-3337601076) — @shafik — Will it recommend constexpr for arrays and globals?
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3609051328) — @5chmidti **[REGULAR]** — Author explains global/array handling with tests
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2586729247) — @5chmidti **[REGULAR]** — Pre-C++23 static var inside constexpr function can't be constexpr
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624806467) — @localspook **[REGULAR]** — Missing return true: CXXRecordDecl path never returns true
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624756006) — @localspook **[REGULAR]** — Can base and member initializer both be true?
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624770348) — @localspook **[REGULAR]** — Redundant isLiteralType test above
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624847263) — @localspook **[REGULAR]** — Is there an implicit variable declaration?
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418603049) — @zwuis **[REGULAR]** — *this already captured with default &
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2422367528) — @zwuis **[REGULAR]** — Function try blocks already handled

### Handle signedness/types: only unsigned integers for bit idioms

- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2907125681) — @vbvictor **[REGULAR]** — Add negative cases with signed, different variables
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2908466729) — @serge-sans-paille — One macro expansion matching does not mean others will
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2909880568) — @vbvictor **[REGULAR]** — Add more near-miss expressions as negatives
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2906882182) — @zwuis **[REGULAR]** — Matcher matches v-1 and 1-v

### Do not misfire on valid code; check implicit-vs-explicit semantic difference

- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2869282933) — @unterumarmung **[REGULAR]** — Should std::string("hello") be converted?
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2869295749) — @vbvictor **[REGULAR]** — Excluded because of initializer_list constructor
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2875149359) — @5chmidti **[REGULAR]** — Fix-it applied by --fix may introduce compile errors; guard or attach fix to note
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r3220151167) — @localspook **[REGULAR]** — Misses PLE in member initializer lists
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r3220213852) — @vbvictor **[REGULAR]** — Reviewer will try single matcher
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r3221850581) — @localspook **[REGULAR]** — Generalise with cxxConstructExpr(isListInitialization())
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r3221714021) — @localspook **[REGULAR]** — Default args at end; use subspan not new vector
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r3217751315) — @vbvictor **[REGULAR]** — Most were ok, one left AS_IS

## 4. Options and configurability

### Prefer no option unless there is a real need; do not add options for constants like headers

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1452796235) — @felix642 — No option needed: std::min/max header <algorithm> will not change
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1452634463) — @PiotrZSL **[REGULAR]** — No need for option with header name; copy IncludeInserter from InitVariablesCheck
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458037360) — @PiotrZSL **[REGULAR]** — Remove AlgorithmHeader option or store it; would remove
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460621977) — @PiotrZSL **[REGULAR]** — Remove AlgorithmHeader, not needed
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460623680) — @felix642 — Still thinks the option should not exist
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514157795) — @vbvictor **[REGULAR]** — Need an option for other non-owning containers
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2869233375) — @vbvictor **[REGULAR]** — Make option for each matcher since guideline only covers declarations

### Initialize every option member in the constructor and store it in storeOptions

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460113404) — @felix642 — Missing initialization of AlgorithmHeader field
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460614835) — @felix642 — Variable not even present in the snippet so likely not initialized
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460623680) — @felix642 — Initialize in constructor and store in storeOptions; Options.get vs getLocalOrGlobal
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421366029) — @PiotrZSL **[REGULAR]** — IncludeStyle is uninitialized
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421370056) — @PiotrZSL **[REGULAR]** — Won't work because IncludeStyle is not initialized

### Use IncludeInserter with IncludeStyle option correctly (one inserter, registered via registerPPCallbacks)

- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421365786) — @PiotrZSL **[REGULAR]** — Why create 2 IncludeInserters? only one
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421369951) — @PiotrZSL **[REGULAR]** — Why create separate inserter?
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1892409995) — @11happy — Author asked which check inserts includes
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451677297) — @PiotrZSL **[REGULAR]** — Fix is incomplete: add <algorithm> include if missing
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1816297715) — @EugeneZelenko **[REGULAR]** — Check should add #include <algorithm> if not included
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449272352) — @PiotrZSL **[REGULAR]** — Test that include <algorithm> is added if missing

### Configurable class lists should use matchesAnyListedName (regex support) and support common alternatives

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446486285) — @PiotrZSL **[REGULAR]** — matchesAnyListedName supports regexes; move into AST_MATCHER_P
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414147381) — @PiotrZSL **[REGULAR]** — Consider ::std::shared_ptr and boost shared_ptr
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1633759435) — @PiotrZSL **[REGULAR]** — Add boost::shared_ptr to the list
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1633760310) — @PiotrZSL **[REGULAR]** — Also add ::std::forward with hasAnyName
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414631658) — @pizzud — Author questions whether boost is still worth supporting
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2160108333) — @vbvictor **[REGULAR]** — Boost has ::boost::shared_ptr, not shared_pointer (docs typo in option default)
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1693686162) — @EugeneZelenko **[REGULAR]** — Suggestion for option default docs formatting
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397149907) — @nicovank **[REGULAR]** — Author considers option OrderedStartsWithFunctions for configurable function names

### Add an IgnoreMacros option when matches can occur inside macros

- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442720503) — @PiotrZSL **[REGULAR]** — Add option IgnoreMacros to handle macros

### Document the option default exactly as implemented

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446477427) — @PiotrZSL **[REGULAR]** — Default is `::std::shared_ptr` — fix docs
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1338055369) — @EugeneZelenko **[REGULAR]** — Default is `std::shared_ptr` wording
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2145899427) — @EugeneZelenko **[REGULAR]** — Use `.. option :: SharedPointerClasses` directive form in rst
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2848113280) — @EugeneZelenko **[REGULAR]** — Docs: Default is `true`
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2420324585) — @EugeneZelenko **[REGULAR]** — Option name and value in single back-ticks, not double
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2420389237) — @EugeneZelenko **[REGULAR]** — Doc wording for ConservativeLiteralType option
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2422370183) — @HerrCai0907 **[REGULAR]** — Doc example confuses how to make NonLiteral constexpr
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418028022) — @EugeneZelenko **[REGULAR]** — Doc option reference formatting

### Consider an option when two reasonable behaviours exist (ternary handling)

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457804297) — @felix642 — Suggests option such as DiagnoseTernaryOperators to enable/disable

### Offer an option when two reasonable fix policies exist

- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496422312) — @PiotrZSL **[REGULAR]** — Option to choose protected constructor or private + friend
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496518469) — @isuckatcs — Author argues protected is still bugprone; not an option
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2090713846) — @carlosgalvezp **[REGULAR]** — Auto-fix configurable: static or anonymous namespace
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1587414645) — @PiotrZSL **[REGULAR]** — Would be nice to let user select static or anonymous namespace
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2108552731) — @PiotrZSL **[REGULAR]** — Add option static/anonymous namespace; fixes accordingly
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1590006187) — @EugeneZelenko **[REGULAR]** — Unsure about automatic fixes for anonymous namespaces; monolithic namespace
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2035200868) — @PiotrZSL **[REGULAR]** — Developers asked why not anonymous namespaces; maybe configurable
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#pullrequestreview-4634578273) — @zwuis **[REGULAR]** — maybe_unused vs renaming controlled by option
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705335854) — @NagyDonat **[REGULAR]** — Rename option CheckedFunctions? allow regexes? avoid later breaking
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705428539) — @balazske — Asks if predefined set of swap function names exists instead of option
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#pullrequestreview-3705953729) — @NagyDonat **[REGULAR]** — Option naming remains open

### Options enable downstream extension (customization points) must be justified

- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667240629) — @njames93 — Author: hook added for downstream users with custom libraries
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667241248) — @njames93 — Again to support downstream libraries
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666441025) — @PiotrZSL **[REGULAR]** — Document the options the check has (include style)
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666442042) — @PiotrZSL **[REGULAR]** — Table of conversions and check options in docs
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667695601) — @EugeneZelenko **[REGULAR]** — Missing default value in docs

### Option members should be const

- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1701783012) — @whisperity **[REGULAR]** — Option-derived members usually const
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1688137187) — @EugeneZelenko **[REGULAR]** — Docs reference option with :option: role

### Option semantics must match convention: StrictMode = more warnings

- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2351065606) — @HerrCai0907 **[REGULAR]** — Is logic of StrictMode reversed?
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2354182141) — @HerrCai0907 **[REGULAR]** — In other checks StrictMode means stricter from user perspective
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2388961684) — @segoon — Author asks reviewers to settle opposite opinions
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2349407168) — @EugeneZelenko **[REGULAR]** — Add sentence with default value for option
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2410900358) — @EugeneZelenko **[REGULAR]** — Docs: Default is false
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2440657018) — @EugeneZelenko **[REGULAR]** — Docs wording for StrictMode semantic
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2351494106) — @segoon — Author explains default strict => no false positives
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2388970814) — @EugeneZelenko **[REGULAR]** — Doc wording of StrictMode
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2392051352) — @EugeneZelenko **[REGULAR]** — Doc wording corrected after logic fix
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2349405648) — @EugeneZelenko **[REGULAR]** — Doc wording for referenced variable case

## 5. AST matcher idioms, language-mode guards, traversal mode, performance

### Restrict check to the right language via isLanguageVersionSupported in the header

- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421365535) — @PiotrZSL **[REGULAR]** — Use isLanguageVersionSupported returning CPlusPlus
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397227540) — @PiotrZSL **[REGULAR]** — Limit it to C++ only
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449264770) — @EugeneZelenko **[REGULAR]** — Add isLanguageVersionSupported; check makes sense for C++
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449274273) — @PiotrZSL **[REGULAR]** — Restrict check to C++
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442737517) — @PiotrZSL **[REGULAR]** — Missing check for C++17
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1633763268) — @PiotrZSL **[REGULAR]** — Document that check is restricted to C++11 and above
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1337858295) — @5chmidti **[REGULAR]** — isLanguageVersionSupported is usually defined in the header
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397227087) — @PiotrZSL **[REGULAR]** — Language restriction may no longer be needed since llvm::StringRef works in C++17
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496372818) — @EugeneZelenko **[REGULAR]** — Please add isLanguageVersionSupported
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496421162) — @PiotrZSL **[REGULAR]** — Won't compile in C++03; restrict to C++ only; use -std=c++03-or-later
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1500091382) — @isuckatcs — Befriending typenames only from C++11; disable check before that
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501204055) — @PiotrZSL **[REGULAR]** — Mention check limited to C++11 and later or support older standard in fix-its
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501320200) — @isuckatcs — Author: issue with old standards is the friend declaration
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666891722) — @EugeneZelenko **[REGULAR]** — Shouldn't isLanguageVersionSupported be implemented?
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667079609) — @5chmidti **[REGULAR]** — Only suggest when C++17 enabled
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667001401) — @5chmidti **[REGULAR]** — Ranges iota added in C++23 and lives in <numeric>
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2100533386) — @vbvictor **[REGULAR]** — Return LangOpts.CPlusPlus11
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2464485197) — @zwuis **[REGULAR]** — Can we support C language?
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2466594481) — @capitan-davide — Author agrees to support C
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2467183177) — @localspook **[REGULAR]** — Maybe even Objective-C and Objective-C++
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2467265593) — @vbvictor **[REGULAR]** — Per RFC on default language support, best would be return true
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2467186391) — @localspook **[REGULAR]** — Test is C++98 compatible; use -std=c++98-or-later
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094571041) — @PiotrZSL **[REGULAR]** — Make it work also in C
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2467213119) — @vbvictor **[REGULAR]** — Filed issue about default language support
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2773343146) — @vbvictor **[REGULAR]** — Could we use -std=c++11-or-later? Big limitation if not C++17
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2775147894) — @balazske — Exception specs syntax changed after C++17; file does not compile with later
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2754619130) — @balazske — Author's rationale for placing isLanguageVersionSupported before registerMatchers
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2732690641) — @EugeneZelenko **[REGULAR]** — Method usually placed after registerMatchers and check
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3527891221) — @zwuis **[REGULAR]** — Demonstrate with C++26 godbolt link
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3529073341) — @OmarAzizi — Author shows C++26 compile
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#issuecomment-5092767521) — @vbvictor **[REGULAR]** — Emit only in C++26 mode for attribute on binding

### Decide traversal kind deliberately: TK_IgnoreUnlessSpelledInSource or explicit TK_AsIs

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1394381927) — @PiotrZSL **[REGULAR]** — Use TK_IgnoreUnlessSpelledInSource, check other checks
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421369861) — @PiotrZSL **[REGULAR]** — Exclude implicit code via getCheckTraversalKind
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442711492) — @PiotrZSL **[REGULAR]** — Move TK_IgnoreUnlessSpelledInSource into getCheckTraversalKind
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442710703) — @PiotrZSL **[REGULAR]** — ignoringParenImpCasts not needed with TK_IgnoreUnlessSpelledInSource; remove or add tests
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449275318) — @PiotrZSL **[REGULAR]** — Use TK_IgnoreUnlessSpelledInSource so ignoringImpCasts unnecessary
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414150539) — @PiotrZSL **[REGULAR]** — Add TK_IgnoreUnlessSpelledInSource or explicit TK_AsIs to avoid future changes
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414631684) — @pizzud — Author chooses TK_AsIs to catch template instantiations
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666438033) — @PiotrZSL **[REGULAR]** — Use TK_IgnoreUnlessSpelledInSource to reduce fix conflicts and improve performance
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1590363748) — @5chmidti **[REGULAR]** — Template instantiations ignored by traversal kind; remove isTemplateInstantiation
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2492193736) — @vbvictor **[REGULAR]** — Write TK_IgnoreUnlessSpelledInSource in getCheckTraversalKind
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2645244088) — @capitan-davide — ASTTypeTraits include is for TraversalKind enum
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2869556899) — @localspook **[REGULAR]** — Use IgnoreUnlessSpelledInSource and drop isInTemplateInstantiation
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2907535799) — @localspook **[REGULAR]** — Want IgnoreUnlessSpelledInSource; do not warn when v from template param

### Do not check nullness of bound nodes that are guaranteed by the matcher

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1337855568) — @5chmidti **[REGULAR]** — No need to check Op for nullptr; check() only runs on a successful match
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457486889) — @5chmidti **[REGULAR]** — This if statement will never fail because no optional matcher
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2146697177) — @vbvictor **[REGULAR]** — Call != nullptr or simply Call &&
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2150614874) — @pizzud — Author: should be || not &&; unit tests passed either way (untested path)

### Prefer binding same name and merging matchers; use anyOf to reduce duplicated code

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446480038) — @PiotrZSL **[REGULAR]** — Merge matchers with anyOf and bind
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446489302) — @PiotrZSL **[REGULAR]** — Bind both to same name so one if disappears
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1709025798) — @PiotrZSL **[REGULAR]** — Bind to same name and call getBeginLoc once
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1451679514) — @PiotrZSL **[REGULAR]** — Duplicate callExpr inside anyOf works like allOf
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1449360828) — @pizzud — Author: MatchFinder::addMatcher overloads ambiguous with anyOf
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1394378807) — @PiotrZSL **[REGULAR]** — Use different bindings, one for find and one for rfind
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462106179) — @PiotrZSL **[REGULAR]** — Extract duplicated binaryOperator matcher into a variable

### Prefer moving logic into AST matchers over manual if chains in check()

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458039838) — @PiotrZSL **[REGULAR]** — Move more checks into AST matchers
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458042460) — @PiotrZSL **[REGULAR]** — Merge min ifs and max ifs and translate to AST matchers
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462109304) — @PiotrZSL **[REGULAR]** — Put into matcher as unless(hasElse(stmt()))
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468938225) — @PiotrZSL **[REGULAR]** — Move macro check into custom AST_MATCHER isIfInMacro
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468938285) — @PiotrZSL **[REGULAR]** — Same, move into AST matcher
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457484626) — @5chmidti **[REGULAR]** — Use hasCondition instead of has for readability
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459956139) — @5chmidti **[REGULAR]** — Use statementCountIs instead of binding compound and counting
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1834718905) — @5chmidti **[REGULAR]** — statementCountIs(1) works right after compoundStmt(
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1451678684) — @PiotrZSL **[REGULAR]** — Move lines into AST_MATCHER_P with inner matcher for name check
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1838775631) — @5chmidti **[REGULAR]** — Search clang-tidy dir for similar matcher usage
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777756719) — @5chmidti **[REGULAR]** — Move isExplicitSpecialization into matcher with unless(...)
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777883015) — @isuckatcs — Author moved everything to matchers
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777883954) — @5chmidti **[REGULAR]** — Node matchers are variadic allOf, so explicit allOf not needed
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2492221163) — @vbvictor **[REGULAR]** — Create custom AST-matcher for shouldHaveBraces
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2604512536) — @vbvictor **[REGULAR]** — Generally more readable to have predicates in matchers
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2493551173) — @capitan-davide — Author questions benefits of matcher-policy approach
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535193291) — @vbvictor **[REGULAR]** — Should be checked in matchers
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535196491) — @vbvictor **[REGULAR]** — Use hasDeclContext(translationUnitDecl()) in matcher
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2637790097) — @vbvictor **[REGULAR]** — Use IgnoreTemplates ? anything() : unless(isTemplate()) and unless(isVariadic()) in matcher
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2637951381) — @denzor200 **[REGULAR]** — Author moved from matcher on purpose for reuse
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2638116043) — @denzor200 **[REGULAR]** — Change broke user-defined operators; revert
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2703074718) — @zeyi2 **[REGULAR]** — Use parameterCountIs(0) instead of redundant condition
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705302943) — @NagyDonat **[REGULAR]** — Generic matcher should be named for what it does
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2778501627) — @zwuis **[REGULAR]** — Redundant allOf; node matchers act as allOf
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2778496082) — @zwuis **[REGULAR]** — Use SmallVector<StringRef> so hasAnyName can be used
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3527813135) — @zwuis **[REGULAR]** — Move part into matchers (castExpr to void of binding decl)
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3664389004) — @zwuis **[REGULAR]** — Move to custom AST matcher
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3664374337) — @zwuis **[REGULAR]** — Use explicitCastExpr to match void(x) and static_cast<void>(x)
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3664365429) — @zwuis **[REGULAR]** — Case with if / case label shows revert of switchCase()
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2876088715) — @zwuis **[REGULAR]** — Make it a VariadicDynCastAllOfMatcher
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2876186909) — @zwuis **[REGULAR]** — assert(RD)

### Use existing utility matchers and helpers instead of reinventing

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395298880) — @PiotrZSL **[REGULAR]** — Check other matcher in utils directory, used in enum-size check
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451677150) — @PiotrZSL **[REGULAR]** — Use utils::areStatementsIdentical
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458040153) — @PiotrZSL **[REGULAR]** — Use hasAnyOperatorName
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414143415) — @PiotrZSL **[REGULAR]** — Consider hasName("::std::move")
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421369579) — @PiotrZSL **[REGULAR]** — Use hasAnyName("::std::memcpy","::memcpy")
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421368533) — @PiotrZSL **[REGULAR]** — Use callee instead of hasDeclaration
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421369821) — @PiotrZSL **[REGULAR]** — Verify memcpy has 3 args via argumentsCountIs(3)
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1451678392) — @PiotrZSL **[REGULAR]** — Use existing smart-ptr shared_ptr.h test input header
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496376218) — @PiotrZSL **[REGULAR]** — Could do same with equalsBoundNode
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499317122) — @whisperity **[REGULAR]** — Use llvm::any_of instead of manual iteration
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1500104289) — @isuckatcs — Author accepts llvm::any_of helpers
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496613633) — @PiotrZSL **[REGULAR]** — Read T via templateArgument getAsTemplate
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1500099776) — @isuckatcs — Author: getAsTemplate only valid for template template args
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666428113) — @PiotrZSL **[REGULAR]** — There is already isStatementIdenticalToBoundNode
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666434225) — @PiotrZSL **[REGULAR]** — Consider moving helper to LexerUtils
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667078442) — @5chmidti **[REGULAR]** — SmallVector supports construction from ArrayRef
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1589255836) — @SimplyDanny **[REGULAR]** — Replace loop by std::all_of
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1590355655) — @5chmidti **[REGULAR]** — isFirstDecl part of Decl, no polymorphic matcher needed
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1693390490) — @5chmidti **[REGULAR]** — This allOf same as makePairRangeMatcher above
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418550313) — @zwuis **[REGULAR]** — Use llvm::all_of
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418562039) — @zwuis **[REGULAR]** — Use llvm::all_of
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2422370054) — @zwuis **[REGULAR]** — Use llvm::all_of
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3393416797) — @vbvictor **[REGULAR]** — any_of/all_of preferred; effort to enable tidy rule
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418568641) — @zwuis **[REGULAR]** — RecursiveASTVisitor vs DynamicRecursiveASTVisitor question
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2586711220) — @5chmidti **[REGULAR]** — Dynamic visitors do not support overriding WalkUpFrom
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2422945491) — @vbvictor **[REGULAR]** — Based on PR 115144 almost always use DRAM
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2541799059) — @zwuis **[REGULAR]** — Use llvm::equal
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2541842242) — @zwuis **[REGULAR]** — Use NamedDecl::getName() to reduce copies
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2549928130) — @vbvictor **[REGULAR]** — Avoid template if used once
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2644951354) — @zwuis **[REGULAR]** — Use ArrayRef; map_range never dangles
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2548562193) — @zwuis **[REGULAR]** — Unnecessary ast_matchers::
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2550005195) — @vbvictor **[REGULAR]** — Do we need decl()? functionDecl derives from decl
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2906870942) — @zwuis **[REGULAR]** — Write StringRef
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2907006428) — @localspook **[REGULAR]** — Define constructor in .cpp for checks with options

### Order cheap matchers first to prune quickly

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397220764) — @PiotrZSL **[REGULAR]** — Put anyOf first to exclude calls with more than 1 argument
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395302466) — @PiotrZSL **[REGULAR]** — Verify class has starts_with/ends_with methods so other string types supported
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397229175) — @PiotrZSL **[REGULAR]** — Verify methods are const
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397229703) — @PiotrZSL **[REGULAR]** — Verify number of arguments
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1693361609) — @5chmidti **[REGULAR]** — Check argument count before matching name

### Avoid static matcher variables and put helper matchers in anonymous namespace

- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442709494) — @PiotrZSL **[REGULAR]** — Do not make matchers static; can be problematic
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1469109055) — @PiotrZSL **[REGULAR]** — Put AST matchers in anonymous namespace to avoid ODR issues

### Do not compute strings or look up nodes before they are needed (performance in check())

- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442718143) — @PiotrZSL **[REGULAR]** — Double search of CastType in map; split into methods
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442721253) — @PiotrZSL **[REGULAR]** — Double read of getTypeInfoAsWritten; read once
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442725684) — @PiotrZSL **[REGULAR]** — getNodeAs call not cheap; use bool IsPrefix instead
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442723682) — @PiotrZSL **[REGULAR]** — Use early exit when no fix sequence
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458041414) — @PiotrZSL **[REGULAR]** — No need to produce strings if no if entered; use lambdas
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459017725) — @5chmidti **[REGULAR]** — Make these lambdas for performance
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459015947) — @5chmidti **[REGULAR]** — Build a single std::string instead of .str() on each StringRef
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468502446) — @felix642 — Do not look up GlobalImplicitCastType on every match
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1449360494) — @pizzud — Author: if-init statements fewer unconditional lookups
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624812628) — @localspook **[REGULAR]** — LangOptions ~1KB copied; use const reference
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624832518) — @localspook **[REGULAR]** — Same: copy of LangOptions

### Avoid redundant matchers and bindings (readability of matcher code)

- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442713164) — @PiotrZSL **[REGULAR]** — Rename binding expr to cast for clarity
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457499188) — @5chmidti **[REGULAR]** — Use clearer binding names condLhs/condRhs
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462111805) — @PiotrZSL **[REGULAR]** — Bind the binary operator or implicit cast may crash at getCond
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468938689) — @PiotrZSL **[REGULAR]** — Use BO->getLHS()->getType() instead of overengineered visitor
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1847608393) — @PiotrZSL **[REGULAR]** — Too overengineered; there are easier ways
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468914685) — @PiotrZSL **[REGULAR]** — Cast kind does not mean implicit cast; function should not exist
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468914992) — @PiotrZSL **[REGULAR]** — Overengineered and not needed
- [PR #83716 (merged)](https://github.com/llvm/llvm-project/pull/83716#discussion_r1515121694) — @5chmidti **[REGULAR]** — Asks why operator() excluded in matcher
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499322977) — @whisperity **[REGULAR]** — Decl pointer gives ASTContext, SourceManager and LangOptions; don't pass redundantly
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499318026) — @whisperity **[REGULAR]** — Pointer parameter not null-checked; use reference if guaranteed
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1500120739) — @isuckatcs — Author: other helpers in clang-tidy do not check nullptr
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496428862) — @PiotrZSL **[REGULAR]** — Is binding needed? binding does not work on TemplateArgument?
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496377567) — @PiotrZSL **[REGULAR]** — Free helpers: use static not anonymous namespace per LLVM standard
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499352759) — @whisperity **[REGULAR]** — Create helper per diagnosed case, simplify check()
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667097216) — @5chmidti **[REGULAR]** — Add comment explaining makeMatcherPair ordering contract
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667098880) — @5chmidti **[REGULAR]** — Why std::max here?
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667100628) — @5chmidti **[REGULAR]** — Seen is always empty
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667116889) — @5chmidti **[REGULAR]** — Replace enum and ReplaceArg unused; remove
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1693364112) — @5chmidti **[REGULAR]** — Extract into variables to not repeat reverse case
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1693447171) — @5chmidti **[REGULAR]** — Use early return instead of if-else chains
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2492198531) — @vbvictor **[REGULAR]** — Parameter naming/ordering suggestion
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2492206107) — @vbvictor **[REGULAR]** — Does method really check Stmt? Naming
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2604522195) — @vbvictor **[REGULAR]** — Place shorter blocks first as guard clause

### Match on spelled form when needed; handle else-if/nesting

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1461273030) — @felix642 — Check parent is if with hasElse equalsBoundNode; look at bugprone-BranchClone
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1461160290) — @11happy — Author uses unless(hasAncestor(ifStmt())) for nested case
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457804297) — @felix642 — Ternary operator detection suggested

### Windows tests: pass -fno-delayed-template-parsing and an explicit -std in test commands

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-2933983350) — @vbvictor **[REGULAR]** — Windows failure likely due to missing -fno-delayed-template-parsing
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468939293) — @PiotrZSL **[REGULAR]** — Add -fno-delayed-template-parsing and -std=c++11-or-later
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1912987555) — @11happy — Author asks why test fails on windows build
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-2569570883) — @pizzud — Author notes failing Windows unit tests
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496391248) — @PiotrZSL **[REGULAR]** — Add -- -fno-delayed-template-parsing
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1500073919) — @isuckatcs — Only -std=c++(98|11...)[-or-later] allowed, picks c++98-or-later

### Support later standard/library header differences in replacement tables

- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667001401) — @5chmidti **[REGULAR]** — iota in <numeric> not <algorithm>
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667070727) — @5chmidti **[REGULAR]** — Boost header comment should say boost/range/algorithm/<FUNC_NAME>.hpp

### Do not make the check do work on all DeclRefExprs; match from a narrower parent

- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2354207365) — @HerrCai0907 **[REGULAR]** — Worried about performance since matcher checks all DeclRefExpr; check child of CXXConstructExpr
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514229448) — @vbvictor **[REGULAR]** — Could just use hasAncestor
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514231340) — @vbvictor **[REGULAR]** — Should ignoreParens?
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514237075) — @vbvictor **[REGULAR]** — Check local storage in matchers
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514197100) — @vbvictor **[REGULAR]** — Use existing Matchers.h helpers rather than expensive constructor checks
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514167870) — @vbvictor **[REGULAR]** — Expose extractNodesByIdTo instead of copying from DeclRefExprUtils
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514253494) — @vbvictor **[REGULAR]** — Redundant location comparison conditions
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514262645) — @vbvictor **[REGULAR]** — Why not == to check last usage equals matched variable?
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514245159) — @vbvictor **[REGULAR]** — What is X? (unclear variable naming)
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514307591) — @vbvictor **[REGULAR]** — Should be number of usages?

### Handle nested if/else-if chains explicitly

- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2467172616) — @localspook **[REGULAR]** — Matcher may miss if inside brace-less if
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2469705834) — @capitan-davide — Author points to recursive handling and test
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2470040655) — @localspook **[REGULAR]** — Reviewer concedes
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2466896383) — @localspook **[REGULAR]** — Add tests with if constexpr
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2470036176) — @capitan-davide — if constexpr is attribute of same node; still test
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2479298709) — @capitan-davide — Added if constexpr tests

### Make static helper functions static in .cpp rather than methods when no fields needed

- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2100536276) — @vbvictor **[REGULAR]** — Convert to static function in .cpp if no fields needed

### Profile the check (--enable-check-profiling) and avoid whole-TU traversals

- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535203864) — @vbvictor **[REGULAR]** — Traversing all decls per function is heavy; profile
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2539947975) — @denzor200 **[REGULAR]** — Author posts profiling table; not slow
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2670426269) — @5chmidti **[REGULAR]** — Use Traverse and return false to stop at function decls and skip class bodies
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2670431917) — @5chmidti **[REGULAR]** — Use getEnclosingNamespaceContext instead of managing a stack

### Do not check conditions the matcher already guarantees; assert instead

- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535185128) — @vbvictor **[REGULAR]** — Just assert; we expect the matcher to work
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2749735782) — @vbvictor **[REGULAR]** — assert(MatchedDecl); we expect ASTMatchers to work
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2549994551) — @vbvictor **[REGULAR]** — Clang-format flags after rebase

### Skip system headers via matchers where not already handled

- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2649954183) — @vbvictor **[REGULAR]** — Add unless(isExpansionInSystemHeader())
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2650027385) — @zwuis **[REGULAR]** — Needed since #151035 merged?
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2653650820) — @vbvictor **[REGULAR]** — Already handled; remove redundant isExpansionInSystemHeader elsewhere

## 6. Diagnostic message wording

### Use simple, unambiguous diagnostic text; use %select for variants instead of duplicate messages

- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442723043) — @PiotrZSL **[REGULAR]** — Same diagnostic message could be used in two places
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449278667) — @PiotrZSL **[REGULAR]** — Message format: use `std::max` instead of `<`
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451676719) — @PiotrZSL **[REGULAR]** — Diagnostic same as lines 73-78, consider merging
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457520458) — @5chmidti **[REGULAR]** — getOpcodeStr returns StringRef; stream directly, no .data()
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458041881) — @PiotrZSL **[REGULAR]** — data() may not be null terminated
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442725684) — @PiotrZSL **[REGULAR]** — Use %select for prefix/suffix variant; no need to call getNodeAs again

### Diagnostic wording and location: point at the construct and give a concise, actionable message

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395307835) — @PiotrZSL **[REGULAR]** — Point diagnostic at where find/rfind call happens
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395318218) — @PiotrZSL **[REGULAR]** — Use only begin location
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#pullrequestreview-1645313885) — @5chmidti **[REGULAR]** — Quotes CHECK-MESSAGES text 'don't move the contents out of a shared pointer'

### Merge related note into the warning: one diagnostic per location with 'what's wrong, how to fix'

- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496412033) — @PiotrZSL **[REGULAR]** — Merge note with warning in way what's wrong, how to fix
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501194073) — @PiotrZSL **[REGULAR]** — Merge diagnostic with previous one
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499328956) — @whisperity **[REGULAR]** — Why separate note? fixit attached to warning instead
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501854995) — @PiotrZSL **[REGULAR]** — Usually emit one diagnostic per specific location in code
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1500139723) — @isuckatcs — Author: pattern comes from add_new_check.py template
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501325386) — @isuckatcs — Author asks other maintainer view on note vs warning
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496487721) — @isuckatcs — Author reluctant to concatenate multiple warnings/fixes
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2422376582) — @HerrCai0907 **[REGULAR]** — Put diag in check()

### Do not stream arguments that the diagnostic text does not use

- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501193155) — @PiotrZSL **[REGULAR]** — CRTPDeclaration incorrect; argument not used by diag
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501854396) — @PiotrZSL **[REGULAR]** — Remove << CRTPDeclaration
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501196788) — @PiotrZSL **[REGULAR]** — Return value unused; return void

### Keep diagnostics short and without trailing period; highlight source ranges not whole body

- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1589262921) — @SimplyDanny **[REGULAR]** — Shorter message wording suggestion
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1590004837) — @SimplyDanny **[REGULAR]** — Messages typically don't end with a period
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1590369784) — @5chmidti **[REGULAR]** — Stream SourceRange; avoid highlighting body
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1591226007) — @HerrCai0907 **[REGULAR]** — Author shows resulting warning location
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2035200868) — @PiotrZSL **[REGULAR]** — Diagnostic needs more detail so developers can find missing include
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666450197) — @PiotrZSL **[REGULAR]** — Lowercase first word in diagnostic

### Make diagnostics actionable: tell the user why (e.g. forgot to include the header)

- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2035200868) — @PiotrZSL **[REGULAR]** — Diagnostic needs more detail; many cases are forgotten header includes

### Diagnostic wording: avoid ambiguous words, pass NamedDecl directly (auto-quoted), explain why

- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705256264) — @NagyDonat **[REGULAR]** — Word 'throwable' means type that can be thrown; wrong here
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2670445519) — @5chmidti **[REGULAR]** — Named decl can be streamed as is; auto-quoted
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2670446881) — @5chmidti **[REGULAR]** — Note wording suggestion
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2541879511) — @zwuis **[REGULAR]** — Stream decls directly
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2548111597) — @denzor200 **[REGULAR]** — Author keeps pretty-print for shadowed function
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2550013220) — @vbvictor **[REGULAR]** — Stream note decl
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2644978028) — @zwuis **[REGULAR]** — Diagnostics emitted on destructor; notes appear before warning

### Diagnostic wording: lowercase, no trailing period, say what to do instead

- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094521897) — @vbvictor **[REGULAR]** — State what to do instead; include guards
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094520984) — @vbvictor **[REGULAR]** — Messages start lowercase, no dot
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2100544615) — @vbvictor **[REGULAR]** — Lowercase diag messages
- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#discussion_r2252703688) — @EugeneZelenko **[REGULAR]** — Use 'a LLVM range-based algorithm'
- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#discussion_r2299465104) — @localspook **[REGULAR]** — Use 'an LLVM range-based algorithm'; adjust CHECK-MESSAGES
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2604516638) — @vbvictor **[REGULAR]** — Consistent braces wording
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2647842720) — @zwuis **[REGULAR]** — What's the output of << isMacroID()?
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2647931357) — @vbvictor **[REGULAR]** — Redundant stream argument; remove
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#issuecomment-3506107452) — @capitan-davide — Message and category to be agreed
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2906924167) — @zwuis **[REGULAR]** — Macros should be handled
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2906908163) — @zwuis **[REGULAR]** — Redundant output?

### Language constructs in diagnostic messages go in single quotes

- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2909855302) — @vbvictor **[REGULAR]** — Put language construct in ticks in diagnostics

## 7. Fix-it safety and correctness

### Do not offer fix-its that do not compile or change semantics; remove the fix when it cannot be correct

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414159140) — @PiotrZSL **[REGULAR]** — Remove fix: *std::move(p) is invalid, operator* returns lvalue
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421373267) — @PiotrZSL **[REGULAR]** — Code wrong: use std::copy_n instead of std::copy; sizeof not good; cast needed
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#pullrequestreview-1773628211) — @PiotrZSL **[REGULAR]** — Lot of issues; memcpy should become copy_n, memset fill_n
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460606338) — @felix642 — Different types give uncompilable std::max; specify template type
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1836650719) — @felix642 — Invalid fix generated for vector element vs int
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1837972014) — @PiotrZSL **[REGULAR]** — Functional bugs remain; safer to postpone check to next release
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#pullrequestreview-1805693193) — @PiotrZSL **[REGULAR]** — Worried about integer overflow for implicit casts
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395309407) — @PiotrZSL **[REGULAR]** — May cause problem when comparison ends in macro

### Build fix-its from source ranges (CreateReplacement/Insertion/Removal), not by reading and re-assembling source text

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395305487) — @PiotrZSL **[REGULAR]** — Avoid getSourceText mess with multiple fixes; use multiple CreateReplacement/Insertion
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1394380574) — @PiotrZSL **[REGULAR]** — Workaround could be to use inserts instead of replacement
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1816231028) — @nicovank **[REGULAR]** — Author no longer uses Lexer::getSourceText
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421371452) — @PiotrZSL **[REGULAR]** — Use tooling::fixit::getText or CreateInsertionFromRange and CreateRemoval
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421370670) — @PiotrZSL **[REGULAR]** — Use MemcpyNode->getCallee()->getSourceRange() and remove extra paren
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421371375) — @PiotrZSL **[REGULAR]** — Use getArg(...)->getSourceRange()
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449281195) — @PiotrZSL **[REGULAR]** — Use CreateInsertionFromRange or Lexer::getText
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451677395) — @PiotrZSL **[REGULAR]** — Move text instead of copying to avoid conflicts between checks
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460600675) — @felix642 — ThenLocation may point to wrong token; use Lexer::getLocForEndOfToken to avoid extra semicolon
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468938225) — @PiotrZSL **[REGULAR]** — ThenLocation doesn't always point to Then location

### Fix-its must be applied to the correct file; get location from the node, not the main file

- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374395) — @PiotrZSL **[REGULAR]** — Wrong file: how do you know you are changing the main file; get file from MemcpyNode

### Add missing includes in fix-its; do not hardcode headers via options

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451677297) — @PiotrZSL **[REGULAR]** — Fixes incomplete: <algorithm> include should be added
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1452634463) — @PiotrZSL **[REGULAR]** — Copy IncludeInserter handling from InitVariablesCheck
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421365786) — @PiotrZSL **[REGULAR]** — Only one IncludeInserter needed

### Decide whether a check should provide fixes at all; update docs/list.rst accordingly

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414160049) — @PiotrZSL **[REGULAR]** — Do not provide fixes for this check; remove Yes from list.rst

### Fix-it should preserve user's written types and formatting

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460638935) — @5chmidti **[REGULAR]** — Use what the user wrote for the type not canonical type
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1467192453) — @felix642 — Fix must be skipped if dependent
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442717083) — @PiotrZSL **[REGULAR]** — Use U not u to be in sync with readability-uppercase-literal-suffix

### Fix-its must produce compiling code in all cases (private ctor requires friend; implicit deletion)

- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496387592) — @PiotrZSL **[REGULAR]** — Private constructor makes derived default ctor implicitly deleted: code won't compile
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496390041) — @PiotrZSL **[REGULAR]** — Fixes should also add friend
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496411083) — @PiotrZSL **[REGULAR]** — Fix and hint should add friend too
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496427224) — @PiotrZSL **[REGULAR]** — No point adding public: if no members
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501100524) — @isuckatcs — Author: struct fix preserves semantics by adding public:
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496430412) — @PiotrZSL **[REGULAR]** — C++03 friend class T may be needed
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496529757) — @isuckatcs — Author needs parameter name to emit friend T not friend A
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777861521) — @5chmidti **[REGULAR]** — Partial specialization example (no fix-it, diagnostic correctness)

### Offer fix-its in a conservative first version, or attach them to notes when unsafe

- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2094207768) — @HerrCai0907 **[REGULAR]** — Author worried fix could cause link errors if header not included
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2094224180) — @carlosgalvezp **[REGULAR]** — First step without auto-fix, add later
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2053419797) — @PiotrZSL **[REGULAR]** — At worst provide static fixes attached to notes
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1617833101) — @PiotrZSL **[REGULAR]** — Fine with no fixes in header files
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1612597418) — @HerrCai0907 **[REGULAR]** — Adding static in header is dangerous: changes behavior
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2108552731) — @PiotrZSL **[REGULAR]** — Static is safer than namespace; fixes need not be perfect
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3663066768) — @zwuis **[REGULAR]** — Fix-it must not add constexpr to primary template

### Remove or limit fix-its if replaced API is not compatible with all callers

- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667095756) — @5chmidti **[REGULAR]** — Special begin/end-like members could create uncompilable code
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667125043) — @5chmidti **[REGULAR]** — Additional algorithms; later work
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#pullrequestreview-2161039754) — @5chmidti **[REGULAR]** — Template function decl follow-up; document to avoid confusion

### Do not attach risky fix to warning when intent is ambiguous; use a note with fix-it

- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2670451049) — @5chmidti **[REGULAR]** — Fix in main message gets applied by -fix though function may not be intended definition; prefer note
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2875149359) — @5chmidti **[REGULAR]** — Attach fix to note if compile errors possible
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#pullrequestreview-4795800557) — @zwuis **[REGULAR]** — maybe_unused fix vs rename to _: default fix-it semantic

### Always offer fix-its where possible; handle macro locations (warn without fix or skip)

- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2100550517) — @vbvictor **[REGULAR]** — Try to provide fixits inserting std::move
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2492200054) — @vbvictor **[REGULAR]** — Use Hints.offersFixIts in diag
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2492218085) — @vbvictor **[REGULAR]** — Why only diagnose if hints; user may still need warning
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2506352970) — @capitan-davide — Macro: warn without fix-it or ignore like braces-around-statements
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2604522195) — @vbvictor **[REGULAR]** — Macro guard clause diagnose without fix
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2908840417) — @zwuis **[REGULAR]** — Macro expansion produces wrong fix-it; suppress diagnostics or fix-its
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2910579601) — @zwuis **[REGULAR]** — Check begin and end loc are not macro IDs

## 8. Macros, templates, system headers, implicit code

### Handle macros: use expansion/spelling locations or skip macro IDs

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1394379756) — @PiotrZSL **[REGULAR]** — Won't work with macros; get expansion location
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1394388929) — @nicovank **[REGULAR]** — Author thought macro expansions were ignored via isMacroID
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395306727) — @PiotrZSL **[REGULAR]** — Haystack from macro (#define STR str) will not work
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1822894259) — @nicovank **[REGULAR]** — Author disables when begin loc is macro, same as readability-container-contains
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397225469) — @PiotrZSL **[REGULAR]** — Add tests: method name, argument, 0, operator under macro
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442720503) — @PiotrZSL **[REGULAR]** — Add IgnoreMacros option; use spelling location
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1453154625) — @PiotrZSL **[REGULAR]** — Read spelling location for macro arguments
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1894957209) — @felix642 — Discusses risk of updating macros, check what other checks do
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1452805928) — @felix642 — Add tests with macro function, ternary and braces
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458044126) — @PiotrZSL **[REGULAR]** — Add test where entire if is under macro
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468938225) — @PiotrZSL **[REGULAR]** — AST_MATCHER isIfInMacro checking getIfLoc/getEndLoc isMacroID
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1895611478) — @11happy — Author describes macro function handling and tests
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514278550) — @vbvictor **[REGULAR]** — Macros from 3rd-party libs: ignore all or option
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2492218899) — @vbvictor **[REGULAR]** — Tests with macros
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2574016027) — @capitan-davide — Author added macro tests and updated diagnostic
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2906924167) — @zwuis **[REGULAR]** — Macros should be handled, e.g. #define E use(v && !(v & (v - 1)))
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2908840417) — @zwuis **[REGULAR]** — Wrong fix-its in macros
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2910579601) — @zwuis **[REGULAR]** — Source range macro ID check

### Exclude implicit code and template instantiations unless intended

- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421369861) — @PiotrZSL **[REGULAR]** — Exclude implicit code with TK_IgnoreUnlessSpelledInSource
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414915743) — @PiotrZSL **[REGULAR]** — IgnoreUnlessSpelledInSource matches headers but not implicit code like template instances
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#pullrequestreview-1645313885) — @5chmidti **[REGULAR]** — Templated cases (dependent types) not handled
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414926222) — @PiotrZSL **[REGULAR]** — Ignore some implicit code in hasArgument(0, ...)
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666438033) — @PiotrZSL **[REGULAR]** — Exclude implicit code like template instances
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1590363748) — @5chmidti **[REGULAR]** — Instantiations are ignored already
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1598883072) — @PiotrZSL **[REGULAR]** — isFirstDecl misses code including the header after the definition; document

### Do not take function address cases for granted: only calls are replaced

- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374744) — @PiotrZSL **[REGULAR]** — Docs say function but only calls replaced; address of memcpy not replaced

### Macro/include-heavy codebases need handling for first declaration semantic

- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1598883072) — @PiotrZSL **[REGULAR]** — Document that it checks first declaration
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1599307556) — @HerrCai0907 **[REGULAR]** — isFirstDecl avoids O(n^2) from checking all redecls

## 9. Tests

### Add tests for every documented behavior, including negative cases and edge types

- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#pullrequestreview-1773628211) — @PiotrZSL **[REGULAR]** — Missing tests
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442734340) — @PiotrZSL **[REGULAR]** — Missing test for size_t and lack of warning and fix
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442739558) — @PiotrZSL **[REGULAR]** — Missing tests for float16_t, float32_t, float64_t, float128_t, bfloat16
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442710703) — @PiotrZSL **[REGULAR]** — Remove ignoringParenImpCasts or add tests to cover it
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449271743) — @PiotrZSL **[REGULAR]** — Add test with {} under if and ternary
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449270894) — @PiotrZSL **[REGULAR]** — Put CHECK-FIXES in new line after CHECK-MESSAGES; test that if gets removed
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451550893) — @EugeneZelenko **[REGULAR]** — Tests with constants, constexpr, macro, function calls
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451677688) — @PiotrZSL **[REGULAR]** — Add tests for <= and >=
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1820169030) — @PiotrZSL **[REGULAR]** — Add tests for class members and others
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449409188) — @felix642 — Add test with class member comparison and operator<=>
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457536529) — @felix642 — Should detect ternary; tests for it
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1461133051) — @felix642 — Add if/else-if test
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468915386) — @PiotrZSL **[REGULAR]** — Put variables closer to usage in tests
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1847880427) — @PiotrZSL **[REGULAR]** — Add test with custom size_type typedef
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414162078) — @PiotrZSL **[REGULAR]** — Use nontrivial type in tests, std::move on int pointless
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#pullrequestreview-1645313885) — @5chmidti **[REGULAR]** — Failing test case for dependent shared_ptr<T>
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1712267640) — @pizzud — Author added reviewer's example to unit tests
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2150614874) — @pizzud — Tests passed even with wrong operator: coverage gap
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496424903) — @PiotrZSL **[REGULAR]** — Missing test for two template parameters
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501318970) — @isuckatcs — Author adds test where check is not triggered
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499365002) — @whisperity **[REGULAR]** — CHECK-MESSAGES are regexes; need not repeat check name
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1500132116) — @isuckatcs — Author: test files differ whether check name is repeated
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499353306) — @whisperity **[REGULAR]** — Suggests namespace name class_unconstructible
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666444994) — @PiotrZSL **[REGULAR]** — Add tests with cbegin/cend and lambda
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666449499) — @PiotrZSL **[REGULAR]** — Add tests with lambda comparators/predicates
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r2161698873) — @denzor200 **[REGULAR]** — Add test with temporaries from get_data()
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2265256389) — @whisperity **[REGULAR]** — Question about aliasing reference case needs test or doc
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2354192385) — @HerrCai0907 **[REGULAR]** — Test no fix for overloaded const/non-const reference f
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514285106) — @vbvictor **[REGULAR]** — Tests for built-in types, deleted moves, templates with movable/non-movable
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2514278550) — @vbvictor **[REGULAR]** — Macros from third-party libs: ignore or option
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094515571) — @vbvictor **[REGULAR]** — Missing tests with spaces between # and pragma
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2492218899) — @vbvictor **[REGULAR]** — Add tests with macros
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2574016027) — @capitan-davide — Author adds macro tests
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#pullrequestreview-3482445133) — @zwuis **[REGULAR]** — Add nested namespace and inline namespace tests
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#issuecomment-3554571325) — @denzor200 **[REGULAR]** — Nested exists; inline namespace test promised
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2548564438) — @zwuis **[REGULAR]** — Missing inline in test
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2869546493) — @localspook **[REGULAR]** — Tests for structured bindings
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2869555827) — @localspook **[REGULAR]** — Tests for member initializer lists
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#pullrequestreview-3880235369) — @zwuis **[REGULAR]** — More tests: init capture, new int(1), new auto(1), auto x = int(1)
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3800113002) — @zwuis **[REGULAR]** — Verify note-level diagnostics in tests
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3800211992) — @kuhar — Author adds note verification
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3664381022) — @zwuis **[REGULAR]** — When the condition is true? Add tests
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2969287793) — @zeyi2 **[REGULAR]** — Add test for NULL itself
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2971367469) — @mkindahl — Added tests for 0 and 0L null constants
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2969300982) — @zeyi2 **[REGULAR]** — Also cover setbuf
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2971345437) — @mkindahl — Setbuf added
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2909880568) — @vbvictor **[REGULAR]** — Add more negative expressions

### Put CHECK-FIXES directly under CHECK-MESSAGES; fixes are checked per file not per line

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1452633514) — @PiotrZSL **[REGULAR]** — Fixes don't work per line; put right under CHECK-MESSAGES or new line
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449270894) — @PiotrZSL **[REGULAR]** — Put fixes in new line after CHECK-MESSAGES
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1450351857) — @11happy — Author asks how to place CHECK-FIXES

### Test files are excluded from clang-format; look at test .clang-format

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1452632746) — @PiotrZSL **[REGULAR]** — tests are excluded from formatting
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451559418) — @11happy — Author ran clang-format with no change
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451551831) — @EugeneZelenko **[REGULAR]** — Reviewer asks for clang-format on test file

### Test macros explicitly (method name, args, operators, whole statement)

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397225469) — @PiotrZSL **[REGULAR]** — Macro tests for method name, argument, 0, operator
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458044126) — @PiotrZSL **[REGULAR]** — Test with entire if under macro
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1452805928) — @felix642 — Macro function, ternary, braces

### Use shared test input headers instead of local mocks where available

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1451678392) — @PiotrZSL **[REGULAR]** — Include existing smart-ptr/shared_ptr.h Inputs header
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397142077) — @nicovank **[REGULAR]** — Author: stddef.h input added to silence test warnings
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1693564415) — @pizzud — Author includes the header this time
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2969307708) — @zeyi2 **[REGULAR]** — %check_clang_tidy passes -isystem Inputs/Headers/std; use <stdio.h>
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2971368460) — @mkindahl — Author includes stdio and stdlib directly
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2869518678) — @localspook **[REGULAR]** — Mock header #endif comment suggestion

### Do not use extra commented-out or debug code in tests/checks

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1467193691) — @felix642 — Unused variable, please remove
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1467775661) — @felix642 — Do not include iostream
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1467861071) — @11happy — Author left debug variable

### Test with multiple language standards in RUN lines

- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624878813) — @localspook **[REGULAR]** — Use -std=c++11,c++14,c++17,c++20 in RUN
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#discussion_r2483762893) — @vbvictor **[REGULAR]** — Use -std=c++17-or-later instead of c++14 for c++17 file
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#discussion_r2483774590) — @vbvictor **[REGULAR]** — Cert checks often buggy in higher standards; move code to c++14 file and leave TODO
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#discussion_r2483776946) — @zeyi2 **[REGULAR]** — Check disabled for C++17+ because aligned allocation default
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#discussion_r2483783985) — @vbvictor **[REGULAR]** — Other run lines use -faligned-allocation; leave tests
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2467186391) — @localspook **[REGULAR]** — Use -std=c++98-or-later for free coverage
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#pullrequestreview-3326435688) — @zwuis **[REGULAR]** — More tests requested

### Header-file test setup: refer to existing tests (header-include-cycle.cpp) for diagnostics in headers

- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094176945) — @dl8sd11 — New author unable to test headers
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094303201) — @zwuis **[REGULAR]** — Refer to misc header-include-cycle.cpp test
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094391493) — @dl8sd11 — Author fixes test
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094517504) — @vbvictor **[REGULAR]** — Please add a newline in test

### Concatenate test cases into one file instead of many small files

- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535225707) — @vbvictor **[REGULAR]** — Concat all tests in one file; N small files add overhead
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2550021948) — @vbvictor **[REGULAR]** — Use -std=c++98-or-later in RUN
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2557981327) — @denzor200 **[REGULAR]** — Use -std=c++20-or-later
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2775993748) — @vbvictor **[REGULAR]** — Split into cxx03-14 and c++11-or-later files to cover all standards
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#pullrequestreview-3765124166) — @vbvictor **[REGULAR]** — Keep tests for all standards to protect refactoring

## 10. Documentation (.rst, examples, options docs, list.rst, alias docs, sphinx warnings)

### Documentation must match the implementation, the release notes, and the header comment (first sentence identical)

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459965022) — @5chmidti **[REGULAR]** — First sentence must be same as in header
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462282068) — @PiotrZSL **[REGULAR]** — Sync header comment with documentation
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462282274) — @PiotrZSL **[REGULAR]** — Sync release notes with documentation
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460565179) — @5chmidti **[REGULAR]** — Remove second half of sentence instead of adding to others
- [PR #210548 (open)](https://github.com/llvm/llvm-project/pull/210548#discussion_r3610857602) — @EugeneZelenko **[REGULAR]** — Synchronize release notes with first statement in documentation
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1832506332) — @5chmidti **[REGULAR]** — Notes sentence appears in header and docs too
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1337855722) — @5chmidti **[REGULAR]** — Missing class description; use the release-note sentence
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496371746) — @EugeneZelenko **[REGULAR]** — Synchronize with statement in Release Notes
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501202633) — @PiotrZSL **[REGULAR]** — Sync doc first sentence with release notes
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496413292) — @PiotrZSL **[REGULAR]** — Make description part of check description
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1589994903) — @EugeneZelenko **[REGULAR]** — Synchronize doc with release notes after change
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1589265759) — @SimplyDanny **[REGULAR]** — Release notes suggested wording
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1589267518) — @SimplyDanny **[REGULAR]** — rst wording suggestion

### Document option names/defaults using the .. option:: directive and correct values

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2145899427) — @EugeneZelenko **[REGULAR]** — Use .. option :: SharedPointerClasses
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446477427) — @PiotrZSL **[REGULAR]** — Default is ::std::shared_ptr
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2160108333) — @vbvictor **[REGULAR]** — Boost class is ::boost::shared_ptr not shared_pointer
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1693686162) — @EugeneZelenko **[REGULAR]** — Suggestion for option default text
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1338055369) — @EugeneZelenko **[REGULAR]** — Default is std::shared_ptr wording

### Documentation examples: format with clang-format, keep to 80 columns, initialize variables, simple Before/After

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449266867) — @EugeneZelenko **[REGULAR]** — Run snippets through clang-format
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1450606775) — @EugeneZelenko **[REGULAR]** — Follow 80-characters limit
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1450607279) — @EugeneZelenko **[REGULAR]** — Clang-format both snippets
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1450687106) — @EugeneZelenko **[REGULAR]** — Function body should be indented
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1450688389) — @EugeneZelenko **[REGULAR]** — Function body indentation and variable initialization
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451550453) — @EugeneZelenko **[REGULAR]** — Shouldn't variable be initialized?
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451551363) — @EugeneZelenko **[REGULAR]** — Line still longer than 79 characters
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462120196) — @PiotrZSL **[REGULAR]** — Remove duplicated empty line and Examples:, Before/After enough
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1432872293) — @EugeneZelenko **[REGULAR]** — Follow 80 character limit
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446475143) — @PiotrZSL **[REGULAR]** — Remove one empty line in rst
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374836) — @PiotrZSL **[REGULAR]** — Doxygen comments aren't needed in docs
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374955) — @PiotrZSL **[REGULAR]** — Not needed info

### Use double back-ticks for code constructs in rst and release notes

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449265903) — @EugeneZelenko **[REGULAR]** — Enclose std::min and std::max in double back-ticks in release notes
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449266055) — @EugeneZelenko **[REGULAR]** — Ditto in rst
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449272891) — @PiotrZSL **[REGULAR]** — Write ``std::min`` and ``std::max``
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462256954) — @PiotrZSL **[REGULAR]** — with equivalent calls to ``std::min`` or ``std::max``
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395310549) — @PiotrZSL **[REGULAR]** — Use :doc: link to renamed check in alias docs

### Doc should name the check and explain limits (only calls replaced, language version, performance caveats)

- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374759) — @PiotrZSL **[REGULAR]** — Docs should cover check name
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374744) — @PiotrZSL **[REGULAR]** — Say calls not functions; address-of not replaced
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449277162) — @PiotrZSL **[REGULAR]** — Add info that this may not be best for performance critical code (extra store)
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1633763268) — @PiotrZSL **[REGULAR]** — Add info that check is restricted to C++11 and above
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442727630) — @PiotrZSL **[REGULAR]** — List all supported types in a table: type, example, replacement
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1412043185) — @PiotrZSL **[REGULAR]** — Make doc title shorter to match name

### Renamed check docs: update doc links and alias references

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1395310549) — @PiotrZSL **[REGULAR]** — Use :doc: link performance-use-starts-ends-with in alias doc

### New docs should use Markdown format where the project has migrated

- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#discussion_r3642364032) — @EugeneZelenko **[REGULAR]** — Please convert to Markdown format
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r4286006104) — @EugeneZelenko **[REGULAR]** — Please convert to Markdown format
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3658280572) — @EugeneZelenko **[REGULAR]** — Please convert to Markdown format
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3658299815) — @vbvictor **[REGULAR]** — RST allowed until official migration

### Explain why the pattern is bad in docs for non-experts; distinguish good and bad examples

- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496392576) — @PiotrZSL **[REGULAR]** — Hard to figure out which example is good or bad
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499336541) — @whisperity **[REGULAR]** — Single sentence incomplete; add a 'Why?' sentence
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499338765) — @whisperity **[REGULAR]** — Use sub-headings for each case
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1499337248) — @whisperity **[REGULAR]** — Example: heading maybe not needed
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496532240) — @isuckatcs — Author agrees trade-off should be documented
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1500134871) — @isuckatcs — Author: pattern used by other check docs
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094519258) — @vbvictor **[REGULAR]** — Write why pragma once should be avoided and who benefits
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094570585) — @PiotrZSL **[REGULAR]** — Add correct usage example via include guards
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2100563001) — @vbvictor **[REGULAR]** — Describe when check will warn and with which types
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2100569927) — @vbvictor **[REGULAR]** — Give examples when check will not warn
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2119223973) — @EugeneZelenko **[REGULAR]** — Should general functionality be mentioned?
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624872433) — @localspook **[REGULAR]** — Docs wording on interplay of constexpr opportunities
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624874138) — @localspook **[REGULAR]** — Docs: only single variable declarations analyzed
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2848109559) — @EugeneZelenko **[REGULAR]** — Same suggestion
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705272590) — @NagyDonat **[REGULAR]** — Doc should explain why throwing is problematic
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535220151) — @vbvictor **[REGULAR]** — Doc rewording to explain what check prevents

### Document trade-offs/limitations explicitly

- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501133178) — @isuckatcs — Add path-sensitive limitation to docs

### Documentation should include a table of what is replaced by what and list options

- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666441025) — @PiotrZSL **[REGULAR]** — Add options and table with info what converts to what
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666442042) — @PiotrZSL **[REGULAR]** — Table with list of conversions and check options
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666649859) — @PiotrZSL **[REGULAR]** — Table/list anything so users know what is replaced
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666632209) — @njames93 — Author: table is maintenance burden
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666443659) — @PiotrZSL **[REGULAR]** — Should say std::ranges::equal
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#pullrequestreview-2160100422) — @PiotrZSL **[REGULAR]** — Documentation requires some love
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442727630) — @PiotrZSL **[REGULAR]** — List types in a table

### Document other benefits and limitations accurately (ODR, linkage, first declaration)

- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1587310081) — @PiotrZSL **[REGULAR]** — Mention other benefit: avoid ODR violations
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1587384919) — @firewave **[REGULAR]** — static does not prevent ODR violations; anonymous namespaces needed (disputed)
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1587398441) — @PiotrZSL **[REGULAR]** — Reviewer cites standard: internal linkage prevents extern access
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1587400756) — @firewave **[REGULAR]** — Researched C++11/C++14 linkage corner cases with cppreference
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1598883072) — @PiotrZSL **[REGULAR]** — Docs should mention check handles first declaration
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#pullrequestreview-2161039754) — @5chmidti **[REGULAR]** — Document template function decl limitation
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2265256389) — @whisperity **[REGULAR]** — Mention analyzer iterator checkers

### Documentation grammar and punctuation: periods, wording, consistent terms

- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666441309) — @PiotrZSL **[REGULAR]** — Nit: period after
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667695488) — @EugeneZelenko **[REGULAR]** — With a Boost ranges version instead
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1688132361) — @EugeneZelenko **[REGULAR]** — rst wording suggestions for opening sentence
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1688133384) — @EugeneZelenko **[REGULAR]** — Wording suggestion for begin/end swap
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1693345986) — @5chmidti **[REGULAR]** — Grammar nit passed as an
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1693347689) — @5chmidti **[REGULAR]** — Example categorised under wrong heading (Mismatched Begin/End)
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1693348239) — @5chmidti **[REGULAR]** — Use End capitalised in caption

### Documentation: avoid 'This check'; start with verb like 'Finds'; use ``double`` ticks for code

- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094518151) — @vbvictor **[REGULAR]** — Avoid This check; look at other release notes
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094518191) — @vbvictor **[REGULAR]** — Language constructs in double ticks
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2100567531) — @vbvictor **[REGULAR]** — Description should start with Finds
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2084792796) — @EugeneZelenko **[REGULAR]** — Sync with Release Notes; omit This check
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#discussion_r2483760652) — @vbvictor **[REGULAR]** — We tend to omit this check lately
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#discussion_r2483761569) — @vbvictor **[REGULAR]** — Separate first sentence from the rest
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418544398) — @zwuis **[REGULAR]** — Always use double backquote for code
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094523161) — @vbvictor **[REGULAR]** — Use .. code-block:: c++
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777233360) — @EugeneZelenko **[REGULAR]** — Separate with newline and reformulate
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2906503846) — @EugeneZelenko **[REGULAR]** — Find common idioms wording
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2907008429) — @localspook **[REGULAR]** — Finds common idioms; same in release notes and header
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2907017546) — @localspook **[REGULAR]** — Header should match first line of docs and release notes
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2906507686) — @EugeneZelenko **[REGULAR]** — Sync release notes with docs first statement
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2907010377) — @localspook **[REGULAR]** — Use becomes in examples
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2908506996) — @EugeneZelenko **[REGULAR]** — Adjust first column width to content
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2906555878) — @vbvictor **[REGULAR]** — Document only has_one_bit supported for now
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2869530022) — @localspook **[REGULAR]** — Remove repeated phrase
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3529714591) — @EugeneZelenko **[REGULAR]** — Sync release notes with doc first statement
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3529335679) — @zwuis **[REGULAR]** — Demonstrate the problem after removing case substatement

### Contributor guide: read Contributing.html (making your check robust, documenting your check)

- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#pullrequestreview-2849007050) — @vbvictor **[REGULAR]** — Read clang-tidy Contributing doc
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094543360) — @vbvictor **[REGULAR]** — Full list of style issues in CodingStandards; helpful for large contributions
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094560993) — @vbvictor **[REGULAR]** — Use root .clang-tidy with clangd --clang-tidy
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094548370) — @dl8sd11 — New contributor asks for .clang-tidy config for LLVM style
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#issuecomment-2889016881) — @dl8sd11 — First-time contributor apologises for missing conventions

### Keep docs and list.rst in sync (C++ standard/doc synchronisation)

- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094519602) — @vbvictor **[REGULAR]** — list.rst: no auto fix-its marking
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094519784) — @vbvictor **[REGULAR]** — Sync release notes with docs
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094520097) — @vbvictor **[REGULAR]** — Header comment same sentence as release notes
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2100551466) — @vbvictor **[REGULAR]** — Sync header with release notes and docs

### Documentation wording polish

- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094543766) — @vbvictor **[REGULAR]** — Wording suggestion
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094543920) — @vbvictor **[REGULAR]** — Wording suggestion
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094544594) — @vbvictor **[REGULAR]** — Wording suggestion
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094570304) — @PiotrZSL **[REGULAR]** — Try not to start with also
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777237459) — @EugeneZelenko **[REGULAR]** — Wording suggestion
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1778581762) — @EugeneZelenko **[REGULAR]** — Make first statement as in Release Notes
- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#discussion_r2294473642) — @EugeneZelenko **[REGULAR]** — STL instead of standard library
- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#discussion_r2296095183) — @EugeneZelenko **[REGULAR]** — Wording suggestion
- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#discussion_r2312653166) — @5chmidti **[REGULAR]** — Also add uninitialized_copy to docs
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2119222628) — @EugeneZelenko **[REGULAR]** — Wording suggestion
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2119222999) — @EugeneZelenko **[REGULAR]** — 80 chars limit
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2352742590) — @EugeneZelenko **[REGULAR]** — 80 chars limit

### Header comment, release notes and docs should be same

- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777750595) — @5chmidti **[REGULAR]** — Comment, doc first part, release notes should be the same
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2376032181) — @EugeneZelenko **[REGULAR]** — Header doc link comment suggestion
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2466730818) — @localspook **[REGULAR]** — Header doc link in bugprone path suggestion
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418027070) — @EugeneZelenko **[REGULAR]** — Header doc link suggestion
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#discussion_r2483761088) — @vbvictor **[REGULAR]** — Doc wording nit

### Documentation: punctuation, separators and option formatting consistent with other checks

- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2700383428) — @EugeneZelenko **[REGULAR]** — Standardize on semicolon or colon
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705279416) — @NagyDonat **[REGULAR]** — Semicolon or comma? actionable?
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705409492) — @EugeneZelenko **[REGULAR]** — Use the separator that is used more frequently
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2708996447) — @balazske — ; used at most places
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2727534564) — @NagyDonat **[REGULAR]** — Use doubled backticks for monospace text in RST
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2728122411) — @EugeneZelenko **[REGULAR]** — Option names and values use single back-ticks
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2770115656) — @EugeneZelenko **[REGULAR]** — Default value wording suggestion
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535199607) — @EugeneZelenko **[REGULAR]** — Missing punctuation at end
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2538696648) — @EugeneZelenko **[REGULAR]** — Missing punctuation
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535200620) — @EugeneZelenko **[REGULAR]** — Excessive newline
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2732694774) — @EugeneZelenko **[REGULAR]** — Rephrase To still check

### Do not duplicate docs silently; mark duplicates and cross link

- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705483400) — @NagyDonat **[REGULAR]** — Copy paragraph; add RST comments marking duplicated content
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2769919100) — @NagyDonat **[REGULAR]** — Cross link done

### Documentation: link to authoritative sources (standard, open-std) and avoid links that may break

- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2969305090) — @zeyi2 **[REGULAR]** — Link to standard or cppreference
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2971353129) — @mkindahl — Added link to open-std
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2909863918) — @vbvictor **[REGULAR]** — Avoid link in code comment; describe pattern in words to avoid broken links
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2869224837) — @vbvictor **[REGULAR]** — Reference C++ Core Guidelines rule

## 11. Release notes

### Release notes: short one-sentence description, no marketing sentences

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1394382604) — @PiotrZSL **[REGULAR]** — No need for 'both readability and performance' in release notes
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458043657) — @PiotrZSL **[REGULAR]** — Part about improving readability not needed in release notes
- [PR #210548 (open)](https://github.com/llvm/llvm-project/pull/210548#discussion_r3610857602) — @EugeneZelenko **[REGULAR]** — Synchronize with first statement in documentation
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501201828) — @PiotrZSL **[REGULAR]** — Wrap on 80 characters
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501202633) — @PiotrZSL **[REGULAR]** — Sync with release notes
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1589265759) — @SimplyDanny **[REGULAR]** — Suggests concise description of what check detects
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666893879) — @EugeneZelenko **[REGULAR]** — Missing period; same in other description
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667695338) — @EugeneZelenko **[REGULAR]** — Wording suggestion
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1693345524) — @5chmidti **[REGULAR]** — Wording: where they -> that
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2084790559) — @EugeneZelenko **[REGULAR]** — One sentence suggestion
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2349403099) — @EugeneZelenko **[REGULAR]** — One sentence is enough
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2445114051) — @EugeneZelenko **[REGULAR]** — Release notes wording
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777231824) — @EugeneZelenko **[REGULAR]** — Reformulate with own words; reference belongs in docs
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777886923) — @EugeneZelenko **[REGULAR]** — Should be single sentence; explanations in docs
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418027398) — @EugeneZelenko **[REGULAR]** — Release notes wording

### Release notes: keep new checks alphabetically sorted in the New checks section

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459065331) — @5chmidti **[REGULAR]** — Move after other readability checks so list is sorted alphabetically
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2146703070) — @vbvictor **[REGULAR]** — Place in alphabetical order by check name
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496371084) — @EugeneZelenko **[REGULAR]** — Keep alphabetical order by check name
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1589994759) — @EugeneZelenko **[REGULAR]** — Keep alphabetical order by check name
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535223641) — @vbvictor **[REGULAR]** — 80 char limit in release notes
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2349404277) — @EugeneZelenko **[REGULAR]** — Keep alphabetical order
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2106460366) — @EugeneZelenko **[REGULAR]** — Alphabetical order in list

### Do not touch unrelated lines in ReleaseNotes.rst

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1633762797) — @PiotrZSL **[REGULAR]** — Revert this small change
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1633762880) — @PiotrZSL **[REGULAR]** — Revert this small change

### Release notes: must add an entry for a new check

- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#pullrequestreview-3673209147) — @EugeneZelenko **[REGULAR]** — Please add entry to Release Notes
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#pullrequestreview-3988208133) — @EugeneZelenko **[REGULAR]** — Also missing release notes entry
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4108608462) — @mkindahl — Author adds release note entry
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3529714591) — @EugeneZelenko **[REGULAR]** — Release notes sync with docs
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2906507686) — @EugeneZelenko **[REGULAR]** — Release notes sync with docs

## 12. LLVM coding standards, clang-format, comments, naming, auto, includes

### Do not use auto unless the type is spelled in the same statement or an iterator; use const auto * for pointers

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1394440572) — @EugeneZelenko **[REGULAR]** — Do not use auto unless type spelled in same statement or iterator
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1432872293) — @EugeneZelenko **[REGULAR]** — Same rule in other places
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449263251) — @EugeneZelenko **[REGULAR]** — const auto * since type spelled in same statement
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1450605626) — @EugeneZelenko **[REGULAR]** — const auto *
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1477554451) — @EugeneZelenko **[REGULAR]** — auto should not be used here
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1477583353) — @EugeneZelenko **[REGULAR]** — auto allowed in casts since type explicit
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1441044219) — @EugeneZelenko **[REGULAR]** — Should be const auto *
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462401859) — @PiotrZSL **[REGULAR]** — auto -> StringRef
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460571295) — @5chmidti **[REGULAR]** — Use const auto*, const char* or const StringRef
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666892660) — @EugeneZelenko **[REGULAR]** — auto should not be used, type not spelled
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666892891) — @EugeneZelenko **[REGULAR]** — Ditto
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#discussion_r1688130088) — @EugeneZelenko **[REGULAR]** — Don't use auto unless type spelled
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2084788652) — @EugeneZelenko **[REGULAR]** — Do not use auto unless type stated
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2100539067) — @vbvictor **[REGULAR]** — Use explicit type instead of auto
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2445111630) — @EugeneZelenko **[REGULAR]** — auto not to be used
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2084789438) — @EugeneZelenko **[REGULAR]** — Ditto

### Use LLVM CamelCase variable names; run clang-tidy with the repo .clang-tidy over new files

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1888184040) — @5chmidti **[REGULAR]** — LLVM uses CamelCase; top-level .clang-tidy enforces; run clang-tidy to fix
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457495352) — @5chmidti **[REGULAR]** — Run clang-tidy readability-identifier-naming -fix on file
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#pullrequestreview-2947922540) — @vbvictor **[REGULAR]** — Run clang-tidy over your file and fix errors, clangd can detect them
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462400089) — @PiotrZSL **[REGULAR]** — Free functions should be camelCase per coding standard
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460565908) — @5chmidti **[REGULAR]** — Rename to UseMax and FunctionName
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667084361) — @5chmidti **[REGULAR]** — index -> Index
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667067120) — @5chmidti **[REGULAR]** — Name field Signatures consistently
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667067319) — @5chmidti **[REGULAR]** — Signature -> Signatures
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2969286535) — @zeyi2 **[REGULAR]** — ASCII hyphens instead of UTF-8 em-dash

### Do not use braces around single statements

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446482403) — @PiotrZSL **[REGULAR]** — Not needed {} for single statement
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446482743) — @PiotrZSL **[REGULAR]** — Not needed {} for single statement
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2146697827) — @vbvictor **[REGULAR]** — Avoid braces for single if-stmt
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462114698) — @PiotrZSL **[REGULAR]** — Single statement if/else does not need {}
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421365545) — @PiotrZSL **[REGULAR]** — Not needed (removal)
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667125043) — @5chmidti **[REGULAR]** — Body shouldn't be compound statement
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667125680) — @5chmidti **[REGULAR]** — Single statement no compound
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667125833) — @5chmidti **[REGULAR]** — Single statements no compounds
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667126008) — @5chmidti **[REGULAR]** — Single statement no compound
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667126322) — @5chmidti **[REGULAR]** — Single statement no compound
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2256309861) — @5chmidti **[REGULAR]** — Control statements with compound around single statement; remove
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#pullrequestreview-2205546833) — @5chmidti **[REGULAR]** — LGTM minus single-statement compounds
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1589264443) — @SimplyDanny **[REGULAR]** — Unnecessary braces/statement
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094543360) — @vbvictor **[REGULAR]** — Avoid braces for single if
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2415543117) — @ojhunt — LLVM style: single statement no brace
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624840503) — @localspook **[REGULAR]** — Prefer omitting braces

### Use const where possible and avoid std::move on rvalue return values

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1457521218) — @5chmidti **[REGULAR]** — These can be declared const
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458976089) — @5chmidti **[REGULAR]** — Context can be const
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458976543) — @5chmidti **[REGULAR]** — Add const here as well
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458980415) — @5chmidti **[REGULAR]** — Do not move this return value, already an rvalue
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458980565) — @5chmidti **[REGULAR]** — Do not move this return value, already an rvalue
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462400481) — @PiotrZSL **[REGULAR]** — Op is an enum, no need for reference
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462401283) — @PiotrZSL **[REGULAR]** — Pass StringRef by value (keep const)
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1496370441) — @EugeneZelenko **[REGULAR]** — Should be const; same for similar variables

### Use Source/LangOpts/Result helpers instead of re-deriving from Context; avoid redundant parentheses

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1458982656) — @5chmidti **[REGULAR]** — Use Source from above and const auto &LO = Context.getLangOpts()
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1477507759) — @5chmidti **[REGULAR]** — Use Result.Context-> instead of dereferencing in parentheses
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1477507797) — @5chmidti **[REGULAR]** — Result provides SourceManager field
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1477516119) — @5chmidti **[REGULAR]** — Remove not needed parentheses
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468938415) — @PiotrZSL **[REGULAR]** — *Result.Context is short, use instead of alias
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1469108601) — @PiotrZSL **[REGULAR]** — Assign binary operator types to local variables

### Do not pass bool literals as 0/1 and avoid unused includes/members/variables

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459916230) — @5chmidti **[REGULAR]** — Do not use 0 for false
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459916486) — @5chmidti **[REGULAR]** — Do not use 1 for true
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460610717) — @5chmidti **[REGULAR]** — Unused include <optional>
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468501827) — @felix642 — ASTContext variable never used
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462401023) — @PiotrZSL **[REGULAR]** — UseMax not used, remove
- [PR #83716 (merged)](https://github.com/llvm/llvm-project/pull/83716#discussion_r1515127006) — @5chmidti **[REGULAR]** — init is unused
- [PR #83716 (merged)](https://github.com/llvm/llvm-project/pull/83716#discussion_r1517035212) — @5chmidti **[REGULAR]** — This is unused
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2160116698) — @vbvictor **[REGULAR]** — Unused include?
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#discussion_r1397142077) — @nicovank **[REGULAR]** — stddef.h change only for tests
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374449) — @PiotrZSL **[REGULAR]** — vector and string not used
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1338054287) — @EugeneZelenko **[REGULAR]** — Include llvm/ADT/StringRef.h
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2175928030) — @vbvictor **[REGULAR]** — Remove this using
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2176651901) — @vbvictor **[REGULAR]** — One using instead of individual ones; clang-tidy shouldn't warn on this line
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667081861) — @5chmidti **[REGULAR]** — Unused header
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666423647) — @PiotrZSL **[REGULAR]** — Nit: static, keep this private
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666439844) — @PiotrZSL **[REGULAR]** — Nit: BeginArg = 0U
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667006962) — @5chmidti **[REGULAR]** — Fix ordering of CMakeLists entries
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666439038) — @PiotrZSL **[REGULAR]** — Drop FIXME
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1666623197) — @njames93 — Author inlines one-call helper

### Header/source hygiene: class description in header, defaulted destructor not declared, no excessive newlines

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1337855722) — @5chmidti **[REGULAR]** — Missing class description in header
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1337857741) — @5chmidti **[REGULAR]** — Don't declare/define defaulted destructor
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1338053341) — @EugeneZelenko **[REGULAR]** — Excessive newline
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446476989) — @PiotrZSL **[REGULAR]** — Remove prefix space
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r2175935507) — @vbvictor **[REGULAR]** — Left empty line
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449263771) — @EugeneZelenko **[REGULAR]** — Remove FIXME:
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1449267123) — @EugeneZelenko **[REGULAR]** — Excessive newlines
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1450607767) — @EugeneZelenko **[REGULAR]** — Excessive newline
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451557721) — @EugeneZelenko **[REGULAR]** — Separate with newline
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1477555519) — @EugeneZelenko **[REGULAR]** — Separate with newline
- [PR #83716 (merged)](https://github.com/llvm/llvm-project/pull/83716#discussion_r1515110383) — @5chmidti **[REGULAR]** — Virtual overrides normally in header
- [PR #83716 (merged)](https://github.com/llvm/llvm-project/pull/83716#discussion_r1515163563) — @PiotrZSL **[REGULAR]** — Virtual functions in .cpp; no gain in header
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#pullrequestreview-3705307150) — @zeyi2 **[REGULAR]** — Code LGTM
- [PR #184009 (open)](https://github.com/llvm/llvm-project/pull/184009#discussion_r2992217134) — @zeyi2 **[REGULAR]** — Unused function in patch (LexerUtils.h)
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3527802811) — @zwuis **[REGULAR]** — Redundant condition isStaticLocal
- [PR #210548 (open)](https://github.com/llvm/llvm-project/pull/210548#discussion_r3610857602) — @EugeneZelenko **[REGULAR]** — Sync release notes with first statement in docs

### Code structure: extract large conditions into static functions, split compound ifs, early return

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462285395) — @PiotrZSL **[REGULAR]** — Extract big if conditions into static functions
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462321363) — @PiotrZSL **[REGULAR]** — Split into 2 ifs
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462116052) — @PiotrZSL **[REGULAR]** — Code duplicate between those 2 returns
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462108036) — @PiotrZSL **[REGULAR]** — Move behind line 78, not used until there
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462118819) — @PiotrZSL **[REGULAR]** — Assign opcode to local variable
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462320178) — @PiotrZSL **[REGULAR]** — Just take FunctionName as argument
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1462407482) — @PiotrZSL **[REGULAR]** — Replace UseMax bool with StringRef FunctionName
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1459962417) — @5chmidti **[REGULAR]** — Single lambda that builds whole replacement string
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468937900) — @PiotrZSL **[REGULAR]** — Used only in lambda, call getOpcodeStr there
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468937922) — @PiotrZSL **[REGULAR]** — Can be moved into lambda
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468938525) — @PiotrZSL **[REGULAR]** — Check !isNull rather than extra bool
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446487769) — @PiotrZSL **[REGULAR]** — else return;
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446487225) — @PiotrZSL **[REGULAR]** — Also check UnresolvedGetPtr
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446487391) — @PiotrZSL **[REGULAR]** — Also check UnresolvedGetCall
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442723682) — @PiotrZSL **[REGULAR]** — Early exit when no fix
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#discussion_r1442717083) — @PiotrZSL **[REGULAR]** — Check other suffixes
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1511288670) — @PiotrZSL **[REGULAR]** — This should be in single line
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501195300) — @PiotrZSL **[REGULAR]** — Interesting formatting; merge into one line unless clang-format does it
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501854995) — @PiotrZSL **[REGULAR]** — Do not add something that is not needed
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#discussion_r1589994670) — @EugeneZelenko **[REGULAR]** — Please merge into single line
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667104565) — @5chmidti **[REGULAR]** — Sort right after creation
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#discussion_r1667118289) — @5chmidti **[REGULAR]** — Pass Diag instead of Fixes

### Remove obvious/unrelated comments and unnecessary members

- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535183520) — @vbvictor **[REGULAR]** — Remove unrelated obvious comments
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2637787849) — @vbvictor **[REGULAR]** — Remove redundant obvious comments
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535191926) — @vbvictor **[REGULAR]** — Does it need to be class member rather than static function?
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2538404410) — @denzor200 **[REGULAR]** — Changed to static function
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2548563354) — @zwuis **[REGULAR]** — Should be moved to .cpp
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2549991963) — @vbvictor **[REGULAR]** — Do we need it?
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2549990286) — @vbvictor **[REGULAR]** — static bool haveSameSignatures naming
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2549998319) — @vbvictor **[REGULAR]** — Make just 2 assignments for readability
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2649962082) — @vbvictor **[REGULAR]** — Remove std::move later, add const
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2644972601) — @zwuis **[REGULAR]** — Simplify with one return expression
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2644974022) — @zwuis **[REGULAR]** — Typo shold
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2541881339) — @zwuis **[REGULAR]** — Use StringRef
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418548914) — @zwuis **[REGULAR]** — Simplify returns
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418552536) — @zwuis **[REGULAR]** — Use if with initializer
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418554154) — @zwuis **[REGULAR]** — Unnecessary continue
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418557739) — @zwuis **[REGULAR]** — More specific name than Field
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418575354) — @zwuis **[REGULAR]** — Return V.Possible directly
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418580996) — @zwuis **[REGULAR]** — Call lambda immediately rather than std::invoke
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418582395) — @zwuis **[REGULAR]** — return Func && Func->isConstexpr()
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418589707) — @zwuis **[REGULAR]** — Simplify RDecl check
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2422366492) — @zwuis **[REGULAR]** — Unused variable?
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624735225) — @localspook **[REGULAR]** — Use SourceRange initializer suggestion
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624759657) — @localspook **[REGULAR]** — Use size_t NumInitializations
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624824462) — @localspook **[REGULAR]** — Use llvm::isa
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624840503) — @localspook **[REGULAR]** — Omit braces on lambda when possible
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624855646) — @localspook **[REGULAR]** — SourceRange suggestion
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624863176) — @localspook **[REGULAR]** — SourceRange suggestion
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2624869755) — @localspook **[REGULAR]** — Comment wording

### File header comment banner must match LLVM exact form

- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418026212) — @EugeneZelenko **[REGULAR]** — Header banner line
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2376029864) — @EugeneZelenko **[REGULAR]** — Header banner line
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2376031638) — @EugeneZelenko **[REGULAR]** — Header banner line in .h
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#discussion_r2418026750) — @EugeneZelenko **[REGULAR]** — Header banner line in .h

### Avoid excessive newlines and unintended rebase artifacts

- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2119222134) — @EugeneZelenko **[REGULAR]** — Excessive newline
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2352745510) — @EugeneZelenko **[REGULAR]** — Newlines do not improve readability
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2352987785) — @EugeneZelenko **[REGULAR]** — Remove lines
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2118716505) — @EugeneZelenko **[REGULAR]** — Rebase artifact in ReleaseNotes
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2084791290) — @EugeneZelenko **[REGULAR]** — Unintended change in ReleaseNotes?
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777224508) — @EugeneZelenko **[REGULAR]** — Merge with previous line
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2118716131) — @EugeneZelenko **[REGULAR]** — Should be two lines
- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#discussion_r2299464696) — @localspook **[REGULAR]** — static constexpr array of pairs
- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#discussion_r2299503445) — @localspook **[REGULAR]** — ArrayRef view of static const data has no lifetime issue
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#discussion_r1777756893) — @5chmidti **[REGULAR]** — Nit const CXXMethodDecl*
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2466916358) — @localspook **[REGULAR]** — Avoid repeating type name
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2638783109) — @zwuis **[REGULAR]** — Unused include?
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#discussion_r2645494540) — @vbvictor **[REGULAR]** — include-cleaner handles unused includes
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#discussion_r2094520984) — @vbvictor **[REGULAR]** — Messages lowercase start, no dot

## 13. PR hygiene (scope, title/description format, one check per PR, rebase, unrelated changes, responsiveness, AI-use disclosure, author understanding of own code)

### Squash/rebase carefully; do not leave merge garbage or duplicated lines in list.rst/CMake/ReleaseNotes

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1446474565) — @PiotrZSL **[REGULAR]** — list.rst incorrectly rebased; regenerate it
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-2243612855) — @PiotrZSL **[REGULAR]** — Still merge conflicts and duplicated lines
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1879345913) — @EugeneZelenko **[REGULAR]** — Reviewer explains interactive rebase/fixup flow
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1887963169) — @Endilll — Use git merge to update PR; squash is the only merge option
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1414631787) — @pizzud — Author: bad merge duplicated CMake line
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1442274593) — @PiotrZSL **[REGULAR]** — Pushes did not go through as author claimed

### Be responsive and keep the PR alive; ping policy and release branch deadlines

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1902052916) — @PiotrZSL **[REGULAR]** — Reminder that release branch-out is in 3 days
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1981309710) — @PiotrZSL **[REGULAR]** — Asks if author plans to finish
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-2933983350) — @vbvictor **[REGULAR]** — Asks if author wishes to continue; LLVM 21 release timing
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#issuecomment-1902038612) — @PiotrZSL **[REGULAR]** — Asks if author plans to finish before branch-out
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#issuecomment-2159171437) — @PiotrZSL **[REGULAR]** — Asks again before next branch-out; limited scope is fine
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1837972014) — @PiotrZSL **[REGULAR]** — Postpone to next release when bugs remain
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1925872840) — @11happy — Author pings after a week of inactivity
- [PR #210548 (open)](https://github.com/llvm/llvm-project/pull/210548#issuecomment-5093318289) — @vbvictor **[REGULAR]** — Reviewer busy; will review after another check merged
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1837334572) — @PiotrZSL **[REGULAR]** — Branch-out tomorrow, could merge, continue in follow-up PR
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#issuecomment-1976749717) — @isuckatcs — Author pings reviewers after a week
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2996630037) — @EugeneZelenko **[REGULAR]** — Rebase from main request
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#pullrequestreview-2202288399) — @5chmidti **[REGULAR]** — Early in release cycle so time to address FIXMEs
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#issuecomment-2214918437) — @PiotrZSL **[REGULAR]** — Author lost commit access; reviewers can merge
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3581397904) — @vbvictor **[REGULAR]** — Author hasn't had time; next review round after update
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3949427837) — @shafik — Ping from reviewer on stalled PR
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#pullrequestreview-3527310409) — @5chmidti **[REGULAR]** — Author back on it after pause
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-6195779247) — @seanm — Merge conflicts: rebase requested
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#issuecomment-3478668231) — @zeyi2 **[REGULAR]** — Silent ping after resolving conflicts
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#issuecomment-3476926569) — @segoon — Author asks about progress
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#issuecomment-3477112431) — @EugeneZelenko **[REGULAR]** — Wait for other reviewers; I mostly check docs
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#issuecomment-3516693676) — @segoon — Author pings reviewers for next steps
- [PR #139525 (open)](https://github.com/llvm/llvm-project/pull/139525#discussion_r2388961684) — @segoon — Author asks reviewers to decide
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#issuecomment-2398343077) — @EugeneZelenko **[REGULAR]** — Reviewer only checks documentation; wants active developers to look
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#issuecomment-2398337361) — @isuckatcs — Author asks docs reviewer to re-review
- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#issuecomment-3215336120) — @vbvictor **[REGULAR]** — Ping
- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#issuecomment-3152592796) — @vbvictor **[REGULAR]** — CC downstream maintainer of LLVM code for impact
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#issuecomment-2910231514) — @dl8sd11 — First-time contributor asks for merge
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#pullrequestreview-2867072338) — @HerrCai0907 **[REGULAR]** — LGTM; ping if no write permission
- [PR #210548 (open)](https://github.com/llvm/llvm-project/pull/210548#issuecomment-5017229356) — @lucasly-ba — Author tells reviewer it should be good after changes
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#issuecomment-4027623105) — @serge-sans-paille — Most comments addressed, macro question needs clarification

### Split follow-up features into separate PRs; a first iteration may cover limited scope

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#pullrequestreview-1759713327) — @PiotrZSL **[REGULAR]** — Consider adding ends_with in separate PR after merge
- [PR #83716 (merged)](https://github.com/llvm/llvm-project/pull/83716#discussion_r1515173720) — @PiotrZSL **[REGULAR]** — Operator support considered a v1.0 simplification
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1816316302) — @PiotrZSL **[REGULAR]** — std::max nesting is for another PR
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1832506332) — @5chmidti **[REGULAR]** — Follow-up PR fine for ternary/else cases
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1861635457) — @felix642 — Foundation decent; extend in later PRs
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-2933983350) — @vbvictor **[REGULAR]** — OK not to cover all cases in first iteration
- [PR #76065 (open)](https://github.com/llvm/llvm-project/pull/76065#issuecomment-2159171437) — @PiotrZSL **[REGULAR]** — Fine to land limited scope (explicit casts only)
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1812785933) — @nicovank **[REGULAR]** — Author defers ends_with and compare patterns
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#pullrequestreview-1773628211) — @PiotrZSL **[REGULAR]** — Reviewer suggests expanding scope to memset
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#pullrequestreview-1914519548) — @PiotrZSL **[REGULAR]** — Merge and push fixes in separate PR
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3647471529) — @5chmidti **[REGULAR]** — Original PR split per C++ standard for better review experience
- [PR #162741 (open)](https://github.com/llvm/llvm-project/pull/162741#issuecomment-3643653949) — @enh-google — Users want if constexpr; follow-up
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#pullrequestreview-3482445133) — @zwuis **[REGULAR]** — Inline namespace tests as improvement
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#issuecomment-4024363596) — @serge-sans-paille — Future rotl/rotr extension planned separately
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#issuecomment-3800113002) — @zwuis **[REGULAR]** — OK leaving PR as is for auto handling

### Respond to every review comment (reply 'Done'); reviewers mark threads resolved

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1847880427) — @PiotrZSL **[REGULAR]** — Reviewer should mark resolved after checking, author replies 'Done'
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1887985405) — @pizzud — Start review button batches comments to reduce email
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1887963169) — @Endilll — Use Start review to reduce notifications

### Commit email privacy: set a public commit email, since maintainers merge on your behalf

- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1836822778) — @PiotrZSL **[REGULAR]** — Check GitHub email privacy or PR merged as noreply
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1838252618) — @PiotrZSL **[REGULAR]** — Commit email matters; may need force push
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1928134209) — @PiotrZSL **[REGULAR]** — Change email privacy settings or merged with noreply
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1836073156) — @nicovank **[REGULAR]** — Author lacks commit access, asks reviewer to merge
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#issuecomment-2214910956) — @njames93 — Author without commit access asks reviewer to merge

### Author must be able to explain and debug their own code; do not ask reviewers to do the work

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1894205224) — @11happy — Author unable to fix macro handling asks for guidance
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1460611988) — @11happy — Author cannot tell whether field is initialized
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468582310) — @11happy — Author unsure how to remove unused ASTContext
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1467349198) — @11happy — Author claims variable used but it was only debug
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1463708412) — @11happy — Author asks reviewer how to move forward
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1450717910) — @11happy — Author unsure about missing bracket
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#issuecomment-1911255577) — @11happy — Author reports learning matchers in depth after fixing bugs
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1468978953) — @11happy — Author realises solution was simpler than what he built
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2254227192) — @njames93 — Author explains the findings in detail
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3536635124) — @OmarAzizi — Author admits a doc claim was assumed without testing
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3529203670) — @OmarAzizi — Author explains each excluded matcher condition
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4106154496) — @mkindahl — Author reflects on naming rationale
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3527802811) — @zwuis **[REGULAR]** — Reviewer asks to explain why constexpr and hasAttrs excluded
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#discussion_r2908466729) — @serge-sans-paille — Author unsure about macro expansion semantics; asks for clarification

### Reviewer iteration cost: front-load edge cases so reviews do not need many rounds

- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1833875779) — @5chmidti **[REGULAR]** — Sorry for making this so iterative
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#pullrequestreview-1834199379) — @felix642 — More comments on minor issues
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1461133051) — @felix642 — Apologises for iterative feedback; one more test

### Run clang-format (git clang-format) before pushing

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#discussion_r1412672136) — @pizzud — Author notes unexpected shuffles by clang-format
- [PR #77816 (merged)](https://github.com/llvm/llvm-project/pull/77816#discussion_r1451551831) — @EugeneZelenko **[REGULAR]** — Run clang-format on file
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#pullrequestreview-2947922540) — @vbvictor **[REGULAR]** — Run clang-tidy and fix errors; CI formatting runs need approval
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2549994551) — @vbvictor **[REGULAR]** — Clang-format will flag after rebase

### CI needs approval for first-time contributors; ping reviewer when ready

- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-2971381478) — @vbvictor **[REGULAR]** — Ping me when done to test CI; approvals needed for every run

### Prefer pushing review fixes as additional commits instead of merge+rebase

- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#pullrequestreview-2163924413) — @PiotrZSL **[REGULAR]** — Easier to track what changed between first review and fixes
- [PR #67467 (open)](https://github.com/llvm/llvm-project/pull/67467#issuecomment-1887963169) — @Endilll — Use git merge to bring up to date
- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2996630037) — @EugeneZelenko **[REGULAR]** — Please rebase from main (conflict)
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4106163216) — @mkindahl — Author adds review fixes as separate commit, to be squashed before merge

### Run the check against the project and publish results (gist) before review

- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#issuecomment-2254227192) — @njames93 — Ran on llvm and clang with gist link

### Reviews by multiple maintainers: wait for another approval

- [PR #99917 (open)](https://github.com/llvm/llvm-project/pull/99917#pullrequestreview-2205546833) — @5chmidti **[REGULAR]** — LGTM but wait for another review please
- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#pullrequestreview-2098160452) — @PiotrZSL **[REGULAR]** — Accept as fine for 1.0 version; fixes later
- [PR #97764 (merged)](https://github.com/llvm/llvm-project/pull/97764#pullrequestreview-2163924413) — @PiotrZSL **[REGULAR]** — Looks good enough
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#pullrequestreview-2332568329) — @5chmidti **[REGULAR]** — LGTM but keep open for other reviewers
- [PR #110099 (merged)](https://github.com/llvm/llvm-project/pull/110099#pullrequestreview-2358976804) — @NagyDonat **[REGULAR]** — Second approval
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#pullrequestreview-3758038190) — @NagyDonat **[REGULAR]** — Wait for docs reviewer and earlier requester
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#pullrequestreview-3758880798) — @zeyi2 **[REGULAR]** — Code LGTM
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#pullrequestreview-3611034875) — @vbvictor **[REGULAR]** — LGTM
- [PR #162361 (merged)](https://github.com/llvm/llvm-project/pull/162361#issuecomment-3692337606) — @vbvictor **[REGULAR]** — Merge if no objections from current reviewers
- [PR #140388 (merged)](https://github.com/llvm/llvm-project/pull/140388#pullrequestreview-2849036512) — @PiotrZSL **[REGULAR]** — Approved; docs may need improvement
- [PR #165542 (merged)](https://github.com/llvm/llvm-project/pull/165542#pullrequestreview-3407588777) — @vbvictor **[REGULAR]** — LGTM with 80 char fix
- [PR #185435 (merged)](https://github.com/llvm/llvm-project/pull/185435#pullrequestreview-3920330104) — @vbvictor **[REGULAR]** — LGTM with nits; wait for other reviewers
- [PR #177892 (merged)](https://github.com/llvm/llvm-project/pull/177892#pullrequestreview-3705307150) — @zeyi2 **[REGULAR]** — Wait for other reviewers

### Discuss design decisions with other maintainers (ask @-mention) when unsure

- [PR #90830 (merged)](https://github.com/llvm/llvm-project/pull/90830#issuecomment-2094207768) — @HerrCai0907 **[REGULAR]** — Author asks four maintainers about auto-fix design
- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1501325386) — @isuckatcs — Author asks maintainer on note-vs-warning pattern
- [PR #72385 (merged)](https://github.com/llvm/llvm-project/pull/72385#issuecomment-1822965096) — @EugeneZelenko **[REGULAR]** — Reviewer asks other maintainers about module choice
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#discussion_r2705335854) — @NagyDonat **[REGULAR]** — Maintainer asks others about regex support and option name
- [PR #176430 (merged)](https://github.com/llvm/llvm-project/pull/176430#pullrequestreview-3705953729) — @NagyDonat **[REGULAR]** — Remaining open question about option naming
- [PR #152047 (merged)](https://github.com/llvm/llvm-project/pull/152047#issuecomment-3153884385) — @vbvictor **[REGULAR]** — Author adapts after downstream feedback

## 14. AI-assisted / LLM-generated patch remarks (any reviewer remark about AI/LLM/Copilot/ChatGPT/generated code, low-effort PRs, reviewer burden)

### Disclose AI/tool use in the PR/commit (LLVM AI Tool Policy); reviewers can tell from em-dashes and obvious comments

- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#pullrequestreview-4022811978) — @vbvictor **[REGULAR]** — Em-dash and code comments suggest AI authorship; without notice violates AIToolPolicy transparency rule
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4157750927) — @mkindahl — Author confirms using Claude Code; asks where the trailer should go
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4164493558) — @localspook **[REGULAR]** — Reviewer hesitant to take the check without evidence it finds real bugs
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#discussion_r2969286535) — @zeyi2 **[REGULAR]** — Nit: ASCII hyphens rather than UTF-8 em-dash in test file

### Do not leave obvious or redundant comments (typical of generated code)

- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2535183520) — @vbvictor **[REGULAR]** — Remove unrelated obvious comments
- [PR #168406 (open)](https://github.com/llvm/llvm-project/pull/168406#discussion_r2637787849) — @vbvictor **[REGULAR]** — Remove redundant obvious comments

### AI-assisted contributors must still provide evidence of real bugs; reviewer time is limited

- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4164493558) — @localspook **[REGULAR]** — Need evidence stack-buffer usages are significant bugs; otherwise better fit for analyzer
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4322631149) — @mkindahl — Author scans GitHub for stack buffer usages as evidence
- [PR #187637 (open)](https://github.com/llvm/llvm-project/pull/187637#issuecomment-4184116565) — @mkindahl — Author responds with GitHub issue research

### AI tooling is expected to help with doc migration but reviewers still ask authors for Markdown

- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3658361821) — @vbvictor **[REGULAR]** — Maintainers migrate docs using tools + AI; casual contributors can too
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3658317120) — @EugeneZelenko **[REGULAR]** — Ask new check docs in Markdown to reduce future migration
- [PR #207604 (open)](https://github.com/llvm/llvm-project/pull/207604#discussion_r3658299815) — @vbvictor **[REGULAR]** — Allow RST until official release or migration

### Generated skeleton code may carry template patterns; authors must justify them

- [PR #82403 (merged)](https://github.com/llvm/llvm-project/pull/82403#discussion_r1500139723) — @isuckatcs — Author justifies pattern with auto-generated add_new_check.py template

## 15. Closed-unmerged PRs: why rejected or abandoned (per PR: number, title, reason, evidence links)

### PR #74663 closed unmerged

- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#pullrequestreview-1773628211) — @PiotrZSL **[REGULAR]** — Changes requested: missing tests, lots of issues, suggestion to rename and broaden to copy_n/fill_n; author never revised
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421373267) — @PiotrZSL **[REGULAR]** — Reviewer: code is 'so wrong'; use copy_n
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374586) — @PiotrZSL **[REGULAR]** — Wrong list.rst entry suggests add_new_check.py not used

### PR #152970 closed unmerged

- [PR #152970 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/152970#issuecomment-3173795154) — @flowerhack — Author opened PR in error
- [PR #152970 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/152970#issuecomment-3173808830) — @vbvictor **[REGULAR]** — Reviewer notes existing option covers the use case

### PR #211647 closed unmerged

- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#issuecomment-5070597723) — @steakhal — Closed in favour of another PR after warn_unused attribute suggested
- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#issuecomment-5065628009) — @zwuis **[REGULAR]** — zwuis points at warn_unused attribute
- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#pullrequestreview-4769418939) — @EugeneZelenko **[REGULAR]** — Maybe extend Clang diagnostics
- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#issuecomment-5062413344) — @steakhal — Author: niche use-case, fine to drop

### PR #74663 — [clang-tidy] Replace memcpy with std::copy

- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#pullrequestreview-1773628211) — @PiotrZSL **[REGULAR]** — Changes requested (missing tests, many issues, wrong approach); author never revised
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421373267) — @PiotrZSL **[REGULAR]** — Reviewer says code is wrong; use copy_n
- [PR #74663 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/74663#discussion_r1421374586) — @PiotrZSL **[REGULAR]** — list.rst wrong link: add_new_check.py apparently not used

### PR #152970 — Adds a SuspiciousCopyInRangeLoop check

- [PR #152970 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/152970#issuecomment-3173795154) — @flowerhack — Opened in error by author
- [PR #152970 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/152970#issuecomment-3173808830) — @vbvictor **[REGULAR]** — Existing option performance-for-range-copy WarnOnAllAutoCopies covers it

### PR #211647 — Add llvm-analyzer-unused-program-state-ref check

- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#issuecomment-5070597723) — @steakhal — Closed in favour of warn_unused attribute solution (#211795)
- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#issuecomment-5065628009) — @zwuis **[REGULAR]** — Suggests clang warn_unused attribute
- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#pullrequestreview-4769418939) — @EugeneZelenko **[REGULAR]** — Suggests extending Clang diagnostics instead
- [PR #211647 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/211647#issuecomment-5062413344) — @steakhal — Author concedes niche use case

### PR #113046 — [DRAFT][clang-tidy] modernize-replace-with-stdcopy

- [PR #113046 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/113046#issuecomment-2423943914) — @github-actions[bot] — Draft with only the new-contributor bot comment; no human review; closed unmerged after ~4 months

### PR #194620 — Migrate explicit-constructor check from google to misc and add relative aliases

- [PR #194620 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/194620#issuecomment-4335705589) — @github-actions[bot] — Closed ~19 seconds after opening (no human comments); only clang-format bot warning remained
- [PR #194620 (closed-unmerged)](https://github.com/llvm/llvm-project/pull/194620#issuecomment-4335700057) — @llvmbot — Auto summary: 16-file patch for alias migration, closed immediately by author

## 16. Other

_No items from this shard._
