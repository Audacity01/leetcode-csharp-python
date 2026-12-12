namespace LeetCode.DynamicProgramming.ClimbingStairs;

public class Solution
{
    // ways(n) = ways(n - 1) + ways(n - 2), i.e. Fibonacci; keep only the last two.
    // Time O(n), space O(1).
    public int ClimbStairs(int n)
    {
        if (n <= 2) return n;
        int prev = 1, curr = 2;
        for (int i = 3; i <= n; i++)
        {
            int temp = curr;
            curr = prev + curr;
            prev = temp;
        }
        return curr;
    }
}
