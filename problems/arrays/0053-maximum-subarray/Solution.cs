namespace LeetCode.Arrays.MaximumSubarray;

public class Solution
{
    // Kadane: the best sum ending here is max(num, best ending at the previous index
    // + num); track the overall maximum of those. Handles all-negative input.
    // Time O(n), space O(1).
    public int MaxSubArray(int[] nums)
    {
        int maxSum = nums[0];
        int currentSum = nums[0];

        for (int i = 1; i < nums.Length; i++)
        {
            currentSum = Math.Max(nums[i], currentSum + nums[i]);
            maxSum = Math.Max(maxSum, currentSum);
        }
        return maxSum;
    }
}
