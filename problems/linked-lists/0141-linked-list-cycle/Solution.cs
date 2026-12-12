namespace LeetCode.LinkedLists.LinkedListCycle;

public class Solution
{
    // Floyd's tortoise and hare: slow moves 1, fast moves 2; they meet only in a cycle.
    // Time O(n), space O(1).
    public bool HasCycle(ListNode? head)
    {
        var slow = head;
        var fast = head;
        while (fast?.next != null)
        {
            slow = slow!.next; // slow trails fast, so it is non-null while fast is
            fast = fast.next.next;
            if (slow == fast) return true;
        }
        return false;
    }
}
