import pytest

from problem_loader import load_solution


@pytest.mark.parametrize(
    ("s", "expected"),
    [
        ("()", True),
        ("()[]{}", True),
        ("([])", True),
        ("", True),
        ("(]", False),
        ("([)]", False),
        ("((", False),
        ("]", False),
    ],
)
def test_is_valid_matches_brackets(s: str, expected: bool) -> None:
    assert load_solution("stacks/0020-valid-parentheses").Solution().isValid(s) is expected


@pytest.mark.parametrize(
    ("tokens", "expected"),
    [
        (["2", "1", "+", "3", "*"], 9),
        (["4", "13", "5", "/", "+"], 6),
        (["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"], 22),
        (["5", "1", "2", "+", "4", "*", "+", "3", "-"], 14),
        (["7", "-2", "/"], -3),
        (["-7", "2", "/"], -3),
        (["42"], 42),
    ],
)
def test_eval_rpn_evaluates_postfix_with_truncating_division(
    tokens: list[str], expected: int
) -> None:
    solution = load_solution("stacks/0150-evaluate-reverse-polish-notation").Solution()
    assert solution.evalRPN(tokens) == expected


def test_min_stack_tracks_the_minimum_through_pushes_and_pops() -> None:
    stack = load_solution("stacks/0155-min-stack").MinStack()
    stack.push(-2)
    stack.push(0)
    stack.push(-3)
    assert stack.getMin() == -3
    stack.pop()
    assert stack.top() == 0
    assert stack.getMin() == -2


def test_min_stack_keeps_a_repeated_minimum_until_both_copies_are_popped() -> None:
    stack = load_solution("stacks/0155-min-stack").MinStack()
    stack.push(0)
    stack.push(1)
    stack.push(0)
    assert stack.getMin() == 0
    stack.pop()
    assert stack.getMin() == 0
    stack.pop()
    stack.pop()
    stack.push(5)
    assert stack.getMin() == 5


@pytest.mark.parametrize(
    ("temperatures", "expected"),
    [
        ([73, 74, 75, 71, 69, 72, 76, 73], [1, 1, 4, 2, 1, 1, 0, 0]),
        ([30, 40, 50, 60], [1, 1, 1, 0]),
        ([30, 60, 90], [1, 1, 0]),
        ([90, 60, 30], [0, 0, 0]),
    ],
)
def test_daily_temperatures_counts_days_until_warmer(
    temperatures: list[int], expected: list[int]
) -> None:
    solution = load_solution("stacks/0739-daily-temperatures").Solution()
    assert solution.dailyTemperatures(temperatures) == expected
