"""
Rebuild a BST into a height-balanced BST with the same values.
Approach: inorder list (sorted), then recursively take the median as root.
Time: O(n). Space: O(n).
"""
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def balanceBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        vals = []
        def inorder(node):
            if node:
                inorder(node.left); vals.append(node.val); inorder(node.right)
        inorder(root)
        def build(lo, hi):
            if lo > hi:
                return None
            mid = (lo + hi) // 2
            return TreeNode(vals[mid], build(lo, mid - 1), build(mid + 1, hi))
        return build(0, len(vals) - 1)


def _height(node):
    return 0 if not node else 1 + max(_height(node.left), _height(node.right))


def _inorder(node, acc):
    if node:
        _inorder(node.left, acc); acc.append(node.val); _inorder(node.right, acc)
    return acc


if __name__ == "__main__":
    s = Solution()
    r = TreeNode(1, None, TreeNode(2, None, TreeNode(3, None, TreeNode(4))))
    out = s.balanceBST(r)
    assert _inorder(out, []) == [1, 2, 3, 4] and _height(out) == 3
    assert _inorder(s.balanceBST(TreeNode(2, TreeNode(1), TreeNode(3))), []) == [1, 2, 3]
    print("OK")
