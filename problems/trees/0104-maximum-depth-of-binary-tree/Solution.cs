namespace LeetCode.Trees.MaximumDepthOfBinaryTree;

public class Solution
{
    // Recursive DFS: depth = 1 + max(depth(left), depth(right)); empty tree is 0.
    // Time O(n), space O(h) for the recursion.
    public int MaxDepth(TreeNode? root)
    {
        if (root == null) return 0;
        return 1 + Math.Max(MaxDepth(root.left), MaxDepth(root.right));
    }
}
