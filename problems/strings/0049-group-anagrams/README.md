# 49. Group Anagrams

**Medium** · Hash map keyed by sorted word · [Problem statement on leetcode.com](https://leetcode.com/problems/group-anagrams/)

## Approach

Anagrams share the same letters in sorted order, so the sorted word is the group key. `n` is the number of words and `k` the longest word. A 26-letter count key would make it O(n · k), at the cost of a less readable key.

## Complexity

- Time: O(n · k log k)
- Space: O(n · k)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/StringsTests.cs), [Python](../../../python/tests/test_strings.py)
