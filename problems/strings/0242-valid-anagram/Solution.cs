using System.Text;

namespace LeetCode.Strings.ValidAnagram;

public class Solution
{
    // Count s's characters in a hash map, then spend them on t; going below zero fails.
    // A map (not int[26]) handles the Unicode follow-up; counting Runes (code points)
    // rather than UTF-16 chars keeps emoji whole. Time O(n), space O(k) for k distinct.
    public bool IsAnagram(string s, string t)
    {
        if (s.Length != t.Length) return false;

        var count = new Dictionary<Rune, int>();
        foreach (Rune r in s.EnumerateRunes())
            count[r] = count.GetValueOrDefault(r) + 1;

        foreach (Rune r in t.EnumerateRunes())
        {
            int remaining = count.GetValueOrDefault(r) - 1;
            if (remaining < 0) return false;
            count[r] = remaining;
        }
        return true;
    }
}
