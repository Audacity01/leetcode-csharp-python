namespace LeetCode.Arrays.TwoSum;

public class Solution
{
    // Hash map, one pass: look up target - nums[i] among the values seen so far,
    // then record nums[i] -> i. Checking before inserting avoids reusing an element.
    // Time O(n), space O(n).
    public int[] TwoSum(int[] nums, int target)
    {
        var map = new Dictionary<int, int>();
        for (int i = 0; i < nums.Length; i++)
        {
            int complement = target - nums[i];
            if (map.TryGetValue(complement, out int j))
                return [j, i];
            map[nums[i]] = i;
        }
        throw new ArgumentException("No two sum solution", nameof(nums));
    }
}
