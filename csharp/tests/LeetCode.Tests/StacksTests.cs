namespace LeetCode.Tests;

public class StacksTests
{
    [Theory]
    [InlineData("()", true)]
    [InlineData("()[]{}", true)]
    [InlineData("([])", true)]
    [InlineData("", true)]
    [InlineData("(]", false)]
    [InlineData("([)]", false)]
    [InlineData("((", false)]
    [InlineData("]", false)]
    public void IsValid_matches_brackets(string s, bool expected) =>
        new Stacks.ValidParentheses.Solution().IsValid(s).ShouldBe(expected);

    [Theory]
    [InlineData(new[] { "2", "1", "+", "3", "*" }, 9)]
    [InlineData(new[] { "4", "13", "5", "/", "+" }, 6)]
    [InlineData(new[] { "10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+" }, 22)]
    [InlineData(new[] { "5", "1", "2", "+", "4", "*", "+", "3", "-" }, 14)]
    [InlineData(new[] { "7", "-2", "/" }, -3)]
    [InlineData(new[] { "-7", "2", "/" }, -3)]
    [InlineData(new[] { "42" }, 42)]
    public void EvalRPN_evaluates_postfix_with_truncating_division(string[] tokens, int expected) =>
        new Stacks.EvaluateReversePolishNotation.Solution().EvalRPN(tokens).ShouldBe(expected);

    [Fact]
    public void MinStack_tracks_the_minimum_through_pushes_and_pops()
    {
        var stack = new Stacks.MinStack.MinStack();
        stack.Push(-2);
        stack.Push(0);
        stack.Push(-3);
        stack.GetMin().ShouldBe(-3);
        stack.Pop();
        stack.Top().ShouldBe(0);
        stack.GetMin().ShouldBe(-2);
    }

    [Fact]
    public void MinStack_keeps_a_repeated_minimum_until_both_copies_are_popped()
    {
        var stack = new Stacks.MinStack.MinStack();
        stack.Push(0);
        stack.Push(1);
        stack.Push(0);
        stack.GetMin().ShouldBe(0);
        stack.Pop();
        stack.GetMin().ShouldBe(0);
        stack.Pop();
        stack.Pop();
        stack.Push(5);
        stack.GetMin().ShouldBe(5);
    }

    [Theory]
    [InlineData(new[] { 73, 74, 75, 71, 69, 72, 76, 73 }, new[] { 1, 1, 4, 2, 1, 1, 0, 0 })]
    [InlineData(new[] { 30, 40, 50, 60 }, new[] { 1, 1, 1, 0 })]
    [InlineData(new[] { 30, 60, 90 }, new[] { 1, 1, 0 })]
    [InlineData(new[] { 90, 60, 30 }, new[] { 0, 0, 0 })]
    public void DailyTemperatures_counts_days_until_warmer(int[] temperatures, int[] expected) =>
        new Stacks.DailyTemperatures.Solution().DailyTemperatures(temperatures).ShouldBe(expected);
}
