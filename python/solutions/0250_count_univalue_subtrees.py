"""
Count subtrees in which every node holds the same value.
Approach: post-order traversal returning whether the subtree is
univalue, incrementing the count when it is.
Time: O(n). Space: O(h) recursion.
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countUnivalSubtrees(self, root: Optional[TreeNode]) -> int:
        count = 0

        def is_unival(node):
            nonlocal count
            if node is None:
                return True
            left_ok = is_unival(node.left)
            right_ok = is_unival(node.right)
            if not (left_ok and right_ok):
                return False
            if node.left is not None and node.left.val != node.val:
                return False
            if node.right is not None and node.right.val != node.val:
                return False
            count += 1
            return True

        is_unival(root)
        return count


if __name__ == "__main__":
    sol = Solution()
    # [5,1,5,5,5,null,5]
    root = TreeNode(5, TreeNode(1, TreeNode(5), TreeNode(5)),
                    TreeNode(5, None, TreeNode(5)))
    assert sol.countUnivalSubtrees(root) == 4
    assert sol.countUnivalSubtrees(None) == 0
    # [5,5,5,5,5,null,5]
    root = TreeNode(5, TreeNode(5, TreeNode(5), TreeNode(5)),
                    TreeNode(5, None, TreeNode(5)))
    assert sol.countUnivalSubtrees(root) == 6
    print("OK")
