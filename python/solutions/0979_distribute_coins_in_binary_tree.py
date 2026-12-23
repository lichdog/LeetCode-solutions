"""
Minimum moves of coins along edges so each node holds exactly one coin (total coins equals node count).
Approach: post-order balance per subtree; each edge carries the absolute surplus across it.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def distributeCoins(self, root: Optional[TreeNode]) -> int:
        self.moves = 0

        def dfs(node):
            if node is None:
                return 0
            balance = node.val - 1 + dfs(node.left) + dfs(node.right)
            self.moves += abs(balance)
            return balance

        dfs(root)
        return self.moves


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
    assert sol.distributeCoins(build([3, 0, 0])) == 2
    assert sol.distributeCoins(build([0, 3, 0])) == 3
    print("OK")
