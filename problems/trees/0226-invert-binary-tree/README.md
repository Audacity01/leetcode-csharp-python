# 226. Invert Binary Tree

**Easy** · Recursive DFS · [Problem statement on leetcode.com](https://leetcode.com/problems/invert-binary-tree/)

## Approach

Swap each node's children and invert both subtrees recursively. The tree is mirrored in place.

## Complexity

- Time: O(n)
- Space: O(h)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/TreesTests.cs), [Python](../../../python/tests/test_trees.py)
