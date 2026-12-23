"""
Duplicate each zero in place, shifting right and dropping overflow beyond the original length.
Approach: count zeros that fit, then write backwards.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def duplicateZeros(self, arr: List[int]) -> None:
        n = len(arr)
        zeros = 0
        length = 0
        for x in arr:
            length += 2 if x == 0 else 1
            if length >= n:
                break
            zeros += x == 0
        i = n - 1
        j = n - 1 - zeros
        # j indexes the last source element that survives; handle a zero cut in half
        if length > n and arr[j] == 0:
            arr[i] = 0
            i -= 1
            j -= 1
        while j >= 0:
            arr[i] = arr[j]
            i -= 1
            if arr[j] == 0:
                arr[i] = 0
                i -= 1
            j -= 1


if __name__ == "__main__":
    sol = Solution()
    arr = [1, 0, 2, 3, 0, 4, 5, 0]
    sol.duplicateZeros(arr)
    assert arr == [1, 0, 0, 2, 3, 0, 0, 4]
    arr = [1, 2, 3]
    sol.duplicateZeros(arr)
    assert arr == [1, 2, 3]
    print("OK")
