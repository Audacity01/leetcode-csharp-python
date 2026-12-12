# 70. Climbing Stairs

**Easy** · DP (Fibonacci) · [Problem statement on leetcode.com](https://leetcode.com/problems/climbing-stairs/)

## Approach

The last move to step `n` is a 1-step or a 2-step, so `ways(n) = ways(n-1) + ways(n-2)`: Fibonacci. Only the previous two values are needed, so two variables replace the DP table.

## Complexity

- Time: O(n)
- Space: O(1)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/DynamicProgrammingTests.cs), [Python](../../../python/tests/test_dynamic_programming.py)
