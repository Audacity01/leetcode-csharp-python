import pytest

from problem_loader import load_solution


@pytest.mark.parametrize(
    ("s", "expected"),
    [("abcabcbb", 3), ("bbbbb", 1), ("pwwkew", 3), ("abba", 2), (" ", 1), ("", 0)],
)
def test_length_of_longest_substring_finds_the_longest_window(s: str, expected: int) -> None:
    solution = load_solution("strings/0003-longest-substring-without-repeating-characters")
    assert solution.Solution().lengthOfLongestSubstring(s) == expected


@pytest.mark.parametrize(
    ("strs", "expected"),
    [
        (
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]],
        ),
        ([""], [[""]]),
        (["a"], [["a"]]),
    ],
)
def test_group_anagrams_groups_words_with_the_same_letters(
    strs: list[str], expected: list[list[str]]
) -> None:
    groups = load_solution("strings/0049-group-anagrams").Solution().groupAnagrams(strs)
    # Any group order is accepted, so compare a canonical (sorted) form.
    assert sorted(sorted(group) for group in groups) == expected


@pytest.mark.parametrize(
    ("s", "expected"),
    [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),
        ("0P", False),
        (".,", True),
    ],
)
def test_is_palindrome_ignores_case_and_non_alphanumerics(s: str, expected: bool) -> None:
    assert load_solution("strings/0125-valid-palindrome").Solution().isPalindrome(s) is expected


@pytest.mark.parametrize(
    ("s", "t", "expected"),
    [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("a", "ab", False),
        ("aacc", "ccac", False),
        ("héllo", "olléh", True),
        # Same UTF-16 code units, different code points (U+1F600 U+1F900 vs U+1F500 U+1FA00).
        ("\U0001f600\U0001f900", "\U0001f500\U0001fa00", False),
    ],
)
def test_is_anagram_compares_letter_counts(s: str, t: str, expected: bool) -> None:
    assert load_solution("strings/0242-valid-anagram").Solution().isAnagram(s, t) is expected
