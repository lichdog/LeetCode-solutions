"""
Split a valid parentheses string into two subsequences (label each
character 0 or 1) so both are valid and the larger of their nesting
depths is as small as possible.
Approach: label by the parity of the current nesting depth; brackets at
odd depth go to one subsequence, even depth to the other, halving depth.
Time: O(n). Space: O(n) for the answer.
"""
from typing import List


class Solution:
    def maxDepthAfterSplit(self, seq: str) -> List[int]:
        ans = []
        depth = 0
        for ch in seq:
            if ch == "(":
                ans.append(depth % 2)
                depth += 1
            else:
                depth -= 1
                ans.append(depth % 2)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxDepthAfterSplit("(()())") == [0, 1, 1, 1, 1, 0]
    seq = "()(())()"
    labels = sol.maxDepthAfterSplit(seq)
    for group in (0, 1):
        depth = 0
        for ch, lab in zip(seq, labels):
            if lab == group:
                depth += 1 if ch == "(" else -1
                assert depth >= 0
        assert depth == 0
    print("OK")
