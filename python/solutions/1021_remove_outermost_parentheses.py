"""
Remove the outermost parentheses of each primitive part of a valid parentheses string.
Approach: track depth; keep a bracket only when it is not at the outermost level.
Time: O(n). Space: O(n).
"""


class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        out = []
        depth = 0
        for ch in s:
            if ch == '(':
                if depth:
                    out.append(ch)
                depth += 1
            else:
                depth -= 1
                if depth:
                    out.append(ch)
        return ''.join(out)


if __name__ == "__main__":
    sol = Solution()
    assert sol.removeOuterParentheses("(()())(())") == "()()()"
    assert sol.removeOuterParentheses("(()())(())(()(()))") == "()()()()(())"
    assert sol.removeOuterParentheses("()()") == ""
    print("OK")
