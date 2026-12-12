# 141. Linked List Cycle

**Easy** · Fast and slow pointers (Floyd) · [Problem statement on leetcode.com](https://leetcode.com/problems/linked-list-cycle/)

## Approach

Floyd's tortoise and hare: move one pointer by one node and another by two. If there is a cycle the fast pointer laps the slow one and they meet; otherwise the fast pointer reaches the end.

## Complexity

- Time: O(n)
- Space: O(1)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/LinkedListsTests.cs), [Python](../../../python/tests/test_linked_lists.py)
