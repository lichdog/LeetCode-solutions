"""
All n-digit numbers (no leading zero) whose adjacent digits differ by exactly k.
Approach: backtracking digit by digit.
Time: O(n * 2^n). Space: O(n) besides output.
"""
from typing import List


class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> List[int]:
        out = []

        def dfs(value, length):
            if length == n:
                out.append(value)
                return
            last = value % 10
            for d in {last + k, last - k}:
                if 0 <= d <= 9:
                    dfs(value * 10 + d, length + 1)

        for first in range(1, 10):
            dfs(first, 1)
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.numsSameConsecDiff(3, 7)) == [181, 292, 707, 818, 929]
    assert sorted(sol.numsSameConsecDiff(2, 1)) == [10, 12, 21, 23, 32, 34, 43, 45, 54, 56, 65, 67, 76, 78, 87, 89, 98]
    print("OK")
