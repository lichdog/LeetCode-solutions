"""
Whether the string reduces to empty by repeatedly deleting the substring "abc".
Approach: stack; pop a trailing a,b when c arrives on top of them.
Time: O(n). Space: O(n).
"""


class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for ch in s:
            if ch == 'c' and len(stack) >= 2 and stack[-2:] == ['a', 'b']:
                stack.pop()
                stack.pop()
            else:
                stack.append(ch)
        return not stack


if __name__ == "__main__":
    sol = Solution()
    assert sol.isValid("aabcbc") is True
    assert sol.isValid("abcabcababcc") is True
    assert sol.isValid("abccba") is False
    print("OK")
