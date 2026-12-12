# 155. Min Stack

**Medium** · Two stacks (auxiliary min stack) · [Problem statement on leetcode.com](https://leetcode.com/problems/min-stack/)

## Approach

Keep a second stack of minimums. `push` adds the value there when it is `<=` the current minimum (`<=`, so a repeated minimum is stored twice), and `pop` removes from it when the popped value equals the current minimum. `getMin` is the top of the second stack.

## Complexity

- Time: O(1) per operation
- Space: O(n)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/StacksTests.cs), [Python](../../../python/tests/test_stacks.py)
