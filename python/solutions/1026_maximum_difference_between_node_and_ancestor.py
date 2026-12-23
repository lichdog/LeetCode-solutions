"""
Largest absolute difference between a node and any of its ancestors.
Approach: DFS carrying the min and max values seen on the path.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxAncestorDiff(self, root: Optional[TreeNode]) -> int:
        def dfs(node, lo, hi):
            if node is None:
                return hi - lo
            lo = min(lo, node.val)
            hi = max(hi, node.val)
            return max(dfs(node.left, lo, hi), dfs(node.right, lo, hi))

        return dfs(root, root.val, root.val)


def build(vals):
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0] if nodes else None


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxAncestorDiff(build([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13])) == 7
    assert sol.maxAncestorDiff(build([1, None, 2, None, 0, 3])) == 3
    print("OK")
