# 322. Coin Change

**Medium** · DP (unbounded knapsack) · [Problem statement on leetcode.com](https://leetcode.com/problems/coin-change/)

## Approach

Bottom-up DP over amounts: `dp[i] = min(dp[i - coin] + 1)` over the coins that fit. `amount + 1` is the "unreachable" sentinel because no answer can use more coins than that, which keeps everything in integers.

## Complexity

- Time: O(amount · coins)
- Space: O(amount)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/DynamicProgrammingTests.cs), [Python](../../../python/tests/test_dynamic_programming.py)
