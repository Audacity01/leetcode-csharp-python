namespace LeetCode.Stacks.MinStack;

// Two stacks: values, plus a stack of minimums that gets a value whenever it is <=
// the current minimum (so repeated minimums survive a pop). Every operation is O(1);
// space O(n).
public class MinStack
{
    private readonly Stack<int> _stack;
    private readonly Stack<int> _minStack;

    public MinStack()
    {
        _stack = new Stack<int>();
        _minStack = new Stack<int>();
    }

    public void Push(int val)
    {
        _stack.Push(val);
        if (_minStack.Count == 0 || val <= _minStack.Peek())
            _minStack.Push(val);
    }

    public void Pop()
    {
        if (_stack.Pop() == _minStack.Peek())
            _minStack.Pop();
    }

    public int Top() => _stack.Peek();
    public int GetMin() => _minStack.Peek();
}
