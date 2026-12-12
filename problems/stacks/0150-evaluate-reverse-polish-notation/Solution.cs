using System.Globalization;

namespace LeetCode.Stacks.EvaluateReversePolishNotation;

public class Solution
{
    // Stack: push numbers; an operator pops b then a and pushes a op b.
    // Division truncates toward zero. Time O(n), space O(n).
    public int EvalRPN(string[] tokens)
    {
        var stack = new Stack<int>();

        foreach (var token in tokens)
        {
            if (token is "+" or "-" or "*" or "/")
            {
                int b = stack.Pop();
                int a = stack.Pop();
                stack.Push(token switch
                {
                    "+" => a + b,
                    "-" => a - b,
                    "*" => a * b,
                    _ => a / b, // C# integer division truncates toward zero, as the problem asks
                });
            }
            else
            {
                stack.Push(int.Parse(token, CultureInfo.InvariantCulture));
            }
        }
        return stack.Pop();
    }
}
