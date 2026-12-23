"""
Pairs of songs whose total duration is a multiple of 60.
Approach: count durations modulo 60 and pair complementary remainders.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def numPairsDivisibleBy60(self, time: List[int]) -> int:
        counts = [0] * 60
        total = 0
        for t in time:
            total += counts[(-t) % 60]
            counts[t % 60] += 1
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.numPairsDivisibleBy60([30, 20, 150, 100, 40]) == 3
    assert sol.numPairsDivisibleBy60([60, 60, 60]) == 3
    print("OK")
