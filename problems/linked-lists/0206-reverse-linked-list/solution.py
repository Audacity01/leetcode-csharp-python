from leetcode_common import ListNode


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        """Iterative: point each node back at its predecessor, saving next first.
        Time O(n), space O(1) (a recursive version would use O(n) stack).
        """
        prev = None
        curr = head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev
