"""
Root-to-leaf paths whose values can be rearranged into a palindrome
(at most one value with odd count; values are digits 1-9).
Approach: DFS with a bitmask of parities along the path.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def pseudoPalindromicPaths(self, root: Optional[TreeNode]) -> int:
        def dfs(node, mask):
            if not node:
                return 0
            mask ^= 1 << node.val
            if not node.left and not node.right:
                return 1 if mask & (mask - 1) == 0 else 0
            return dfs(node.left, mask) + dfs(node.right, mask)
        return dfs(root, 0)


if __name__ == "__main__":
    s = Solution()
    r = TreeNode(2, TreeNode(3, TreeNode(3), TreeNode(1)), TreeNode(1, None, TreeNode(1)))
    assert s.pseudoPalindromicPaths(r) == 2
    r = TreeNode(2, TreeNode(1, TreeNode(1), TreeNode(3, None, TreeNode(1))), TreeNode(1))
    assert s.pseudoPalindromicPaths(r) == 1
    assert s.pseudoPalindromicPaths(TreeNode(9)) == 1
    print("OK")
