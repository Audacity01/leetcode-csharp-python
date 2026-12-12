import pytest

from leetcode_common import ListNode, build_list, list_values
from problem_loader import load_solution


def build_list_with_cycle(values: list[int], pos: int) -> ListNode | None:
    """LeetCode's cycle notation: the tail links back to the node at `pos` (-1 = no cycle)."""
    head = build_list(values)
    if head is None or pos < 0:
        return head
    entry = None
    tail = head
    for i in range(len(values)):
        if i == pos:
            entry = tail
        if tail.next is None:
            break
        tail = tail.next
    tail.next = entry
    return head


@pytest.mark.parametrize(
    ("list1", "list2", "expected"),
    [
        ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
        ([], [], []),
        ([], [0], [0]),
        ([5], [1, 2, 3], [1, 2, 3, 5]),
    ],
)
def test_merge_two_lists_merges_in_order(
    list1: list[int], list2: list[int], expected: list[int]
) -> None:
    solution = load_solution("linked-lists/0021-merge-two-sorted-lists").Solution()
    merged = solution.mergeTwoLists(build_list(list1), build_list(list2))
    assert list_values(merged) == expected


@pytest.mark.parametrize(
    ("values", "pos", "expected"),
    [
        ([3, 2, 0, -4], 1, True),
        ([1, 2], 0, True),
        ([1], 0, True),
        ([1], -1, False),
        ([1, 2, 3, 4, 5], -1, False),
        ([], -1, False),
    ],
)
def test_has_cycle_detects_a_tail_that_links_back(
    values: list[int], pos: int, expected: bool
) -> None:
    solution = load_solution("linked-lists/0141-linked-list-cycle").Solution()
    assert solution.hasCycle(build_list_with_cycle(values, pos)) is expected


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
        ([1, 2], [2, 1]),
        ([], []),
    ],
)
def test_reverse_list_reverses_in_place(values: list[int], expected: list[int]) -> None:
    solution = load_solution("linked-lists/0206-reverse-linked-list").Solution()
    assert list_values(solution.reverseList(build_list(values))) == expected
