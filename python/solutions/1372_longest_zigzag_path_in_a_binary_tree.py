"""
Longest downward path that alternates left/right turns (counted in edges).
Approach: DFS carrying the current zigzag length and last direction.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def longestZigZag(self, root: Optional[TreeNode]) -> int:
        best = 0
        def dfs(node, went_left, length):
            nonlocal best
            if not node:
                return
            best = max(best, length)
            dfs(node.left, True, length + 1 if not went_left else 1)
            dfs(node.right, False, length + 1 if went_left else 1)
        dfs(root, True, 0)
        dfs(root, False, 0)
        return best


def _build(vals):
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node is not None:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0]


if __name__ == "__main__":
    s = Solution()
    assert s.longestZigZag(_build([1, None, 1, 1, 1, None, None, 1, 1, None, 1, None, None, None, 1])) == 3
    assert s.longestZigZag(_build([1, 1, 1, None, 1, None, None, 1, 1, None, 1])) == 4
    assert s.longestZigZag(TreeNode(1)) == 0
    print("OK")
