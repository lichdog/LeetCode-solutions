"""
Ways to assign + or - to each number so the expression equals the target.
Approach: choosing the positively-signed subset P gives sum(P) = (total +
target) / 2, reducing it to counting subsets with that sum via DP.
Time: O(n * total). Space: O(total).
"""
from typing import List


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        if (total + target) % 2 or abs(target) > total:
            return 0
        goal = (total + target) // 2
        ways = [0] * (goal + 1)
        ways[0] = 1
        for x in nums:
            for s in range(goal, x - 1, -1):
                ways[s] += ways[s - x]
        return ways[goal]


if __name__ == "__main__":
    sol = Solution()
    assert sol.findTargetSumWays([1, 1, 1, 1, 1], 3) == 5
    assert sol.findTargetSumWays([1], 1) == 1
    print("OK")
