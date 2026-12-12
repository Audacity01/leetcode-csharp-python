namespace LeetCode.DynamicProgramming.LongestIncreasingSubsequence;

public class Solution
{
    // DP: dp[i] = 1 + max(dp[j]) over j < i with nums[j] < nums[i]; answer max(dp).
    // Empty input returns 0. Time O(n^2), space O(n).
    public int LengthOfLIS(int[] nums)
    {
        if (nums.Length == 0) return 0;

        var dp = new int[nums.Length];
        Array.Fill(dp, 1);
        int maxLen = 1;

        for (int i = 1; i < nums.Length; i++)
        {
            for (int j = 0; j < i; j++)
            {
                if (nums[j] < nums[i])
                    dp[i] = Math.Max(dp[i], dp[j] + 1);
            }
            maxLen = Math.Max(maxLen, dp[i]);
        }
        return maxLen;
    }

    // Patience sorting: tails[k] is the smallest tail of an increasing subsequence of
    // length k + 1. Each num replaces the first tail >= num (binary search) or appends.
    // Time O(n log n), space O(n).
    public int LengthOfLISBinarySearch(int[] nums)
    {
        var tails = new List<int>(nums.Length);
        foreach (int num in nums)
        {
            int i = tails.BinarySearch(num);
            if (i < 0) i = ~i;
            if (i == tails.Count) tails.Add(num);
            else tails[i] = num;
        }
        return tails.Count;
    }
}
