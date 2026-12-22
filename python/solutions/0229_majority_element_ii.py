"""
All values occurring more than a third of the time (at most two).
Approach: Boyer-Moore vote with two candidates, then a counting
pass to verify them.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cand1 = cand2 = None
        count1 = count2 = 0
        for x in nums:
            if x == cand1:
                count1 += 1
            elif x == cand2:
                count2 += 1
            elif count1 == 0:
                cand1, count1 = x, 1
            elif count2 == 0:
                cand2, count2 = x, 1
            else:
                count1 -= 1
                count2 -= 1
        return [c for c in (cand1, cand2)
                if c is not None and nums.count(c) > len(nums) // 3]


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.majorityElement([3, 2, 3])) == [3]
    assert sorted(sol.majorityElement([1])) == [1]
    assert sorted(sol.majorityElement([1, 2])) == [1, 2]
    print("OK")
