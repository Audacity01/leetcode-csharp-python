# 739. Daily Temperatures

**Medium** · Monotonic stack · [Problem statement on leetcode.com](https://leetcode.com/problems/daily-temperatures/)

## Approach

Keep a stack of indices whose warmer day has not been found yet; their temperatures are non-increasing from bottom to top. A warmer day pops every colder index and records the distance. Each index is pushed and popped at most once.

## Complexity

- Time: O(n)
- Space: O(n)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/StacksTests.cs), [Python](../../../python/tests/test_stacks.py)
