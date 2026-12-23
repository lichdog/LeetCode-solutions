"""
Lexicographically smallest leaf-to-root string, node values 0-25 mapping to a-z.
Approach: DFS building the reversed path string, compare at leaves.
Time: O(n * h). Space: O(h) besides candidate strings.
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def smallestFromLeaf(self, root: Optional[TreeNode]) -> str:
        best = [None]

        def dfs(node, suffix):
            s = chr(ord('a') + node.val) + suffix
            if node.left is None and node.right is None:
                if best[0] is None or s < best[0]:
                    best[0] = s
                return
            if node.left:
                dfs(node.left, s)
            if node.right:
                dfs(node.right, s)

        dfs(root, "")
        return best[0]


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
    assert sol.smallestFromLeaf(build([0, 1, 2, 3, 4, 3, 4])) == "dba"
    assert sol.smallestFromLeaf(build([25, 1, 3, 1, 3, 0, 2])) == "adz"
    assert sol.smallestFromLeaf(build([2, 2, 1, None, 1, 0, None, 0])) == "abc"
    print("OK")
