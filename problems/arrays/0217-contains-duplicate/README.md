# 217. Contains Duplicate

**Easy** · Hash set · [Problem statement on leetcode.com](https://leetcode.com/problems/contains-duplicate/)

## Approach

Put the values in a hash set. C# stops at the first value `HashSet.Add` rejects; Python compares `len(set(nums))` with `len(nums)`, which is shorter but always builds the whole set.

## Complexity

- Time: O(n)
- Space: O(n)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/ArraysTests.cs), [Python](../../../python/tests/test_arrays.py)
