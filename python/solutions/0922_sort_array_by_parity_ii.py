"""
Rearrange so even indices hold even values and odd indices odd values.
Approach: place evens and odds into their slots with two pointers.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def sortArrayByParityII(self, nums: List[int]) -> List[int]:
        ans = [0]*len(nums)
        even = 0; odd = 1
        for x in nums:
            if x % 2 == 0:
                ans[even] = x; even += 2
            else:
                ans[odd] = x; odd += 2
        return ans


if __name__ == "__main__":
    s = Solution()
    out = s.sortArrayByParityII([4,2,5,7])
    assert sorted(out) == [2,4,5,7]
    assert all(v % 2 == i % 2 for i, v in enumerate(out))
    assert s.sortArrayByParityII([2,3]) == [2,3]
    print("OK")
