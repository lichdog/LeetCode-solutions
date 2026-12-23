"""
Replace each BST node's value with the sum of all values >= it.
Approach: reverse inorder traversal accumulating a running sum.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def bstToGst(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        self.total = 0

        def dfs(node):
            if node is None:
                return
            dfs(node.right)
            self.total += node.val
            node.val = self.total
            dfs(node.left)

        dfs(root)
        return root


def build(vals):
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0] if nodes else None


def dump(root):
    out, queue = [], [root]
    while queue:
        node = queue.pop(0)
        out.append(node.val if node else None)
        if node:
            queue.extend([node.left, node.right])
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    sol = Solution()
    assert dump(sol.bstToGst(build([4, 1, 6, 0, 2, 5, 7, None, None, None, 3, None, None, None, 8]))) == [30, 36, 21, 36, 35, 26, 15, None, None, None, 33, None, None, None, 8]
    assert dump(sol.bstToGst(build([0, None, 1]))) == [1, None, 1]
    print("OK")
