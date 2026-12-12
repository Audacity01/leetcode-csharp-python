class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """Sliding window with each character's last index: on a repeat inside the window,
        move start past it (stale indices before start are ignored, e.g. "abba").
        Time O(n), space O(min(n, alphabet size)).
        """
        seen: dict[str, int] = {}
        max_len = start = 0
        for i, ch in enumerate(s):
            if ch in seen and seen[ch] >= start:
                start = seen[ch] + 1
            seen[ch] = i
            max_len = max(max_len, i - start + 1)
        return max_len
