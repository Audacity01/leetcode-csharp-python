namespace LeetCode.Common;

// Same shape as LeetCode's predefined binary tree node (lower-case public fields
// included), so solutions paste into the judge unchanged.
public class TreeNode
{
    public int val;
    public TreeNode? left;
    public TreeNode? right;

    public TreeNode(int val = 0, TreeNode? left = null, TreeNode? right = null)
    {
        this.val = val;
        this.left = left;
        this.right = right;
    }
}
