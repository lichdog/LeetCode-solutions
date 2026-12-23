"""
Cars heading to a target form fleets when a faster car catches a slower
one; count fleets arriving.
Approach: sort by position descending, track arrival times, and start a
new fleet only when a car arrives later than the fleet ahead.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int],
                 speed: List[int]) -> int:
        fleets = 0; slowest = -1.0
        for p, v in sorted(zip(position, speed), reverse=True):
            t = (target - p) / v
            if t > slowest:
                fleets += 1; slowest = t
        return fleets


if __name__ == "__main__":
    s = Solution()
    assert s.carFleet(12, [10,8,0,5,3], [2,4,1,1,3]) == 3
    assert s.carFleet(10, [3], [3]) == 1
    assert s.carFleet(100, [0,2,4], [4,2,1]) == 1
    print("OK")
