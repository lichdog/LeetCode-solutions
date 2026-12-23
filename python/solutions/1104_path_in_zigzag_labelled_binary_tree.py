"""
In a perfect binary tree labelled level by level, alternating direction
each level, return the labels on the path from the root to a given label.
Approach: find the depth, then walk upward: mirror the label within its
level to get the ordinary heap index, halve it for the parent, and mirror
back if the parent level runs right-to-left.
Time: O(log label). Space: O(log label).
"""
from typing import List


class Solution:
    def pathInZigZagTree(self, label: int) -> List[int]:
        depth = label.bit_length() - 1
        path = []
        cur = label
        for d in range(depth, -1, -1):
            path.append(cur)
            lo, hi = 1 << d, (1 << (d + 1)) - 1
            plain = lo + hi - cur if d % 2 == 1 else cur
            parent_plain = plain // 2
            if d - 1 >= 0 and (d - 1) % 2 == 1:
                plo, phi = 1 << (d - 1), (1 << d) - 1
                cur = plo + phi - parent_plain
            else:
                cur = parent_plain
        return path[::-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.pathInZigZagTree(14) == [1, 3, 4, 14]
    assert sol.pathInZigZagTree(26) == [1, 2, 6, 10, 26]
    print("OK")
