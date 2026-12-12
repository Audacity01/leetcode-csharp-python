from leetcode_common import ListNode


class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        """Floyd's tortoise and hare: slow moves 1, fast moves 2; they meet only in a cycle.
        Time O(n), space O(1).
        """
        slow = fast = head
        # `slow` trails `fast`, so checking it is redundant at runtime; it narrows the type.
        while fast and fast.next and slow:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
