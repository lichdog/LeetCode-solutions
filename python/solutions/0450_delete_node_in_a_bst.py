"""
Delete a key from a binary search tree, keeping it a valid BST.
Approach: recurse to the node; with two children, copy up the inorder
successor's value and delete that successor instead.
Time: O(height). Space: O(height).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return None
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            successor = root.right
            while successor.left:
                successor = successor.left
            root.val = successor.val
            root.right = self.deleteNode(root.right, successor.val)
        return root


def _inorder(node):
    return _inorder(node.left) + [node.val] + _inorder(node.right) if node else []


def _sample():
    return TreeNode(5, TreeNode(3, TreeNode(2), TreeNode(4)),
                    TreeNode(6, None, TreeNode(7)))


if __name__ == "__main__":
    sol = Solution()
    assert _inorder(sol.deleteNode(_sample(), 3)) == [2, 4, 5, 6, 7]
    assert _inorder(sol.deleteNode(_sample(), 0)) == [2, 3, 4, 5, 6, 7]
    assert sol.deleteNode(None, 0) is None
    print("OK")
