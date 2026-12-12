"""Convert between LeetCode's list notation and node structures (used by the tests)."""

from __future__ import annotations

from collections import deque

from leetcode_common.nodes import ListNode, TreeNode


def build_list(values: list[int]) -> ListNode | None:
    """[1, 2, 3] -> 1 -> 2 -> 3."""
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def list_values(head: ListNode | None) -> list[int]:
    """1 -> 2 -> 3 -> [1, 2, 3]. Stops after 10_000 nodes to fail fast on cycles."""
    values: list[int] = []
    while head is not None:
        if len(values) == 10_000:
            raise ValueError("list is longer than 10000 nodes; is there a cycle?")
        values.append(head.val)
        head = head.next
    return values


def build_tree(values: list[int | None]) -> TreeNode | None:
    """Build a tree from LeetCode's level-order notation, e.g. [3, 9, 20, None, None, 15, 7]."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    children = iter(values[1:])
    while queue:
        node = queue.popleft()
        left = next(children, None)
        if left is not None:
            node.left = TreeNode(left)
            queue.append(node.left)
        right = next(children, None)
        if right is not None:
            node.right = TreeNode(right)
            queue.append(node.right)
    return root


def tree_values(root: TreeNode | None) -> list[int | None]:
    """Serialise a tree to LeetCode's level-order notation, trailing Nones trimmed."""
    values: list[int | None] = []
    queue: deque[TreeNode | None] = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            values.append(None)
            continue
        values.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while values and values[-1] is None:
        values.pop()
    return values
