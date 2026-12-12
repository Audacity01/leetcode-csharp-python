class Solution:
    def isValid(self, s: str) -> bool:
        """Stack: push openers; each closer must pop its matching opener.
        Valid when nothing is left open. Time O(n), space O(n).
        """
        stack: list[str] = []
        mapping = {")": "(", "]": "[", "}": "{"}
        for ch in s:
            if ch in mapping:
                if not stack or stack[-1] != mapping[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)
        return len(stack) == 0
