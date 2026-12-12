namespace LeetCode.Tests;

public class DynamicProgrammingTests
{
    [Theory]
    [InlineData(1, 1)]
    [InlineData(2, 2)]
    [InlineData(3, 3)]
    [InlineData(5, 8)]
    [InlineData(45, 1_836_311_903)]
    public void ClimbStairs_counts_the_distinct_ways(int n, int expected) =>
        new DynamicProgramming.ClimbingStairs.Solution().ClimbStairs(n).ShouldBe(expected);

    [Theory]
    [InlineData(new[] { 1, 2, 5 }, 11, 3)]
    [InlineData(new[] { 2 }, 3, -1)]
    [InlineData(new[] { 1 }, 0, 0)]
    [InlineData(new[] { 186, 419, 83, 408 }, 6249, 20)]
    public void CoinChange_returns_the_fewest_coins_or_minus_one(int[] coins, int amount, int expected) =>
        new DynamicProgramming.CoinChange.Solution().CoinChange(coins, amount).ShouldBe(expected);

    [Theory]
    [InlineData(new[] { 1, 2, 3, 1 }, 4)]
    [InlineData(new[] { 2, 7, 9, 3, 1 }, 12)]
    [InlineData(new[] { 2, 1, 1, 2 }, 4)]
    [InlineData(new[] { 5 }, 5)]
    [InlineData(new int[0], 0)]
    public void Rob_returns_the_best_haul_without_adjacent_houses(int[] nums, int expected) =>
        new DynamicProgramming.HouseRobber.Solution().Rob(nums).ShouldBe(expected);

    [Theory]
    [InlineData(new[] { 10, 9, 2, 5, 3, 7, 101, 18 }, 4)]
    [InlineData(new[] { 0, 1, 0, 3, 2, 3 }, 4)]
    [InlineData(new[] { 7, 7, 7, 7, 7, 7, 7 }, 1)]
    [InlineData(new[] { 4, 10, 4, 3, 8, 9 }, 3)]
    [InlineData(new int[0], 0)]
    public void LengthOfLIS_both_variants_agree(int[] nums, int expected)
    {
        var solution = new DynamicProgramming.LongestIncreasingSubsequence.Solution();
        solution.LengthOfLIS(nums).ShouldBe(expected);
        solution.LengthOfLISBinarySearch(nums).ShouldBe(expected);
    }
}
