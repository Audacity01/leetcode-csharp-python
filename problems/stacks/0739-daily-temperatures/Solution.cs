namespace LeetCode.Stacks.DailyTemperatures;

public class Solution
{
    // Monotonic stack of indices still waiting for a warmer day; a warmer day pops
    // them and records the gap. Each index is pushed and popped once.
    // Time O(n), space O(n).
    public int[] DailyTemperatures(int[] temperatures)
    {
        int n = temperatures.Length;
        var result = new int[n];
        var stack = new Stack<int>();

        for (int i = 0; i < n; i++)
        {
            while (stack.Count > 0 && temperatures[i] > temperatures[stack.Peek()])
            {
                int idx = stack.Pop();
                result[idx] = i - idx;
            }
            stack.Push(i);
        }
        return result;
    }
}
