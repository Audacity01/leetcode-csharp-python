namespace LeetCode.Tests;

public class ArraysTests
{
    [Theory]
    [InlineData(new[] { 2, 7, 11, 15 }, 9, new[] { 0, 1 })]
    [InlineData(new[] { 3, 2, 4 }, 6, new[] { 1, 2 })]
    [InlineData(new[] { 3, 3 }, 6, new[] { 0, 1 })]
    [InlineData(new[] { -3, 4, 3, 90 }, 0, new[] { 0, 2 })]
    public void TwoSum_returns_the_indices_of_the_pair(int[] nums, int target, int[] expected) =>
        new Arrays.TwoSum.Solution().TwoSum(nums, target).ShouldBe(expected);

    [Fact]
    public void TwoSum_throws_when_no_pair_adds_up() =>
        Should.Throw<ArgumentException>(() => new Arrays.TwoSum.Solution().TwoSum([1, 2], 7));

    [Theory]
    [InlineData(new[] { -1, 0, 1, 2, -1, -4 }, "[[-1,-1,2],[-1,0,1]]")]
    [InlineData(new[] { 0, 1, 1 }, "[]")]
    [InlineData(new[] { 0, 0, 0 }, "[[0,0,0]]")]
    [InlineData(new[] { 0, 0, 0, 0 }, "[[0,0,0]]")]
    [InlineData(new[] { -2, 0, 0, 2, 2 }, "[[-2,0,2]]")]
    public void ThreeSum_returns_unique_triplets(int[] nums, string expected) =>
        Notation.Format(new Arrays.ThreeSum.Solution().ThreeSum(nums)).ShouldBe(expected);

    [Theory]
    [InlineData(new[] { -2, 1, -3, 4, -1, 2, 1, -5, 4 }, 6)]
    [InlineData(new[] { 1 }, 1)]
    [InlineData(new[] { 5, 4, -1, 7, 8 }, 23)]
    [InlineData(new[] { -3, -1, -2 }, -1)]
    public void MaxSubArray_returns_the_largest_sum(int[] nums, int expected) =>
        new Arrays.MaximumSubarray.Solution().MaxSubArray(nums).ShouldBe(expected);

    [Theory]
    [InlineData(new[] { 7, 1, 5, 3, 6, 4 }, 5)]
    [InlineData(new[] { 7, 6, 4, 3, 1 }, 0)]
    [InlineData(new[] { 2, 4, 1 }, 2)]
    [InlineData(new int[0], 0)]
    public void MaxProfit_returns_the_best_single_trade(int[] prices, int expected) =>
        new Arrays.BestTimeToBuyAndSellStock.Solution().MaxProfit(prices).ShouldBe(expected);

    [Theory]
    [InlineData(new[] { 1, 2, 3, 1 }, true)]
    [InlineData(new[] { 1, 2, 3, 4 }, false)]
    [InlineData(new[] { 1, 1, 1, 3, 3, 4, 3, 2, 4, 2 }, true)]
    [InlineData(new int[0], false)]
    public void ContainsDuplicate_detects_repeats(int[] nums, bool expected) =>
        new Arrays.ContainsDuplicate.Solution().ContainsDuplicate(nums).ShouldBe(expected);
}
