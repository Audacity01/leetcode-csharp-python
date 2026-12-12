# LeetCode in C# and Python

[![CI](https://github.com/Audacity01/leetcode-csharp-python/actions/workflows/ci.yml/badge.svg)](https://github.com/Audacity01/leetcode-csharp-python/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![.NET 10](https://img.shields.io/badge/.NET-10-512BD4.svg)](global.json)
[![Python 3.12 | 3.13 | 3.14](https://img.shields.io/badge/python-3.12%20%7C%203.13%20%7C%203.14-3776AB.svg)](pyproject.toml)

LeetCode solutions in C# and Python, side by side and grouped by topic, each with its approach, time and space complexity, and tests in both languages.

> **Status:** practice repository, 24 problems. Solutions written March to April 2026 while practising; in December 2026 the layout was reorganised, both languages got tests, linting and CI, and a few bugs and cross-language differences were fixed (see the commit history).

## What it does

- One folder per problem, `problems/<topic>/<nnnn-slug>/`, holding `Solution.cs`, `solution.py` and a `README.md` with the approach and complexity.
- C# keeps LeetCode's exact class and method signatures (plus nullable annotations) and compiles as one `net10.0` library with analyzers and warnings as errors.
- Python keeps LeetCode's method names, adds type hints and passes `ruff` and `mypy --strict`.
- The same test cases run in both languages (more than 110 per language, xUnit v3 and pytest), with 100% line and branch coverage of the solutions.
- CI runs on every pull request and every push to `main`: format, lint, build, tests with coverage, and a vulnerable-dependency check for each language.

## Quick start

Prerequisites: the [.NET 10 SDK](https://dotnet.microsoft.com/download) (or newer) and Python 3.12 or newer, ideally in a virtual environment. The pip upgrade matches CI; without it, `pip-audit` flags the older pip that new virtual environments ship with.

```bash
dotnet test --solution csharp/LeetCode.slnx
python -m pip install --upgrade pip -e ".[dev]"
pytest
```

## Usage

Run the tests for one problem:

```console
$ pytest -k two_sum
python/tests/test_arrays.py .....                                        [100%]
====================== 5 passed, 168 deselected in 0.32s ======================

$ dotnet test --solution csharp/LeetCode.slnx --filter-method "*TwoSum*"
...
Test run summary: Passed!
  total: 5
  failed: 0
  succeeded: 5
```

To submit a solution on leetcode.com, copy the class from `Solution.cs` without the `namespace` line, or the code from `solution.py` without the `leetcode_common` import. LeetCode predefines `ListNode` and `TreeNode` in both languages, exactly as `csharp/src/LeetCode/Common` and `python/src/leetcode_common` define them here.

## Problems

Numbers link to the problem statement on leetcode.com; names link to the folder with the write-up.

### Arrays

| # | Problem | Difficulty | Pattern | Time | Space | Code |
|---:|---|---|---|---|---|---|
| [1](https://leetcode.com/problems/two-sum/) | [Two Sum](problems/arrays/0001-two-sum/) | Easy | Hash map | O(n) | O(n) | [C#](problems/arrays/0001-two-sum/Solution.cs) · [Python](problems/arrays/0001-two-sum/solution.py) |
| [15](https://leetcode.com/problems/3sum/) | [3Sum](problems/arrays/0015-3sum/) | Medium | Sorting + two pointers | O(n²) | O(1) + sort | [C#](problems/arrays/0015-3sum/Solution.cs) · [Python](problems/arrays/0015-3sum/solution.py) |
| [53](https://leetcode.com/problems/maximum-subarray/) | [Maximum Subarray](problems/arrays/0053-maximum-subarray/) | Medium | Kadane's algorithm | O(n) | O(1) | [C#](problems/arrays/0053-maximum-subarray/Solution.cs) · [Python](problems/arrays/0053-maximum-subarray/solution.py) |
| [121](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | [Best Time to Buy and Sell Stock](problems/arrays/0121-best-time-to-buy-and-sell-stock/) | Easy | One pass, running minimum | O(n) | O(1) | [C#](problems/arrays/0121-best-time-to-buy-and-sell-stock/Solution.cs) · [Python](problems/arrays/0121-best-time-to-buy-and-sell-stock/solution.py) |
| [217](https://leetcode.com/problems/contains-duplicate/) | [Contains Duplicate](problems/arrays/0217-contains-duplicate/) | Easy | Hash set | O(n) | O(n) | [C#](problems/arrays/0217-contains-duplicate/Solution.cs) · [Python](problems/arrays/0217-contains-duplicate/solution.py) |

### Strings

| # | Problem | Difficulty | Pattern | Time | Space | Code |
|---:|---|---|---|---|---|---|
| [3](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | [Longest Substring Without Repeating Characters](problems/strings/0003-longest-substring-without-repeating-characters/) | Medium | Sliding window + last-seen index | O(n) | O(min(n, alphabet)) | [C#](problems/strings/0003-longest-substring-without-repeating-characters/Solution.cs) · [Python](problems/strings/0003-longest-substring-without-repeating-characters/solution.py) |
| [49](https://leetcode.com/problems/group-anagrams/) | [Group Anagrams](problems/strings/0049-group-anagrams/) | Medium | Hash map keyed by sorted word | O(n · k log k) | O(n · k) | [C#](problems/strings/0049-group-anagrams/Solution.cs) · [Python](problems/strings/0049-group-anagrams/solution.py) |
| [125](https://leetcode.com/problems/valid-palindrome/) | [Valid Palindrome](problems/strings/0125-valid-palindrome/) | Easy | Two pointers | O(n) | O(1) | [C#](problems/strings/0125-valid-palindrome/Solution.cs) · [Python](problems/strings/0125-valid-palindrome/solution.py) |
| [242](https://leetcode.com/problems/valid-anagram/) | [Valid Anagram](problems/strings/0242-valid-anagram/) | Easy | Character counts | O(n) | O(k) distinct chars | [C#](problems/strings/0242-valid-anagram/Solution.cs) · [Python](problems/strings/0242-valid-anagram/solution.py) |

### Linked lists

| # | Problem | Difficulty | Pattern | Time | Space | Code |
|---:|---|---|---|---|---|---|
| [21](https://leetcode.com/problems/merge-two-sorted-lists/) | [Merge Two Sorted Lists](problems/linked-lists/0021-merge-two-sorted-lists/) | Easy | Two pointers, dummy head | O(n + m) | O(1) | [C#](problems/linked-lists/0021-merge-two-sorted-lists/Solution.cs) · [Python](problems/linked-lists/0021-merge-two-sorted-lists/solution.py) |
| [141](https://leetcode.com/problems/linked-list-cycle/) | [Linked List Cycle](problems/linked-lists/0141-linked-list-cycle/) | Easy | Fast and slow pointers (Floyd) | O(n) | O(1) | [C#](problems/linked-lists/0141-linked-list-cycle/Solution.cs) · [Python](problems/linked-lists/0141-linked-list-cycle/solution.py) |
| [206](https://leetcode.com/problems/reverse-linked-list/) | [Reverse Linked List](problems/linked-lists/0206-reverse-linked-list/) | Easy | Iterative pointer reversal | O(n) | O(1) | [C#](problems/linked-lists/0206-reverse-linked-list/Solution.cs) · [Python](problems/linked-lists/0206-reverse-linked-list/solution.py) |

### Stacks

| # | Problem | Difficulty | Pattern | Time | Space | Code |
|---:|---|---|---|---|---|---|
| [20](https://leetcode.com/problems/valid-parentheses/) | [Valid Parentheses](problems/stacks/0020-valid-parentheses/) | Easy | Stack | O(n) | O(n) | [C#](problems/stacks/0020-valid-parentheses/Solution.cs) · [Python](problems/stacks/0020-valid-parentheses/solution.py) |
| [150](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | [Evaluate Reverse Polish Notation](problems/stacks/0150-evaluate-reverse-polish-notation/) | Medium | Stack | O(n) | O(n) | [C#](problems/stacks/0150-evaluate-reverse-polish-notation/Solution.cs) · [Python](problems/stacks/0150-evaluate-reverse-polish-notation/solution.py) |
| [155](https://leetcode.com/problems/min-stack/) | [Min Stack](problems/stacks/0155-min-stack/) | Medium | Two stacks (auxiliary min stack) | O(1) per operation | O(n) | [C#](problems/stacks/0155-min-stack/Solution.cs) · [Python](problems/stacks/0155-min-stack/solution.py) |
| [739](https://leetcode.com/problems/daily-temperatures/) | [Daily Temperatures](problems/stacks/0739-daily-temperatures/) | Medium | Monotonic stack | O(n) | O(n) | [C#](problems/stacks/0739-daily-temperatures/Solution.cs) · [Python](problems/stacks/0739-daily-temperatures/solution.py) |

### Trees

| # | Problem | Difficulty | Pattern | Time | Space | Code |
|---:|---|---|---|---|---|---|
| [98](https://leetcode.com/problems/validate-binary-search-tree/) | [Validate Binary Search Tree](problems/trees/0098-validate-binary-search-tree/) | Medium | DFS with bounds | O(n) | O(h) | [C#](problems/trees/0098-validate-binary-search-tree/Solution.cs) · [Python](problems/trees/0098-validate-binary-search-tree/solution.py) |
| [102](https://leetcode.com/problems/binary-tree-level-order-traversal/) | [Binary Tree Level Order Traversal](problems/trees/0102-binary-tree-level-order-traversal/) | Medium | BFS by level | O(n) | O(n) | [C#](problems/trees/0102-binary-tree-level-order-traversal/Solution.cs) · [Python](problems/trees/0102-binary-tree-level-order-traversal/solution.py) |
| [104](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | [Maximum Depth of Binary Tree](problems/trees/0104-maximum-depth-of-binary-tree/) | Easy | Recursive DFS | O(n) | O(h) | [C#](problems/trees/0104-maximum-depth-of-binary-tree/Solution.cs) · [Python](problems/trees/0104-maximum-depth-of-binary-tree/solution.py) |
| [226](https://leetcode.com/problems/invert-binary-tree/) | [Invert Binary Tree](problems/trees/0226-invert-binary-tree/) | Easy | Recursive DFS | O(n) | O(h) | [C#](problems/trees/0226-invert-binary-tree/Solution.cs) · [Python](problems/trees/0226-invert-binary-tree/solution.py) |

### Dynamic programming

| # | Problem | Difficulty | Pattern | Time | Space | Code |
|---:|---|---|---|---|---|---|
| [70](https://leetcode.com/problems/climbing-stairs/) | [Climbing Stairs](problems/dynamic-programming/0070-climbing-stairs/) | Easy | DP (Fibonacci) | O(n) | O(1) | [C#](problems/dynamic-programming/0070-climbing-stairs/Solution.cs) · [Python](problems/dynamic-programming/0070-climbing-stairs/solution.py) |
| [198](https://leetcode.com/problems/house-robber/) | [House Robber](problems/dynamic-programming/0198-house-robber/) | Medium | DP, rolling variables | O(n) | O(1) | [C#](problems/dynamic-programming/0198-house-robber/Solution.cs) · [Python](problems/dynamic-programming/0198-house-robber/solution.py) |
| [300](https://leetcode.com/problems/longest-increasing-subsequence/) | [Longest Increasing Subsequence](problems/dynamic-programming/0300-longest-increasing-subsequence/) | Medium | DP; patience sorting + binary search | O(n²) / O(n log n) | O(n) | [C#](problems/dynamic-programming/0300-longest-increasing-subsequence/Solution.cs) · [Python](problems/dynamic-programming/0300-longest-increasing-subsequence/solution.py) |
| [322](https://leetcode.com/problems/coin-change/) | [Coin Change](problems/dynamic-programming/0322-coin-change/) | Medium | DP (unbounded knapsack) | O(amount · coins) | O(amount) | [C#](problems/dynamic-programming/0322-coin-change/Solution.cs) · [Python](problems/dynamic-programming/0322-coin-change/solution.py) |

## Layout

```text
problems/<topic>/<nnnn-slug>/  Solution.cs, solution.py, README.md (approach and complexity)
csharp/LeetCode.slnx           src/LeetCode compiles problems/**/*.cs; tests/LeetCode.Tests (xUnit v3, Shouldly)
python/src/leetcode_common/    ListNode, TreeNode and the list/tree builders the tests use
python/tests/                  pytest suites, one per topic, plus a layout check for this README
python/tools/typecheck.py      mypy --strict, one run per solution file (see "Design decisions")
```

## Design decisions

- **Both languages in one folder per problem.** Keeping `Solution.cs` and `solution.py` next to each other makes the two versions easy to compare, and naming folders `nnnn-slug` after the LeetCode number and URL slug makes them sort by number and map one-to-one to the problem page.
- **LeetCode's signatures stay exactly as LeetCode gives them**, so every solution can be pasted back into the judge. That is why Python keeps camelCase method names (ruff's N802 is off) and C# keeps instance methods on classes called `Solution` (CA1822 is off for `problems/`). Each C# file gets its own namespace instead, because 24 classes called `Solution` have to share one assembly.
- **The C# solutions build as one class library** rather than 24 scratch files, so nullable analysis, the .NET analyzers and `TreatWarningsAsErrors` apply to every solution. They flagged real issues: double dictionary lookups, culture-sensitive `ToLower` and `int.Parse`.
- **The two languages must agree.** Both suites use the same cases (the examples from each problem page plus edge cases: empty input, `int` bounds, truncating division, repeated minimums). Where the versions behaved differently, such as Valid Anagram, Two Sum with no answer and RPN division, they were changed to behave the same.
- **Python folders are not packages.** `0001-two-sum` is not a valid module name, so the tests load each `solution.py` by path and mypy checks each file in its own run. The alternative, renaming folders to something like `p0001_two_sum`, would make the layout harder to read for a small gain in tooling.

## Testing and quality

```bash
# C#: formatting, build with analyzers, tests with coverage
dotnet format csharp/LeetCode.slnx --verify-no-changes
dotnet build csharp/LeetCode.slnx -c Release
dotnet test --solution csharp/LeetCode.slnx --coverlet --coverlet-output-format cobertura

# Python: lint, formatting, types, tests with coverage, dependency audit
ruff check .
ruff format --check .
python python/tools/typecheck.py
pytest --cov
pip-audit --skip-editable
```

[CI](.github/workflows/ci.yml) runs those same commands on Ubuntu for .NET 10 and for Python 3.12, 3.13 and 3.14 (`pip-audit` once, on 3.12). It also fails if build output (`bin/`, `obj/` and similar) is ever committed and if any NuGet or pip dependency has a known vulnerability, and it writes both coverage reports to the job summary. Dependabot keeps NuGet packages, pip tools and GitHub Actions current.

## Development

Prerequisites are in [Quick start](#quick-start). To add a problem:

1. Create `problems/<topic>/<nnnn-slug>/` with `Solution.cs` (namespace `LeetCode.<Topic>.<Name>`), `solution.py` and a `README.md` (approach, complexity, link to the statement).
2. Add cases to the matching `csharp/tests/LeetCode.Tests/<Topic>Tests.cs` and `python/tests/test_<topic>.py`.
3. Add a row to the [Problems](#problems) table and update the problem count. `python/tests/test_repository_layout.py` fails if a folder is missing a file or a row.

Before opening a pull request, run the commands under [Testing and quality](#testing-and-quality). Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `test:`, `docs:` and so on).

## Configuration

None. There are no environment variables, settings files or secrets.

## Limitations and roadmap

- 24 problems so far, Easy and Medium only, covering six topics.
- Complexity figures are the standard worst-case analysis, not measurements; there are no benchmarks.
- Next topics: binary search, heaps and graphs (BFS/DFS on grids, topological sort).

## License and credits

Code: [MIT](LICENSE), © 2026 Vaibhav Joshi.

The problems and their statements belong to [LeetCode](https://leetcode.com/). They are linked, never copied. The approaches are the well-known ones for these problems, such as Kadane's algorithm, Floyd's cycle detection and patience sorting.
