# 150. Evaluate Reverse Polish Notation

**Medium** · Stack · [Problem statement on leetcode.com](https://leetcode.com/problems/evaluate-reverse-polish-notation/)

## Approach

Push numbers; an operator pops the right operand, then the left, and pushes the result. Division must truncate toward zero: C#'s integer `/` already does, while Python's `//` floors, so the Python version divides absolute values and fixes the sign.

## Complexity

- Time: O(n)
- Space: O(n)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/StacksTests.cs), [Python](../../../python/tests/test_stacks.py)
