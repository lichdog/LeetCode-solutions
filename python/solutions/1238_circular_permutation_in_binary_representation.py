"""
Return a permutation of 0..2^n-1 starting at the given start, where
consecutive values (including last to first) differ in exactly one bit.
Approach: the binary reflected Gray code i ^ (i >> 1) has this property;
rotate it so it begins at start.
Time: O(2^n). Space: O(2^n).
"""
from typing import List


class Solution:
    def circularPermutation(self, n: int, start: int) -> List[int]:
        gray = [i ^ (i >> 1) for i in range(1 << n)]
        idx = gray.index(start)
        return gray[idx:] + gray[:idx]


if __name__ == "__main__":
    sol = Solution()
    assert sol.circularPermutation(2, 3) == [3, 2, 0, 1]
    assert sol.circularPermutation(3, 2) == [2, 6, 7, 5, 4, 0, 1, 3]
    print("OK")
