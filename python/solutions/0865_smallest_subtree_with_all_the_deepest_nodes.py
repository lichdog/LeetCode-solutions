"""
Smallest subtree containing all deepest nodes.
Approach: DFS returning (depth, node); when both sides tie in depth the
current node is the answer for that subtree.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def subtreeWithAllDeepest(self, root: Optional[TreeNode]
                              ) -> Optional[TreeNode]:
        def dfs(u):
            if u is None:
                return 0, None
            dl, nl = dfs(u.left)
            dr, nr = dfs(u.right)
            if dl == dr:
                return dl+1, u
            return (dl+1, nl) if dl > dr else (dr+1, nr)
        return dfs(root)[1]


if __name__ == "__main__":
    s = Solution()
    n2 = TreeNode(2, TreeNode(7), TreeNode(4))
    root = TreeNode(3, TreeNode(5, TreeNode(6), n2),
                    TreeNode(1, TreeNode(0), TreeNode(8)))
    assert s.subtreeWithAllDeepest(root).val == 2
    assert s.subtreeWithAllDeepest(TreeNode(1)).val == 1
    print("OK")
