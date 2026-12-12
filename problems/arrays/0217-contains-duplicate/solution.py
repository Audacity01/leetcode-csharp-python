class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        """Hash set: any duplicate makes the set smaller than the list.
        Time O(n), space O(n).
        """
        return len(nums) != len(set(nums))
