import pytest

from problem_loader import load_solution


@pytest.mark.parametrize(
    ("nums", "target", "expected"),
    [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([-3, 4, 3, 90], 0, [0, 2]),
    ],
)
def test_two_sum_returns_the_indices_of_the_pair(
    nums: list[int], target: int, expected: list[int]
) -> None:
    assert load_solution("arrays/0001-two-sum").Solution().twoSum(nums, target) == expected


def test_two_sum_raises_when_no_pair_adds_up() -> None:
    with pytest.raises(ValueError, match="no two numbers"):
        load_solution("arrays/0001-two-sum").Solution().twoSum([1, 2], 7)


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
        ([0, 1, 1], []),
        ([0, 0, 0], [[0, 0, 0]]),
        ([0, 0, 0, 0], [[0, 0, 0]]),
        ([-2, 0, 0, 2, 2], [[-2, 0, 2]]),
    ],
)
def test_three_sum_returns_unique_triplets(nums: list[int], expected: list[list[int]]) -> None:
    assert load_solution("arrays/0015-3sum").Solution().threeSum(nums) == expected


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ([1], 1),
        ([5, 4, -1, 7, 8], 23),
        ([-3, -1, -2], -1),
    ],
)
def test_max_subarray_returns_the_largest_sum(nums: list[int], expected: int) -> None:
    assert load_solution("arrays/0053-maximum-subarray").Solution().maxSubArray(nums) == expected


@pytest.mark.parametrize(
    ("prices", "expected"),
    [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([2, 4, 1], 2),
        ([], 0),
    ],
)
def test_max_profit_returns_the_best_single_trade(prices: list[int], expected: int) -> None:
    solution = load_solution("arrays/0121-best-time-to-buy-and-sell-stock").Solution()
    assert solution.maxProfit(prices) == expected


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
        ([], False),
    ],
)
def test_contains_duplicate_detects_repeats(nums: list[int], expected: bool) -> None:
    solution = load_solution("arrays/0217-contains-duplicate").Solution()
    assert solution.containsDuplicate(nums) is expected
