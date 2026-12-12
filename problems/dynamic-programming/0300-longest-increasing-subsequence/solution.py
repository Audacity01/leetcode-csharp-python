from bisect import bisect_left


class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        """DP: dp[i] = 1 + max(dp[j]) over j < i with nums[j] < nums[i]; answer max(dp).
        Empty input returns 0. Time O(n^2), space O(n).
        """
        if not nums:
            return 0
        dp = [1] * len(nums)
        for i in range(1, len(nums)):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)

    def lengthOfLISBinarySearch(self, nums: list[int]) -> int:
        """Patience sorting: tails[k] is the smallest tail of an increasing subsequence of
        length k + 1. Each num replaces the first tail >= num (binary search) or appends.
        Time O(n log n), space O(n).
        """
        tails: list[int] = []
        for num in nums:
            i = bisect_left(tails, num)
            if i == len(tails):
                tails.append(num)
            else:
                tails[i] = num
        return len(tails)
