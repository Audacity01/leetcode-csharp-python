# 1. Two Sum

**Easy** · Hash map · [Problem statement on leetcode.com](https://leetcode.com/problems/two-sum/)

## Approach

Walk the array once, keeping a map from each value seen so far to its index. For `nums[i]`, look up `target - nums[i]` before inserting `nums[i]`; a hit is the answer, and checking first means an element is never paired with itself.

## Complexity

- Time: O(n)
- Space: O(n)

## Notes

LeetCode guarantees exactly one answer; both versions throw/raise if there is none.

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/ArraysTests.cs), [Python](../../../python/tests/test_arrays.py)
