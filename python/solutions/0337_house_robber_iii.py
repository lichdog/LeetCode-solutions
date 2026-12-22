"""
Most money robbable from a binary tree without robbing parent and child.
Approach: post-order DP returning, per node, the best total when the node is robbed and when it is skipped.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if node is None:
                return 0, 0
            left_rob, left_skip = dfs(node.left)
            right_rob, right_skip = dfs(node.right)
            rob = node.val + left_skip + right_skip
            skip = max(left_rob, left_skip) + max(right_rob, right_skip)
            return rob, skip

        return max(dfs(root))


if __name__ == "__main__":
    sol = Solution()
    # [3,2,3,null,3,null,1]
    tree1 = TreeNode(3, TreeNode(2, None, TreeNode(3)),
                     TreeNode(3, None, TreeNode(1)))
    assert sol.rob(tree1) == 7
    # [3,4,5,1,3,null,1]
    tree2 = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(3)),
                     TreeNode(5, None, TreeNode(1)))
    assert sol.rob(tree2) == 9
    print("OK")
