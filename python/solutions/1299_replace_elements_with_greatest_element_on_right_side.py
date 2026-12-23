"""
Replace each element with the greatest element to its right, and the
last element with -1.
Approach: scan from the right keeping the maximum seen so far.
Time: O(n). Space: O(1) besides the answer.
"""
from typing import List


class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        ans = [-1] * len(arr)
        greatest = -1
        for i in range(len(arr) - 1, -1, -1):
            ans[i] = greatest
            greatest = max(greatest, arr[i])
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.replaceElements([17, 18, 5, 4, 6, 1]) == [18, 6, 6, 6, 1, -1]
    assert sol.replaceElements([400]) == [-1]
    print("OK")
