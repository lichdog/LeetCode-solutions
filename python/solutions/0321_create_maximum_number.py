"""
Largest number of length k formed by merging subsequences of two arrays.
Approach: for every split of k between the arrays, take each array's lexicographically largest subsequence of that length (monotonic stack), merge the two greedily by suffix comparison, and keep the best result.
Time: O(k * (m + n + k^2)). Space: O(k).
"""
from typing import List


class Solution:
    def maxNumber(self, nums1: List[int], nums2: List[int], k: int) -> List[int]:
        def best_subseq(nums, take):
            drop = len(nums) - take
            stack = []
            for x in nums:
                while drop and stack and stack[-1] < x:
                    stack.pop()
                    drop -= 1
                stack.append(x)
            return stack[:take]

        def merge(a, b):
            out = []
            while a or b:
                if a > b:
                    out.append(a[0])
                    a = a[1:]
                else:
                    out.append(b[0])
                    b = b[1:]
            return out

        ans = []
        for take1 in range(max(0, k - len(nums2)), min(k, len(nums1)) + 1):
            cand = merge(best_subseq(nums1, take1),
                         best_subseq(nums2, k - take1))
            ans = max(ans, cand)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxNumber([3, 4, 6, 5], [9, 1, 2, 5, 8, 3], 5) == [9, 8, 6, 5, 3]
    assert sol.maxNumber([6, 7], [6, 0, 4], 5) == [6, 7, 6, 0, 4]
    assert sol.maxNumber([3, 9], [8, 9], 3) == [9, 8, 9]
    print("OK")
