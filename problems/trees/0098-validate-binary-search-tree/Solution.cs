namespace LeetCode.Trees.ValidateBinarySearchTree;

public class Solution
{
    // DFS passing down the open interval (min, max) each subtree must fit in.
    // Bounds are wider than int so int.MinValue/MaxValue nodes are valid.
    // Time O(n), space O(h) for the recursion (h = tree height).
    public bool IsValidBST(TreeNode? root)
    {
        return Validate(root, long.MinValue, long.MaxValue);
    }

    private static bool Validate(TreeNode? node, long min, long max)
    {
        if (node == null) return true;
        if (node.val <= min || node.val >= max) return false;
        return Validate(node.left, min, node.val) && Validate(node.right, node.val, max);
    }
}
