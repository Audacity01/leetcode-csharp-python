namespace LeetCode.DynamicProgramming.CoinChange;

public class Solution
{
    // Bottom-up DP: dp[i] = min(dp[i - coin] + 1) over coins <= i, with amount + 1
    // as the unreachable sentinel. Time O(amount * coins.Length), space O(amount).
    public int CoinChange(int[] coins, int amount)
    {
        var dp = new int[amount + 1];
        Array.Fill(dp, amount + 1);
        dp[0] = 0;

        for (int i = 1; i <= amount; i++)
        {
            foreach (var coin in coins)
            {
                if (coin <= i)
                    dp[i] = Math.Min(dp[i], dp[i - coin] + 1);
            }
        }
        return dp[amount] > amount ? -1 : dp[amount];
    }
}
