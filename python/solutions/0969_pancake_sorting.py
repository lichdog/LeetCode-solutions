"""
Sort by repeatedly reversing a prefix; return the flip lengths used.
Approach: bring the largest remaining value to the front, then flip it into place.
Time: O(n^2). Space: O(n) for the copy and answer.
"""
from typing import List


class Solution:
    def pancakeSort(self, arr: List[int]) -> List[int]:
        a = list(arr)
        flips = []
        for size in range(len(a), 1, -1):
            i = a.index(max(a[:size]))
            if i == size - 1:
                continue
            if i:
                a[:i + 1] = reversed(a[:i + 1])
                flips.append(i + 1)
            a[:size] = reversed(a[:size])
            flips.append(size)
        return flips


if __name__ == "__main__":
    sol = Solution()
    for arr in ([3, 2, 4, 1], [1, 2, 3]):
        a = list(arr)
        for k in sol.pancakeSort(arr):
            a[:k] = reversed(a[:k])
        assert a == sorted(arr)
    print("OK")
