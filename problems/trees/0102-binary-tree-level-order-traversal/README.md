# 102. Binary Tree Level Order Traversal

**Medium** · BFS by level · [Problem statement on leetcode.com](https://leetcode.com/problems/binary-tree-level-order-traversal/)

## Approach

Breadth-first search with a queue. Taking the queue's size at the start of each round processes exactly one level, which becomes one inner list.

## Complexity

- Time: O(n)
- Space: O(n)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/TreesTests.cs), [Python](../../../python/tests/test_trees.py)
