"""
Fewest flips of length-k windows to make all bits 1, or -1.
Approach: greedy left to right with a difference array tracking active flips; a 0 must start a flip here.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def minKBitFlips(self, nums: List[int], k: int) -> int:
        n = len(nums)
        diff = [0] * (n + 1)
        active = flips = 0
        for i, x in enumerate(nums):
            active += diff[i]
            if (x + active) % 2 == 0:
                if i + k > n:
                    return -1
                flips += 1
                active += 1
                diff[i + k] -= 1
        return flips


if __name__ == "__main__":
    sol = Solution()
    assert sol.minKBitFlips([0, 1, 0], 1) == 2
    assert sol.minKBitFlips([1, 1, 0], 2) == -1
    assert sol.minKBitFlips([0, 0, 0, 1, 0, 1, 1, 0], 3) == 3
    print("OK")
