# 121. Best Time to Buy and Sell Stock

**Easy** · One pass, running minimum · [Problem statement on leetcode.com](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)

## Approach

Scan once, tracking the lowest price so far. Selling today earns `price - minPrice`; keep the best of those.

## Complexity

- Time: O(n)
- Space: O(1)

## Code

- C#: [`Solution.cs`](Solution.cs)
- Python: [`solution.py`](solution.py)
- Tests: [C#](../../../csharp/tests/LeetCode.Tests/ArraysTests.cs), [Python](../../../python/tests/test_arrays.py)
