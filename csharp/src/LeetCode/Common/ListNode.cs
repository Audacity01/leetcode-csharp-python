namespace LeetCode.Common;

// Same shape as LeetCode's predefined singly linked list node (lower-case public fields
// included), so solutions paste into the judge unchanged.
public class ListNode
{
    public int val;
    public ListNode? next;

    public ListNode(int val = 0, ListNode? next = null)
    {
        this.val = val;
        this.next = next;
    }
}
