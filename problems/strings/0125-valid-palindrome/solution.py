class Solution:
    def isPalindrome(self, s: str) -> bool:
        """Two pointers from both ends, skipping non-alphanumerics and comparing the rest
        case-insensitively, without building a filtered copy. Time O(n), space O(1).
        """
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True
