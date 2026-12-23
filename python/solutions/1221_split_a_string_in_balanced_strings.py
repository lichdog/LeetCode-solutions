"""
A balanced string has equally many L and R characters; split the given
balanced string into the maximum number of balanced substrings.
Approach: greedily cut whenever the running L/R balance returns to zero.
Time: O(n). Space: O(1).
"""


class Solution:
    def balancedStringSplit(self, s: str) -> int:
        balance = 0
        parts = 0
        for ch in s:
            balance += 1 if ch == "L" else -1
            if balance == 0:
                parts += 1
        return parts


if __name__ == "__main__":
    sol = Solution()
    assert sol.balancedStringSplit("RLRRLLRLRL") == 4
    assert sol.balancedStringSplit("RLLLLRRRLR") == 3
    assert sol.balancedStringSplit("LLLLRRRR") == 1
    print("OK")
