namespace LeetCode.Strings.GroupAnagrams;

public class Solution
{
    // Hash map from each word's sorted letters to the words that share them.
    // Time O(n * k log k) for n words of length <= k, space O(n * k).
    public IList<IList<string>> GroupAnagrams(string[] strs)
    {
        var groups = new Dictionary<string, IList<string>>();
        foreach (var s in strs)
        {
            var chars = s.ToCharArray();
            Array.Sort(chars);
            var key = new string(chars);

            if (!groups.TryGetValue(key, out var group))
            {
                group = new List<string>();
                groups[key] = group;
            }
            group.Add(s);
        }
        return [.. groups.Values];
    }
}
