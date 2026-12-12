namespace LeetCode.Arrays.ContainsDuplicate;

public class Solution
{
    // Hash set: HashSet.Add returns false for a value already present.
    // Time O(n), space O(n).
    public bool ContainsDuplicate(int[] nums)
    {
        var seen = new HashSet<int>();
        foreach (var n in nums)
        {
            if (!seen.Add(n))
                return true;
        }
        return false;
    }
}
