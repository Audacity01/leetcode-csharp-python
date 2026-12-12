class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        """One pass: track the cheapest price so far; selling today would earn
        price - min_price, so keep the best of those. Empty input returns 0.
        Time O(n), space O(1).
        """
        min_price = prices[0] if prices else 0
        max_profit = 0
        for price in prices:
            if price < min_price:
                min_price = price
            elif price - min_price > max_profit:
                max_profit = price - min_price
        return max_profit
