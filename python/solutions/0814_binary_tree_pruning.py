"""
Remove every subtree that contains no 1.
Approach: post-order; drop a 0 node whose pruned children are both gone.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def pruneTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None
        root.left = self.pruneTree(root.left)
        root.right = self.pruneTree(root.right)
        if root.val == 0 and root.left is None and root.right is None:
            return None
        return root


if __name__ == "__main__":
    s = Solution()
    root = TreeNode(1, None, TreeNode(0, TreeNode(0), TreeNode(1)))
    out = s.pruneTree(root)
    assert out.val == 1 and out.left is None
    assert out.right.val == 0 and out.right.left is None
    assert out.right.right.val == 1
    assert s.pruneTree(TreeNode(0)) is None
    print("OK")
