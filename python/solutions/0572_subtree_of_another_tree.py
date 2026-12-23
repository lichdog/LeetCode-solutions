"""
Summary: Whether subRoot occurs as an exact subtree (structure and values)
somewhere in root.
Approach: At each node of root, test tree equality with subRoot recursively.
Time: O(n*m) worst case. Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSubtree(self, root: Optional[TreeNode],
                  subRoot: Optional[TreeNode]) -> bool:
        def same(a, b):
            if not a or not b:
                return a is b
            return (a.val == b.val and same(a.left, b.left)
                    and same(a.right, b.right))

        if not root:
            return False
        return (same(root, subRoot) or self.isSubtree(root.left, subRoot)
                or self.isSubtree(root.right, subRoot))


if __name__ == "__main__":
    s = Solution()
    root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
    sub = TreeNode(4, TreeNode(1), TreeNode(2))
    assert s.isSubtree(root, sub) is True
    root2 = TreeNode(3, TreeNode(4, TreeNode(1),
                                   TreeNode(2, TreeNode(0))), TreeNode(5))
    assert s.isSubtree(root2, sub) is False
    print("OK")
