"""
Whether the first player wins by repeatedly replacing n with n - d for a proper divisor d of n; unable to move loses.
Approach: DP over smaller values.
Time: O(n^2). Space: O(n).
"""


class Solution:
    def divisorGame(self, n: int) -> bool:
        win = [False] * (n + 1)
        for x in range(2, n + 1):
            win[x] = any(x % d == 0 and not win[x - d] for d in range(1, x))
        return win[n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.divisorGame(2) is True
    assert sol.divisorGame(3) is False
    print("OK")
