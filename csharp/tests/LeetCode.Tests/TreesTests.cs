namespace LeetCode.Tests;

public class TreesTests
{
    [Theory]
    [InlineData("[2,1,3]", true)]
    [InlineData("[5,1,4,null,null,3,6]", false)]
    [InlineData("[5,4,6,null,null,3,7]", false)]
    [InlineData("[2,2,2]", false)]
    [InlineData("[2147483647]", true)]
    [InlineData("[-2147483648,null,2147483647]", true)]
    [InlineData("[]", true)]
    public void IsValidBST_checks_every_node_against_its_bounds(string tree, bool expected) =>
        new Trees.ValidateBinarySearchTree.Solution().IsValidBST(Notation.ToTree(tree)).ShouldBe(expected);

    [Theory]
    [InlineData("[3,9,20,null,null,15,7]", "[[3],[9,20],[15,7]]")]
    [InlineData("[1]", "[[1]]")]
    [InlineData("[]", "[]")]
    [InlineData("[1,2,null,3,null,4]", "[[1],[2],[3],[4]]")]
    public void LevelOrder_groups_values_by_depth(string tree, string expected) =>
        Notation.Format(new Trees.BinaryTreeLevelOrderTraversal.Solution().LevelOrder(Notation.ToTree(tree))).ShouldBe(expected);

    [Theory]
    [InlineData("[3,9,20,null,null,15,7]", 3)]
    [InlineData("[1,null,2]", 2)]
    [InlineData("[]", 0)]
    public void MaxDepth_counts_nodes_on_the_longest_path(string tree, int expected) =>
        new Trees.MaximumDepthOfBinaryTree.Solution().MaxDepth(Notation.ToTree(tree)).ShouldBe(expected);

    [Theory]
    [InlineData("[4,2,7,1,3,6,9]", "[4,7,2,9,6,3,1]")]
    [InlineData("[2,1,3]", "[2,3,1]")]
    [InlineData("[1,2]", "[1,null,2]")]
    [InlineData("[]", "[]")]
    public void InvertTree_mirrors_the_tree(string tree, string expected) =>
        Notation.FromTree(new Trees.InvertBinaryTree.Solution().InvertTree(Notation.ToTree(tree))).ShouldBe(expected);
}
