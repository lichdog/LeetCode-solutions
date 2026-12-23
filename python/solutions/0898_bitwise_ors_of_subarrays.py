"""
Number of distinct bitwise ORs over all subarrays.
Approach: the set of ORs of subarrays ending at each position stays
small (bits only get added); carry it forward.
Time: O(32n). Space: O(32).
"""
from typing import List


class Solution:
    def subarrayBitwiseORs(self, arr: List[int]) -> int:
        seen = set(); cur = set()
        for x in arr:
            cur = {x | y for y in cur} | {x}
            seen |= cur
        return len(seen)


if __name__ == "__main__":
    s = Solution()
    assert s.subarrayBitwiseORs([1,2,4]) == 6
    assert s.subarrayBitwiseORs([1,1,2]) == 3
    assert s.subarrayBitwiseORs([1]) == 1
    print("OK")
