import pytest

from problem_loader import load_solution


@pytest.mark.parametrize(
    ("n", "expected"),
    [(1, 1), (2, 2), (3, 3), (5, 8), (45, 1_836_311_903)],
)
def test_climb_stairs_counts_the_distinct_ways(n: int, expected: int) -> None:
    solution = load_solution("dynamic-programming/0070-climbing-stairs").Solution()
    assert solution.climbStairs(n) == expected


@pytest.mark.parametrize(
    ("coins", "amount", "expected"),
    [
        ([1, 2, 5], 11, 3),
        ([2], 3, -1),
        ([1], 0, 0),
        ([186, 419, 83, 408], 6249, 20),
    ],
)
def test_coin_change_returns_the_fewest_coins_or_minus_one(
    coins: list[int], amount: int, expected: int
) -> None:
    solution = load_solution("dynamic-programming/0322-coin-change").Solution()
    assert solution.coinChange(coins, amount) == expected


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([1, 2, 3, 1], 4),
        ([2, 7, 9, 3, 1], 12),
        ([2, 1, 1, 2], 4),
        ([5], 5),
        ([], 0),
    ],
)
def test_rob_returns_the_best_haul_without_adjacent_houses(nums: list[int], expected: int) -> None:
    assert load_solution("dynamic-programming/0198-house-robber").Solution().rob(nums) == expected


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([10, 9, 2, 5, 3, 7, 101, 18], 4),
        ([0, 1, 0, 3, 2, 3], 4),
        ([7, 7, 7, 7, 7, 7, 7], 1),
        ([4, 10, 4, 3, 8, 9], 3),
        ([], 0),
    ],
)
def test_length_of_lis_both_variants_agree(nums: list[int], expected: int) -> None:
    solution = load_solution("dynamic-programming/0300-longest-increasing-subsequence").Solution()
    assert solution.lengthOfLIS(nums) == expected
    assert solution.lengthOfLISBinarySearch(nums) == expected
