"""
Evaluate an expression with non-negative integers, +, -, parentheses,
and spaces (unary minus appears via forms like "-(...)").
Approach: scan once keeping a running result and current sign; on
"(" push (result, sign) and restart, on ")" fold the inner value
back with the saved sign.
Time: O(n). Space: O(n) for nesting depth.
"""


class Solution:
    def calculate(self, s: str) -> int:
        result = 0
        sign = 1
        stack = []
        i = 0
        while i < len(s):
            ch = s[i]
            if ch.isdigit():
                num = 0
                while i < len(s) and s[i].isdigit():
                    num = num * 10 + int(s[i])
                    i += 1
                result += sign * num
                continue
            if ch == "+":
                sign = 1
            elif ch == "-":
                sign = -1
            elif ch == "(":
                stack.append((result, sign))
                result, sign = 0, 1
            elif ch == ")":
                prev_result, prev_sign = stack.pop()
                result = prev_result + prev_sign * result
            i += 1
        return result


if __name__ == "__main__":
    sol = Solution()
    assert sol.calculate("1 + 1") == 2
    assert sol.calculate(" 2-1 + 2 ") == 3
    assert sol.calculate("(1+(4+5+2)-3)+(6+8)") == 23
    print("OK")
