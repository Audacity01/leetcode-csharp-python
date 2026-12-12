namespace LeetCode.Stacks.ValidParentheses;

public class Solution
{
    // Stack: push openers; each closer must pop its matching opener.
    // Valid when nothing is left open. Time O(n), space O(n).
    public bool IsValid(string s)
    {
        var stack = new Stack<char>();
        var pairs = new Dictionary<char, char> { [')'] = '(', [']'] = '[', ['}'] = '{' };

        foreach (char c in s)
        {
            if (pairs.TryGetValue(c, out char open))
            {
                if (!stack.TryPop(out char top) || top != open)
                    return false;
            }
            else
            {
                stack.Push(c);
            }
        }
        return stack.Count == 0;
    }
}
