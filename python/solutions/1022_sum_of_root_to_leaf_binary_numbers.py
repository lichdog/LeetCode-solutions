"""
Sum of binary numbers formed by root-to-leaf paths.
Approach: DFS carrying the accumulated value.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sumRootToLeaf(self, root: Optional[TreeNode]) -> int:
        def dfs(node, value):
            if node is None:
                return 0
            value = value * 2 + node.val
            if node.left is None and node.right is None:
                return value
            return dfs(node.left, value) + dfs(node.right, value)

        return dfs(root, 0)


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
    assert sol.sumRootToLeaf(build([1, 0, 1, 0, 1, 0, 1])) == 22
    assert sol.sumRootToLeaf(build([0])) == 0
    print("OK")
