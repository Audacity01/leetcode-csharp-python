class Solution:
    def rob(self, nums: list[int]) -> int:
        """best(i) = max(best(i - 1), best(i - 2) + nums[i]), rolled into two variables.
        Empty and one-house inputs fall out of the recurrence without guards.
        Time O(n), space O(1).
        """
        prev2 = prev1 = 0
        for num in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + num)
        return prev1
