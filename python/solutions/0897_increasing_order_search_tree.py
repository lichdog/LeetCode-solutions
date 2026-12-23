"""
Rearrange a BST into a right-leaning chain in inorder.
Approach: inorder traversal relinking nodes, clearing left children.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def increasingBST(self, root: TreeNode) -> TreeNode:
        dummy = TreeNode(0)
        tail = dummy

        def inorder(u):
            nonlocal tail
            if u is None:
                return
            inorder(u.left)
            u.left = None
            tail.right = u
            tail = u
            inorder(u.right)
        inorder(root)
        return dummy.right


if __name__ == "__main__":
    s = Solution()
    root = TreeNode(5,
                    TreeNode(3, TreeNode(2, TreeNode(1)), TreeNode(4)),
                    TreeNode(6, None, TreeNode(8, TreeNode(7), TreeNode(9))))
    out, vals = s.increasingBST(root), []
    while out:
        assert out.left is None
        vals.append(out.val); out = out.right
    assert vals == [1,2,3,4,5,6,7,8,9]
    print("OK")
