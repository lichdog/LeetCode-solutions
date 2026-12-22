"""
Find the length of the longest well-formed parentheses substring.
Approach: stack of indices seeded with -1; each ')' pops and measures back to the new top.
Time: O(n). Space: O(n).
"""


class Solution:
    def longestValidParentheses(self, s: str) -> int:
        stack = [-1]
        best = 0
        for i, ch in enumerate(s):
            if ch == "(":
                stack.append(i)
            else:
                stack.pop()
                if stack:
                    best = max(best, i - stack[-1])
                else:
                    stack.append(i)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestValidParentheses("(()") == 2
    assert sol.longestValidParentheses(")()())") == 4
    assert sol.longestValidParentheses("") == 0
    print("OK")
