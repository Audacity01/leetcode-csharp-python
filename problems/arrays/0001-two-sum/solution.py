class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """Hash map, one pass: look up target - num among the values seen so far, then
        record num -> i. Checking before inserting avoids reusing an element.
        Time O(n), space O(n).
        """
        seen: dict[int, int] = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                return [seen[diff], i]
            seen[num] = i
        raise ValueError("no two numbers add up to target")
