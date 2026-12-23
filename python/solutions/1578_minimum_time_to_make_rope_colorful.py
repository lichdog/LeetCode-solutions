"""
Remove balloons so no two adjacent share a colour, minimising total
removal time (keep the costliest of each same-colour run).
Approach: per run, add run sum minus run max.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
        total = run_sum = run_max = 0
        for i, (c, t) in enumerate(zip(colors, neededTime)):
            if i and c != colors[i - 1]:
                total += run_sum - run_max
                run_sum = run_max = 0
            run_sum += t
            run_max = max(run_max, t)
        return total + run_sum - run_max


if __name__ == "__main__":
    s = Solution()
    assert s.minCost("abaac", [1, 2, 3, 4, 5]) == 3
    assert s.minCost("abc", [1, 2, 3]) == 0
    assert s.minCost("aabaa", [1, 2, 3, 4, 1]) == 2
    print("OK")
