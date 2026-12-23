"""
Summary: Longest path between any two nodes of a binary tree, in edges.
Approach: DFS returns subtree height while updating the best left-plus-right
height sum seen at any node.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = 0

        def height(node):
            nonlocal best
            if not node:
                return 0
            left, right = height(node.left), height(node.right)
            best = max(best, left + right)
            return 1 + max(left, right)

        height(root)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.diameterOfBinaryTree(
        TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))) == 3
    assert s.diameterOfBinaryTree(TreeNode(1, TreeNode(2))) == 1
    print("OK")
