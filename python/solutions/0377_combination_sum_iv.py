"""
Number of ordered sequences of the given numbers that sum to the target.
Approach: DP over totals; ways[t] sums ways[t - x] for each usable x, which
counts orderings separately because the total is the outer loop.
Time: O(target * len(nums)). Space: O(target).
"""
from typing import List


class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        ways = [0] * (target + 1)
        ways[0] = 1
        for total in range(1, target + 1):
            for x in nums:
                if x <= total:
                    ways[total] += ways[total - x]
        return ways[target]


if __name__ == "__main__":
    sol = Solution()
    assert sol.combinationSum4([1, 2, 3], 4) == 7
    assert sol.combinationSum4([9], 3) == 0
    print("OK")
