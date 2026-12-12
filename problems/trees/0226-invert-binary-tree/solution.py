from leetcode_common import TreeNode


class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        """Recursive DFS: invert both subtrees and swap them, in place.
        Time O(n), space O(h) for the recursion.
        """
        if not root:
            return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root
