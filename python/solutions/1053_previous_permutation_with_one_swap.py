"""
Largest permutation smaller than the array obtainable with one swap, or the array itself.
Approach: find the rightmost descent, swap with the largest smaller value to its right (leftmost on ties), keeping the suffix untouched.
Time: O(n). Space: O(n) for the copy.
"""
from typing import List


class Solution:
    def prevPermOpt1(self, arr: List[int]) -> List[int]:
        a = list(arr)
        for i in range(len(a) - 2, -1, -1):
            if a[i] > a[i + 1]:
                j = max((j for j in range(i + 1, len(a)) if a[j] < a[i]),
                        key=lambda j: (a[j], -j))
                a[i], a[j] = a[j], a[i]
                break
        return a


if __name__ == "__main__":
    sol = Solution()
    assert sol.prevPermOpt1([3, 2, 1]) == [3, 1, 2]
    assert sol.prevPermOpt1([1, 1, 5]) == [1, 1, 5]
    assert sol.prevPermOpt1([1, 9, 4, 6, 7]) == [1, 7, 4, 6, 9]
    print("OK")
