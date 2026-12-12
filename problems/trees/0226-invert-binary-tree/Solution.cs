namespace LeetCode.Trees.InvertBinaryTree;

public class Solution
{
    // Recursive DFS: invert both subtrees and swap them, in place.
    // Time O(n), space O(h) for the recursion.
    public TreeNode? InvertTree(TreeNode? root)
    {
        if (root == null) return null;

        var temp = root.left;
        root.left = InvertTree(root.right);
        root.right = InvertTree(temp);

        return root;
    }
}
