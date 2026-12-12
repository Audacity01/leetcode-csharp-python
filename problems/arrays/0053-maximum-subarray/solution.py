from itertools import islice


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        """Kadane: the best sum ending here is max(num, best ending at the previous index
        + num); track the overall maximum of those. Handles all-negative input.
        Time O(n), space O(1).
        """
        max_sum = current = nums[0]
        for num in islice(nums, 1, None):
            current = max(num, current + num)
            max_sum = max(max_sum, current)
        return max_sum
