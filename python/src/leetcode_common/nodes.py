"""LeetCode's predefined node types, with type hints added."""

from __future__ import annotations


class ListNode:
    """Singly linked list node, same shape as the one LeetCode predefines."""

    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


class TreeNode:
    """Binary tree node, same shape as the one LeetCode predefines."""

    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ) -> None:
        self.val = val
        self.left = left
        self.right = right
