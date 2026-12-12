# 15. 3Sum

**Medium** · Sorting + two pointers · [Problem statement on leetcode.com](https://leetcode.com/problems/3sum/)

## Approach

Sort, then fix each `nums[i]` as the smallest element and find pairs summing to `-nums[i]` with two pointers moving inwards over the rest. Skipping equal neighbours for `i`, `left` and `right` keeps the triplets unique without a set.

## Complexity

- Time: O(n²)
- Space: O(1) + sort

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/ArraysTests.cs), [Python](../../../python/tests/test_arrays.py)
