"""
Largest XOR obtainable from a pair of numbers in the array.
Approach: insert all numbers into a binary trie, then for each number walk
down preferring the opposite bit at every level.
Time: O(n * bits). Space: O(n * bits).
"""
from typing import List


class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        top_bit = max(nums).bit_length() - 1
        root = {}
        for x in nums:
            node = root
            for bit in range(top_bit, -1, -1):
                node = node.setdefault((x >> bit) & 1, {})
        best = 0
        for x in nums:
            node, value = root, 0
            for bit in range(top_bit, -1, -1):
                want = 1 - ((x >> bit) & 1)
                if want in node:
                    value |= 1 << bit
                    node = node[want]
                else:
                    node = node[1 - want]
            best = max(best, value)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.findMaximumXOR([3, 10, 5, 25, 2, 8]) == 28
    assert sol.findMaximumXOR(
        [14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70]) == 127
    print("OK")
