"""
Fewest cameras so every node is watched by itself, its parent, or a child.
Approach: greedy post-order states: needs cover, has camera, already covered.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def minCameraCover(self, root: Optional[TreeNode]) -> int:
        self.cameras = 0

        def dfs(node):
            # 0 = needs parent camera, 1 = has camera, 2 = covered
            if node is None:
                return 2
            left, right = dfs(node.left), dfs(node.right)
            if left == 0 or right == 0:
                self.cameras += 1
                return 1
            if left == 1 or right == 1:
                return 2
            return 0

        if dfs(root) == 0:
            self.cameras += 1
        return self.cameras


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
    assert sol.minCameraCover(build([0, 0, None, 0, 0])) == 1
    assert sol.minCameraCover(build([0, 0, None, 0, None, 0, None, None, 0])) == 2
    print("OK")
