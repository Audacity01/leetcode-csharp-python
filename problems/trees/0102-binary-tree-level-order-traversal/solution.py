from collections import deque

from leetcode_common import TreeNode


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        """BFS: the queue size at the start of each round is exactly one level.
        Time O(n), space O(n) (the widest level).
        """
        if not root:
            return []
        result: list[list[int]] = []
        q = deque([root])
        while q:
            level: list[int] = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            result.append(level)
        return result
