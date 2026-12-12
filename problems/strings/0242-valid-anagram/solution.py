class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """Count s's characters in a hash map, then spend them on t; going below zero fails.
        A map (not int[26]) also handles the Unicode follow-up.
        Time O(n), space O(k) for k distinct characters.
        """
        if len(s) != len(t):
            return False

        count: dict[str, int] = {}
        for c in s:
            count[c] = count.get(c, 0) + 1

        for c in t:
            remaining = count.get(c, 0) - 1
            if remaining < 0:
                return False
            count[c] = remaining
        return True
