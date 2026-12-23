"""
Sum of the values of all left leaves of a binary tree.
Approach: depth-first walk carrying whether the current node is a left child;
add it when it is also a leaf.
Time: O(n). Space: O(height).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sumOfLeftLeaves(self, root: Optional[TreeNode]) -> int:
        total = 0
        stack = [(root, False)]
        while stack:
            node, is_left = stack.pop()
            if node is None:
                continue
            if is_left and node.left is None and node.right is None:
                total += node.val
            stack.append((node.left, True))
            stack.append((node.right, False))
        return total


if __name__ == "__main__":
    sol = Solution()
    tree = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert sol.sumOfLeftLeaves(tree) == 24
    assert sol.sumOfLeftLeaves(TreeNode(1)) == 0
    print("OK")
