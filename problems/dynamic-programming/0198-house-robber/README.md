# 198. House Robber

**Medium** · DP, rolling variables · [Problem statement on leetcode.com](https://leetcode.com/problems/house-robber/)

## Approach

For each house, the best total is either the best without it (`prev1`) or the best two houses back plus this one (`prev2 + num`). Rolling two variables replaces the array; empty and single-house inputs need no special case.

## Complexity

- Time: O(n)
- Space: O(1)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/DynamicProgrammingTests.cs), [Python](../../../python/tests/test_dynamic_programming.py)
