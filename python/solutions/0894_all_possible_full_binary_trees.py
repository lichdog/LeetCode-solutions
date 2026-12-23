"""
All full binary trees with n nodes (each node has 0 or 2 children).
Approach: memoised recursion splitting odd node counts between left and
right subtrees, cloning shared subtrees.
Time: exponential in n (output size). Space: O(output).
"""
from typing import List, Optional
import copy


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def allPossibleFBT(self, n: int) -> List[Optional[TreeNode]]:
        memo = {1: [TreeNode(0)]}

        def build(k):
            if k in memo:
                return memo[k]
            out = []
            for left_n in range(1, k, 2):
                for l in build(left_n):
                    for r in build(k-1-left_n):
                        out.append(TreeNode(0, copy.deepcopy(l),
                                            copy.deepcopy(r)))
            memo[k] = out
            return out
        return build(n) if n % 2 else []


if __name__ == "__main__":
    s = Solution()
    assert len(s.allPossibleFBT(7)) == 5
    assert len(s.allPossibleFBT(3)) == 1
    assert len(s.allPossibleFBT(1)) == 1
    print("OK")
