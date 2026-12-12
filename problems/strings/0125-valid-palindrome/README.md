# 125. Valid Palindrome

**Easy** · Two pointers · [Problem statement on leetcode.com](https://leetcode.com/problems/valid-palindrome/)

## Approach

Two pointers move inwards, skipping characters that are not letters or digits and comparing the rest case-insensitively. No filtered copy of the string is built.

## Complexity

- Time: O(n)
- Space: O(1)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/StringsTests.cs), [Python](../../../python/tests/test_strings.py)
