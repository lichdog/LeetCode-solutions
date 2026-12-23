"""
Are the left-to-right leaf sequences of two trees identical?
Approach: collect leaves of each tree by DFS and compare.
Time: O(n). Space: O(n).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def leafSimilar(self, root1: Optional[TreeNode],
                    root2: Optional[TreeNode]) -> bool:
        def leaves(u):
            if u is None:
                return []
            if u.left is None and u.right is None:
                return [u.val]
            return leaves(u.left) + leaves(u.right)
        return leaves(root1) == leaves(root2)


if __name__ == "__main__":
    s = Solution()
    t1 = TreeNode(3, TreeNode(5, TreeNode(6),
                              TreeNode(2, TreeNode(7), TreeNode(4))),
                  TreeNode(1, TreeNode(9), TreeNode(8)))
    t2 = TreeNode(3, TreeNode(5, TreeNode(6),
                              TreeNode(7)),
                  TreeNode(1, TreeNode(4),
                           TreeNode(2, TreeNode(9), TreeNode(8))))
    assert s.leafSimilar(t1, t2) is True
    assert s.leafSimilar(TreeNode(1, TreeNode(2), TreeNode(3)),
                         TreeNode(1, TreeNode(3), TreeNode(2))) is False
    print("OK")
