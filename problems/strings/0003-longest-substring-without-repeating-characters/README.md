# 3. Longest Substring Without Repeating Characters

**Medium** · Sliding window + last-seen index · [Problem statement on leetcode.com](https://leetcode.com/problems/longest-substring-without-repeating-characters/)

## Approach

Slide a window `[start, i]` over the string and remember each character's last index. When `s[i]` was last seen inside the window, jump `start` just past it; the `>= start` check ignores stale positions from before the window (the `"abba"` case).

## Complexity

- Time: O(n)
- Space: O(min(n, alphabet))

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/StringsTests.cs), [Python](../../../python/tests/test_strings.py)
