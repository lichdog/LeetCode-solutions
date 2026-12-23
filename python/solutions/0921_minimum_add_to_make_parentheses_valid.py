"""
Minimum insertions to balance a parentheses string.
Approach: count unmatched opens; unmatched closes each need an insert.
Time: O(n). Space: O(1).
"""


class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        balance = ans = 0
        for c in s:
            if c == "(":
                balance += 1
            elif balance:
                balance -= 1
            else:
                ans += 1
        return ans + balance


if __name__ == "__main__":
    s = Solution()
    assert s.minAddToMakeValid("())") == 1
    assert s.minAddToMakeValid("(((") == 3
    print("OK")
