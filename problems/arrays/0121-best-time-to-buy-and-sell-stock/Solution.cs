namespace LeetCode.Arrays.BestTimeToBuyAndSellStock;

public class Solution
{
    // One pass: track the cheapest price so far; selling today would earn
    // price - minPrice, so keep the best of those. Empty input returns 0.
    // Time O(n), space O(1).
    public int MaxProfit(int[] prices)
    {
        int minPrice = int.MaxValue;
        int maxProfit = 0;

        foreach (var price in prices)
        {
            if (price < minPrice)
                minPrice = price;
            else if (price - minPrice > maxProfit)
                maxProfit = price - minPrice;
        }
        return maxProfit;
    }
}
