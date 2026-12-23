"""
Return all pairs [a, b] with a < b whose difference is the minimum
absolute difference between any two elements, in ascending order.
Approach: sort; the minimum difference occurs between neighbours, so
scan adjacent pairs twice (or once, resetting on a new minimum).
Time: O(n log n). Space: O(n) for the answer.
"""
from typing import List


class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        arr = sorted(arr)
        best = None
        ans = []
        for a, b in zip(arr, arr[1:]):
            diff = b - a
            if best is None or diff < best:
                best = diff
                ans = [[a, b]]
            elif diff == best:
                ans.append([a, b])
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.minimumAbsDifference([4, 2, 1, 3]) == [[1, 2], [2, 3], [3, 4]]
    assert sol.minimumAbsDifference([1, 3, 6, 10, 15]) == [[1, 3]]
    assert sol.minimumAbsDifference(
        [3, 8, -10, 23, 19, -4, -14, 27]) == [[-14, -10], [19, 23], [23, 27]]
    print("OK")
