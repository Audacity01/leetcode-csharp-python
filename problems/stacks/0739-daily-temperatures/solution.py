class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        """Monotonic stack of indices still waiting for a warmer day; a warmer day pops
        them and records the gap. Each index is pushed and popped once.
        Time O(n), space O(n).
        """
        n = len(temperatures)
        result = [0] * n
        stack: list[int] = []
        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                idx = stack.pop()
                result[idx] = i - idx
            stack.append(i)
        return result
