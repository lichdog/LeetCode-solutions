"""
Count ways to paint n fence posts with k colours, never three alike in a row.
Approach: DP tracking paint jobs ending in two same colours vs a different colour; each step extends both states.
Time: O(n). Space: O(1).
"""


class Solution:
    def numWays(self, n: int, k: int) -> int:
        if n == 0:
            return 0
        if n == 1:
            return k
        same = k          # first two posts share a colour
        diff = k * (k - 1)  # first two posts differ
        for _ in range(3, n + 1):
            same, diff = diff, (same + diff) * (k - 1)
        return same + diff


if __name__ == "__main__":
    sol = Solution()
    assert sol.numWays(3, 2) == 6
    assert sol.numWays(1, 1) == 1
    assert sol.numWays(7, 2) == 42
    print("OK")
