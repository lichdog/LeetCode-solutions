"""
Score of a balanced parentheses string: () = 1, AB = A + B, (A) = 2A.
Approach: each "()" contributes 2^(depth) where depth is its nesting.
Time: O(n). Space: O(1).
"""


class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        ans = depth = 0
        for i, c in enumerate(s):
            if c == "(":
                depth += 1
            else:
                depth -= 1
                if s[i-1] == "(":
                    ans += 1 << depth
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.scoreOfParentheses("()") == 1
    assert s.scoreOfParentheses("(())") == 2
    assert s.scoreOfParentheses("()()") == 2
    assert s.scoreOfParentheses("(()(()))") == 6
    print("OK")
