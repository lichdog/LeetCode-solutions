"""
Whether two binary trees match when children may be swapped at any nodes.
Approach: recurse; at each pair try straight and swapped child pairings.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def flipEquiv(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        if not root1 or not root2:
            return root1 is root2
        if root1.val != root2.val:
            return False
        return ((self.flipEquiv(root1.left, root2.left) and self.flipEquiv(root1.right, root2.right))
                or (self.flipEquiv(root1.left, root2.right) and self.flipEquiv(root1.right, root2.left)))


def build(vals):
    if not vals:
        return None
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0]


if __name__ == "__main__":
    sol = Solution()
    assert sol.flipEquiv(build([1, 2, 3, 4, 5, 6, None, None, None, 7, 8]),
                         build([1, 3, 2, None, 6, 4, 5, None, None, None, None, 8, 7])) is True
    assert sol.flipEquiv(build([]), build([])) is True
    assert sol.flipEquiv(build([]), build([1])) is False
    print("OK")
