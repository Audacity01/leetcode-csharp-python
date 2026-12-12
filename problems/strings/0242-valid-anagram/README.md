# 242. Valid Anagram

**Easy** · Character counts · [Problem statement on leetcode.com](https://leetcode.com/problems/valid-anagram/)

## Approach

Count the characters of `s` in a hash map, then decrement for `t`; a count going below zero means `t` has a character `s` lacks. Equal lengths make that sufficient. A hash map instead of a 26-slot array also covers the problem's Unicode follow-up. C# counts `Rune`s (code points), not UTF-16 `char`s, so a character outside the Basic Multilingual Plane, such as an emoji, counts as one character, as it does in Python.

## Complexity

- Time: O(n)
- Space: O(k) distinct chars

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/StringsTests.cs), [Python](../../../python/tests/test_strings.py)
