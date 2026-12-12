import pytest

from leetcode_common import build_tree, tree_values
from problem_loader import load_solution


@pytest.mark.parametrize(
    ("tree", "expected"),
    [
        ([2, 1, 3], True),
        ([5, 1, 4, None, None, 3, 6], False),
        ([5, 4, 6, None, None, 3, 7], False),
        ([2, 2, 2], False),
        ([2**31 - 1], True),
        ([-(2**31), None, 2**31 - 1], True),
        ([], True),
    ],
)
def test_is_valid_bst_checks_every_node_against_its_bounds(
    tree: list[int | None], expected: bool
) -> None:
    solution = load_solution("trees/0098-validate-binary-search-tree").Solution()
    assert solution.isValidBST(build_tree(tree)) is expected


@pytest.mark.parametrize(
    ("tree", "expected"),
    [
        ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
        ([1], [[1]]),
        ([], []),
        ([1, 2, None, 3, None, 4], [[1], [2], [3], [4]]),
    ],
)
def test_level_order_groups_values_by_depth(
    tree: list[int | None], expected: list[list[int]]
) -> None:
    solution = load_solution("trees/0102-binary-tree-level-order-traversal").Solution()
    assert solution.levelOrder(build_tree(tree)) == expected


@pytest.mark.parametrize(
    ("tree", "expected"),
    [([3, 9, 20, None, None, 15, 7], 3), ([1, None, 2], 2), ([], 0)],
)
def test_max_depth_counts_nodes_on_the_longest_path(tree: list[int | None], expected: int) -> None:
    solution = load_solution("trees/0104-maximum-depth-of-binary-tree").Solution()
    assert solution.maxDepth(build_tree(tree)) == expected


@pytest.mark.parametrize(
    ("tree", "expected"),
    [
        ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
        ([2, 1, 3], [2, 3, 1]),
        ([1, 2], [1, None, 2]),
        ([], []),
    ],
)
def test_invert_tree_mirrors_the_tree(tree: list[int | None], expected: list[int | None]) -> None:
    solution = load_solution("trees/0226-invert-binary-tree").Solution()
    assert tree_values(solution.invertTree(build_tree(tree))) == expected
