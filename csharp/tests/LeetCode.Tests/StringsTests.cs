namespace LeetCode.Tests;

public class StringsTests
{
    [Theory]
    [InlineData("abcabcbb", 3)]
    [InlineData("bbbbb", 1)]
    [InlineData("pwwkew", 3)]
    [InlineData("abba", 2)]
    [InlineData(" ", 1)]
    [InlineData("", 0)]
    public void LengthOfLongestSubstring_finds_the_longest_window(string s, int expected) =>
        new Strings.LongestSubstringWithoutRepeatingCharacters.Solution().LengthOfLongestSubstring(s).ShouldBe(expected);

    [Theory]
    [InlineData(new[] { "eat", "tea", "tan", "ate", "nat", "bat" }, """[["ate","eat","tea"],["bat"],["nat","tan"]]""")]
    [InlineData(new[] { "" }, """[[""]]""")]
    [InlineData(new[] { "a" }, """[["a"]]""")]
    public void GroupAnagrams_groups_words_with_the_same_letters(string[] strs, string expected)
    {
        var groups = new Strings.GroupAnagrams.Solution().GroupAnagrams(strs);

        // Any group order is accepted, so compare a canonical (sorted) form.
        var canonical = groups
            .Select(g => g.Order(StringComparer.Ordinal).ToList())
            .OrderBy(g => g[0], StringComparer.Ordinal);
        Notation.Format(canonical).ShouldBe(expected);
    }

    [Theory]
    [InlineData("A man, a plan, a canal: Panama", true)]
    [InlineData("race a car", false)]
    [InlineData(" ", true)]
    [InlineData("0P", false)]
    [InlineData(".,", true)]
    public void IsPalindrome_ignores_case_and_non_alphanumerics(string s, bool expected) =>
        new Strings.ValidPalindrome.Solution().IsPalindrome(s).ShouldBe(expected);

    [Theory]
    [InlineData("anagram", "nagaram", true)]
    [InlineData("rat", "car", false)]
    [InlineData("a", "ab", false)]
    [InlineData("aacc", "ccac", false)]
    [InlineData("héllo", "olléh", true)]
    // Same UTF-16 code units, different code points (U+1F600 U+1F900 vs U+1F500 U+1FA00).
    [InlineData("\U0001F600\U0001F900", "\U0001F500\U0001FA00", false)]
    public void IsAnagram_compares_letter_counts(string s, string t, bool expected) =>
        new Strings.ValidAnagram.Solution().IsAnagram(s, t).ShouldBe(expected);
}
