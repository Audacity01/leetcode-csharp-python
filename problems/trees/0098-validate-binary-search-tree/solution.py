from leetcode_common import TreeNode


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        """DFS passing down the open interval (lo, hi) each subtree must fit in, starting
        from (-inf, inf). Time O(n), space O(h) for the recursion (h = tree height).
        """

        def check(node: TreeNode | None, lo: float, hi: float) -> bool:
            if not node:
                return True
            if node.val <= lo or node.val >= hi:
                return False
            return check(node.left, lo, node.val) and check(node.right, node.val, hi)

        return check(root, float("-inf"), float("inf"))
