"""
Expand [freq, val, freq, val, ...] into val repeated freq times, in order.
Approach: walk the pairs and extend the output.
Time: O(output). Space: O(output).
"""
from typing import List


class Solution:
    def decompressRLElist(self, nums: List[int]) -> List[int]:
        out = []
        for i in range(0, len(nums), 2):
            out += [nums[i + 1]] * nums[i]
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.decompressRLElist([1, 2, 3, 4]) == [2, 4, 4, 4]
    assert s.decompressRLElist([1, 1, 2, 3]) == [1, 3, 3]
    print("OK")
