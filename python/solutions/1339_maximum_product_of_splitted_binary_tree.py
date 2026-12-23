"""
Cut one edge of a binary tree to maximise the product of the two subtree
sums, modulo 1e9+7.
Approach: total sum first; each subtree sum s gives product s * (total - s).
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def maxProduct(self, root: Optional[TreeNode]) -> int:
        def total(node):
            return node.val + total(node.left) + total(node.right) if node else 0
        whole = total(root)
        best = 0
        def dfs(node):
            nonlocal best
            if not node:
                return 0
            s = node.val + dfs(node.left) + dfs(node.right)
            best = max(best, s * (whole - s))
            return s
        dfs(root)
        return best % (10 ** 9 + 7)


if __name__ == "__main__":
    s = Solution()
    assert s.maxProduct(TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6)))) == 110
    assert s.maxProduct(TreeNode(1, None, TreeNode(2, TreeNode(3), TreeNode(4, TreeNode(5), TreeNode(6))))) == 90
    print("OK")
