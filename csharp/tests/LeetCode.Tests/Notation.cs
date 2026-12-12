using System.Text.Json;

namespace LeetCode.Tests;

/// <summary>
/// Converts between LeetCode's text notation ("[1,2,3]", "[3,9,20,null,null,15,7]") and the
/// node types, so test cases read like the examples on leetcode.com.
/// </summary>
internal static class Notation
{
    public static ListNode? ToList(int[] values)
    {
        var dummy = new ListNode();
        var tail = dummy;
        foreach (var value in values)
        {
            tail.next = new ListNode(value);
            tail = tail.next;
        }
        return dummy.next;
    }

    /// <summary>Builds a list whose tail links back to the node at <paramref name="pos"/> (-1 = no cycle).</summary>
    public static ListNode? ToListWithCycle(int[] values, int pos)
    {
        var head = ToList(values);
        if (head is null || pos < 0) return head;

        ListNode? entry = null;
        var tail = head;
        for (int i = 0; ; i++)
        {
            if (i == pos) entry = tail;
            if (tail.next is null) break;
            tail = tail.next;
        }
        tail.next = entry;
        return head;
    }

    public static int[] ToArray(ListNode? head)
    {
        var values = new List<int>();
        for (var node = head; node is not null; node = node.next)
        {
            if (values.Count == 10_000) throw new InvalidOperationException("List too long; is there a cycle?");
            values.Add(node.val);
        }
        return [.. values];
    }

    public static TreeNode? ToTree(string levelOrder)
    {
        var values = JsonSerializer.Deserialize<int?[]>(levelOrder) ?? [];
        if (values.Length == 0 || values[0] is null) return null;

        var root = new TreeNode(values[0]!.Value);
        var queue = new Queue<TreeNode>([root]);
        int i = 1;
        while (queue.Count > 0 && i < values.Length)
        {
            var node = queue.Dequeue();
            if (i < values.Length && values[i] is int left) queue.Enqueue(node.left = new TreeNode(left));
            i++;
            if (i < values.Length && values[i] is int right) queue.Enqueue(node.right = new TreeNode(right));
            i++;
        }
        return root;
    }

    public static string FromTree(TreeNode? root)
    {
        var values = new List<int?>();
        var queue = new Queue<TreeNode?>([root]);
        while (queue.Count > 0)
        {
            var node = queue.Dequeue();
            values.Add(node?.val);
            if (node is null) continue;
            queue.Enqueue(node.left);
            queue.Enqueue(node.right);
        }
        while (values.Count > 0 && values[^1] is null) values.RemoveAt(values.Count - 1);
        return JsonSerializer.Serialize(values);
    }

    public static string Format<T>(IEnumerable<IEnumerable<T>> nested) => JsonSerializer.Serialize(nested);
}
