import operator
from collections.abc import Callable


def _divide(a: int, b: int) -> int:
    """Integer division that truncates toward zero, as the problem asks (// floors)."""
    quotient = abs(a) // abs(b)
    return quotient if (a < 0) == (b < 0) else -quotient


OPERATORS: dict[str, Callable[[int, int], int]] = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": _divide,
}


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        """Stack: push numbers; an operator pops b then a and pushes a op b.
        Division truncates toward zero. Time O(n), space O(n).
        """
        stack: list[int] = []
        for token in tokens:
            if token in OPERATORS:
                b, a = stack.pop(), stack.pop()
                stack.append(OPERATORS[token](a, b))
            else:
                stack.append(int(token))
        return stack.pop()
