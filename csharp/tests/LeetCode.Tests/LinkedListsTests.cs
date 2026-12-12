namespace LeetCode.Tests;

public class LinkedListsTests
{
    [Theory]
    [InlineData(new[] { 1, 2, 4 }, new[] { 1, 3, 4 }, new[] { 1, 1, 2, 3, 4, 4 })]
    [InlineData(new int[0], new int[0], new int[0])]
    [InlineData(new int[0], new[] { 0 }, new[] { 0 })]
    [InlineData(new[] { 5 }, new[] { 1, 2, 3 }, new[] { 1, 2, 3, 5 })]
    public void MergeTwoLists_merges_in_order(int[] list1, int[] list2, int[] expected)
    {
        var merged = new LinkedLists.MergeTwoSortedLists.Solution()
            .MergeTwoLists(Notation.ToList(list1), Notation.ToList(list2));
        Notation.ToArray(merged).ShouldBe(expected);
    }

    [Theory]
    [InlineData(new[] { 3, 2, 0, -4 }, 1, true)]
    [InlineData(new[] { 1, 2 }, 0, true)]
    [InlineData(new[] { 1 }, 0, true)]
    [InlineData(new[] { 1 }, -1, false)]
    [InlineData(new[] { 1, 2, 3, 4, 5 }, -1, false)]
    [InlineData(new int[0], -1, false)]
    public void HasCycle_detects_a_tail_that_links_back(int[] values, int pos, bool expected) =>
        new LinkedLists.LinkedListCycle.Solution().HasCycle(Notation.ToListWithCycle(values, pos)).ShouldBe(expected);

    [Theory]
    [InlineData(new[] { 1, 2, 3, 4, 5 }, new[] { 5, 4, 3, 2, 1 })]
    [InlineData(new[] { 1, 2 }, new[] { 2, 1 })]
    [InlineData(new int[0], new int[0])]
    public void ReverseList_reverses_in_place(int[] values, int[] expected)
    {
        var reversed = new LinkedLists.ReverseLinkedList.Solution().ReverseList(Notation.ToList(values));
        Notation.ToArray(reversed).ShouldBe(expected);
    }
}
