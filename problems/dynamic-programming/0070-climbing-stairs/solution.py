class Solution:
    def climbStairs(self, n: int) -> int:
        """ways(n) = ways(n - 1) + ways(n - 2), i.e. Fibonacci; keep only the last two.
        Time O(n), space O(1).
        """
        if n <= 2:
            return n
        prev, curr = 1, 2
        for _ in range(3, n + 1):
            prev, curr = curr, prev + curr
        return curr
