"""
Whether nodes x and y sit at the same depth with different parents.
Approach: DFS recording depth and parent of each target.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isCousins(self, root: Optional[TreeNode], x: int, y: int) -> bool:
        found = {}

        def dfs(node, parent, depth):
            if node is None:
                return
            if node.val in (x, y):
                found[node.val] = (depth, parent)
            dfs(node.left, node, depth + 1)
            dfs(node.right, node, depth + 1)

        dfs(root, None, 0)
        return found[x][0] == found[y][0] and found[x][1] is not found[y][1]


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
    assert sol.isCousins(build([1, 2, 3, 4]), 4, 3) is False
    assert sol.isCousins(build([1, 2, 3, None, 4, None, 5]), 5, 4) is True
    assert sol.isCousins(build([1, 2, 3, None, 4]), 2, 3) is False
    print("OK")
