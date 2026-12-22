"""
Evaluate an arithmetic expression with +, -, * and / (truncating
division), respecting operator precedence, without parentheses.
Approach: one pass keeping the last term; * and / fold into it,
+ and - flush it into the running total.
Time: O(n). Space: O(1).
"""


class Solution:
    def calculate(self, s: str) -> int:
        total = 0
        last = 0
        num = 0
        op = "+"
        for i, ch in enumerate(s):
            if ch.isdigit():
                num = num * 10 + int(ch)
            if (not ch.isdigit() and ch != " ") or i == len(s) - 1:
                if op == "+":
                    total += last
                    last = num
                elif op == "-":
                    total += last
                    last = -num
                elif op == "*":
                    last *= num
                else:  # "/": truncate toward zero
                    last = int(last / num)
                op = ch
                num = 0
        return total + last


if __name__ == "__main__":
    sol = Solution()
    assert sol.calculate("3+2*2") == 7
    assert sol.calculate(" 3/2 ") == 1
    assert sol.calculate(" 3+5 / 2 ") == 5
    print("OK")
