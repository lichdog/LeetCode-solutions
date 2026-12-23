"""
After each query adds val to nums[index], report the sum of even values.
Approach: maintain the running even sum, adjusting for the changed element only.
Time: O(n + q). Space: O(q) for the answer.
"""
from typing import List


class Solution:
    def sumEvenAfterQueries(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        a = list(nums)
        even_sum = sum(x for x in a if x % 2 == 0)
        out = []
        for val, i in queries:
            if a[i] % 2 == 0:
                even_sum -= a[i]
            a[i] += val
            if a[i] % 2 == 0:
                even_sum += a[i]
            out.append(even_sum)
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.sumEvenAfterQueries([1, 2, 3, 4], [[1, 0], [-3, 1], [-4, 0], [2, 3]]) == [8, 6, 2, 4]
    assert sol.sumEvenAfterQueries([1], [[4, 0]]) == [0]
    print("OK")
