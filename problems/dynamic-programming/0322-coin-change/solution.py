class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        """Bottom-up DP: dp[i] = min(dp[i - coin] + 1) over coins <= i, with amount + 1
        as the unreachable sentinel. Time O(amount * len(coins)), space O(amount).
        """
        # amount + 1 is an "unreachable" sentinel: no answer can need more coins than that.
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for i in range(1, amount + 1):
            for c in coins:
                if c <= i:
                    dp[i] = min(dp[i], dp[i - c] + 1)
        return dp[amount] if dp[amount] <= amount else -1
