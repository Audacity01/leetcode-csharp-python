namespace LeetCode.Strings.ValidPalindrome;

public class Solution
{
    // Two pointers from both ends, skipping non-alphanumerics and comparing the rest
    // case-insensitively, without building a filtered copy. Time O(n), space O(1).
    public bool IsPalindrome(string s)
    {
        int left = 0, right = s.Length - 1;
        while (left < right)
        {
            while (left < right && !char.IsLetterOrDigit(s[left])) left++;
            while (left < right && !char.IsLetterOrDigit(s[right])) right--;
            if (char.ToLowerInvariant(s[left]) != char.ToLowerInvariant(s[right]))
                return false;
            left++;
            right--;
        }
        return true;
    }
}
