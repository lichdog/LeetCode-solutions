"""
Smallest possible last stone when smashing pairs; equivalently split stones into two groups minimising the difference.
Approach: subset-sum DP up to half the total weight.
Time: O(n * total). Space: O(total).
"""
from typing import List


class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        total = sum(stones)
        reachable = {0}
        for s in stones:
            reachable |= {x + s for x in reachable if x + s <= total // 2}
        return total - 2 * max(reachable)


if __name__ == "__main__":
    sol = Solution()
    assert sol.lastStoneWeightII([2, 7, 4, 1, 8, 1]) == 1
    assert sol.lastStoneWeightII([31, 26, 33, 21, 40]) == 5
    print("OK")
