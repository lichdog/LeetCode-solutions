"""
Choose an empty seat maximising distance to the nearest occupied seat.
Approach: leading/trailing empty runs count fully; interior runs count
half (rounded up).
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def maxDistToClosest(self, seats: List[int]) -> int:
        ans = 0; run = 0; seen = False
        for x in seats:
            if x:
                ans = max(ans, run if not seen else (run + 1)//2)
                seen = True; run = 0
            else:
                run += 1
        return max(ans, run)


if __name__ == "__main__":
    s = Solution()
    assert s.maxDistToClosest([1,0,0,0,1,0,1]) == 2
    assert s.maxDistToClosest([1,0,0,0]) == 3
    assert s.maxDistToClosest([0,1]) == 1
    print("OK")
