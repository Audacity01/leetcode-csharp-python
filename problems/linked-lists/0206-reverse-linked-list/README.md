# 206. Reverse Linked List

**Easy** · Iterative pointer reversal · [Problem statement on leetcode.com](https://leetcode.com/problems/reverse-linked-list/)

## Approach

Walk the list once, pointing each node's `next` back at the previous node. Saving `next` first keeps the rest of the list reachable.

## Complexity

- Time: O(n)
- Space: O(1)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/LinkedListsTests.cs), [Python](../../../python/tests/test_linked_lists.py)
