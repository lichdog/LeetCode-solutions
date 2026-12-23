"""
Interleave the two halves of a 2n array: x1, y1, x2, y2, ...
Approach: zip the halves and flatten.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        out = []
        for a, b in zip(nums[:n], nums[n:]):
            out += [a, b]
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.shuffle([2, 5, 1, 3, 4, 7], 3) == [2, 3, 5, 4, 1, 7]
    assert s.shuffle([1, 2, 3, 4, 4, 3, 2, 1], 4) == [1, 4, 2, 3, 3, 2, 4, 1]
    assert s.shuffle([1, 1, 2, 2], 2) == [1, 2, 1, 2]
    print("OK")
