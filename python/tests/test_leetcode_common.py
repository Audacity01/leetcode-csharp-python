import pytest

from leetcode_common import ListNode, build_list, build_tree, list_values, tree_values


@pytest.mark.parametrize("values", [[], [1], [1, 2, 3]])
def test_list_round_trips(values: list[int]) -> None:
    assert list_values(build_list(values)) == values


def test_list_values_fails_fast_on_a_cycle() -> None:
    node = ListNode(1)
    node.next = node
    with pytest.raises(ValueError, match="cycle"):
        list_values(node)


@pytest.mark.parametrize(
    "values",
    [[], [1], [3, 9, 20, None, None, 15, 7], [1, None, 2], [1, 2, None, 3, None, 4]],
)
def test_tree_round_trips_leetcode_level_order(values: list[int | None]) -> None:
    assert tree_values(build_tree(values)) == values


def test_build_tree_treats_a_null_root_as_empty() -> None:
    assert build_tree([None]) is None
