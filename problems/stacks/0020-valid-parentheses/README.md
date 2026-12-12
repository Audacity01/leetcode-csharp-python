# 20. Valid Parentheses

**Easy** · Stack · [Problem statement on leetcode.com](https://leetcode.com/problems/valid-parentheses/)

## Approach

Push opening brackets. A closing bracket must match the top of the stack, which is popped; an empty stack or a mismatch fails. The string is valid if the stack ends empty.

## Complexity

- Time: O(n)
- Space: O(n)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/StacksTests.cs), [Python](../../../python/tests/test_stacks.py)
