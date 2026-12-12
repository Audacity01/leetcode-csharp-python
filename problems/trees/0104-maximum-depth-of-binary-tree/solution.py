from leetcode_common import TreeNode


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        """Recursive DFS: depth = 1 + max(depth(left), depth(right)); empty tree is 0.
        Time O(n), space O(h) for the recursion.
        """
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
