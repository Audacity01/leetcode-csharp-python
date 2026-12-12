# 21. Merge Two Sorted Lists

**Easy** · Two pointers, dummy head · [Problem statement on leetcode.com](https://leetcode.com/problems/merge-two-sorted-lists/)

## Approach

Splice the smaller head onto a dummy node until one list runs out, then attach the rest of the other. The dummy head removes the special case for the first node; nodes are relinked, not copied.

## Complexity

- Time: O(n + m)
- Space: O(1)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/LinkedListsTests.cs), [Python](../../../python/tests/test_linked_lists.py)
