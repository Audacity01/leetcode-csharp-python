# 53. Maximum Subarray

**Medium** · Kadane's algorithm · [Problem statement on leetcode.com](https://leetcode.com/problems/maximum-subarray/)

## Approach

Kadane's algorithm: the best subarray ending at `i` either extends the best one ending at `i - 1` or starts fresh at `nums[i]`, whichever is larger. The answer is the maximum of those running values.

## Complexity

- Time: O(n)
- Space: O(1)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/ArraysTests.cs), [Python](../../../python/tests/test_arrays.py)
