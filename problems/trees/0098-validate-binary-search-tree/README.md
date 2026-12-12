# 98. Validate Binary Search Tree

**Medium** · DFS with bounds · [Problem statement on leetcode.com](https://leetcode.com/problems/validate-binary-search-tree/)

## Approach

Checking each node only against its children misses violations deeper down. Instead, pass down the open interval `(min, max)` every node in the subtree must fall in. C# uses `long` bounds so `int.MinValue`/`int.MaxValue` node values work; Python uses `±inf`.

## Complexity

- Time: O(n)
- Space: O(h)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/TreesTests.cs), [Python](../../../python/tests/test_trees.py)
