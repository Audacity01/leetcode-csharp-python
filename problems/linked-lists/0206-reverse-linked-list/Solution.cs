namespace LeetCode.LinkedLists.ReverseLinkedList;

public class Solution
{
    // Iterative: point each node back at its predecessor, saving next first.
    // Time O(n), space O(1) (a recursive version would use O(n) stack).
    public ListNode? ReverseList(ListNode? head)
    {
        ListNode? prev = null;
        var current = head;
        while (current != null)
        {
            var next = current.next;
            current.next = prev;
            prev = current;
            current = next;
        }
        return prev;
    }
}
