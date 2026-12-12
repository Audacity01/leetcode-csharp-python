namespace LeetCode.Strings.LongestSubstringWithoutRepeatingCharacters;

public class Solution
{
    // Sliding window with each character's last index: on a repeat inside the window,
    // move start past it (stale indices before start are ignored, e.g. "abba").
    // Time O(n), space O(min(n, alphabet size)).
    public int LengthOfLongestSubstring(string s)
    {
        var seen = new Dictionary<char, int>();
        int maxLen = 0, start = 0;

        for (int i = 0; i < s.Length; i++)
        {
            if (seen.TryGetValue(s[i], out int last) && last >= start)
                start = last + 1;
            seen[s[i]] = i;
            maxLen = Math.Max(maxLen, i - start + 1);
        }
        return maxLen;
    }
}
