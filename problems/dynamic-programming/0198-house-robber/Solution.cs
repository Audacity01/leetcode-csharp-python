namespace LeetCode.DynamicProgramming.HouseRobber;

public class Solution
{
    // best(i) = max(best(i - 1), best(i - 2) + nums[i]), rolled into two variables.
    // Empty and one-house inputs fall out of the recurrence without guards.
    // Time O(n), space O(1).
    public int Rob(int[] nums)
    {
        int prev2 = 0, prev1 = 0;
        foreach (var num in nums)
        {
            (prev2, prev1) = (prev1, Math.Max(prev1, prev2 + num));
        }
        return prev1;
    }
}
