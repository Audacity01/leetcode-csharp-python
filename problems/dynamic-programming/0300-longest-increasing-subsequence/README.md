# 300. Longest Increasing Subsequence

**Medium** · DP; patience sorting + binary search · [Problem statement on leetcode.com](https://leetcode.com/problems/longest-increasing-subsequence/)

## Approach

Two versions. `LengthOfLIS` is the textbook DP: `dp[i]` is the longest increasing subsequence ending at `i`, built from every earlier smaller element (O(n²)). `LengthOfLISBinarySearch` keeps `tails[k]`, the smallest tail of any increasing subsequence of length `k + 1`; each number replaces the first tail that is `>=` it (binary search) or extends the list (O(n log n)). `tails` is not itself a valid subsequence, only its length is meaningful.

## Complexity

- Time: O(n²) / O(n log n)
- Space: O(n)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/DynamicProgrammingTests.cs), [Python](../../../python/tests/test_dynamic_programming.py)
