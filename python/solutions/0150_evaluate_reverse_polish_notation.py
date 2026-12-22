"""
Evaluate an arithmetic expression in postfix (reverse Polish) form;
division truncates toward zero.
Approach: stack of operands; an operator pops two values (note the
order) and pushes the result.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for tok in tokens:
            if tok in "+-*/":
                b = stack.pop()
                a = stack.pop()
                if tok == "+":
                    stack.append(a + b)
                elif tok == "-":
                    stack.append(a - b)
                elif tok == "*":
                    stack.append(a * b)
                else:
                    stack.append(abs(a) // abs(b) * (1 if (a < 0) == (b < 0) else -1))
            else:
                stack.append(int(tok))
        return stack[0]


if __name__ == "__main__":
    sol = Solution()
    assert sol.evalRPN(["2", "1", "+", "3", "*"]) == 9
    assert sol.evalRPN(["4", "13", "5", "/", "+"]) == 6
    assert sol.evalRPN(["10", "6", "9", "3", "+", "-11", "*", "/",
                        "*", "17", "+", "5", "+"]) == 22
    print("OK")
