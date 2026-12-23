"""
Summary: Sum over all nodes of the absolute difference between left and right
subtree sums.
Approach: Post-order DFS returns subtree sum and accumulates each tilt.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def findTilt(self, root: Optional[TreeNode]) -> int:
        total = 0

        def dfs(node):
            nonlocal total
            if not node:
                return 0
            left, right = dfs(node.left), dfs(node.right)
            total += abs(left - right)
            return node.val + left + right

        dfs(root)
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.findTilt(TreeNode(1, TreeNode(2), TreeNode(3))) == 1
    tree = TreeNode(4, TreeNode(2, TreeNode(3), TreeNode(5)),
                    TreeNode(9, None, TreeNode(7)))
    assert s.findTilt(tree) == 15
    tree2 = TreeNode(21, TreeNode(7, TreeNode(1, TreeNode(3), TreeNode(3)),
                                  TreeNode(1)),
                     TreeNode(14, TreeNode(2), TreeNode(2)))
    assert s.findTilt(tree2) == 9
    print("OK")
