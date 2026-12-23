"""
Count friend requests under the age rules (no request to someone at most
half your age plus 7, or older than you).
Approach: sort ages; for each x count ages in (x/2 + 7, x] by binary
search, excluding self.
Time: O(n log n). Space: O(1).
"""
from typing import List
from bisect import bisect_right


class Solution:
    def numFriendRequests(self, ages: List[int]) -> int:
        ages.sort(); ans = 0
        for x in ages:
            if x < 15:
                continue
            lo = bisect_right(ages, x//2 + 7)
            hi = bisect_right(ages, x)
            ans += max(0, hi - lo - 1)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.numFriendRequests([16,16]) == 2
    assert s.numFriendRequests([16,17,18]) == 2
    assert s.numFriendRequests([20,30,100,110,120]) == 3
    print("OK")
