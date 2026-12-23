"""
Send half of 2n people to each city at minimum total cost.
Approach: send everyone to A, then move the n people with the largest saving to B.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def twoCitySchedCost(self, costs: List[List[int]]) -> int:
        diffs = sorted(b - a for a, b in costs)
        return sum(a for a, _ in costs) + sum(diffs[:len(costs) // 2])


if __name__ == "__main__":
    sol = Solution()
    assert sol.twoCitySchedCost([[10, 20], [30, 200], [400, 50], [30, 20]]) == 110
    assert sol.twoCitySchedCost([[259, 770], [448, 54], [926, 667], [184, 139], [840, 118], [577, 469]]) == 1859
    assert sol.twoCitySchedCost([[515, 563], [451, 713], [537, 709], [343, 819], [855, 779], [457, 60], [650, 359], [631, 42]]) == 3086
    print("OK")
