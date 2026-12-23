"""
Sum of node values whose grandparent has an even value.
Approach: DFS carrying the parent and grandparent values.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def sumEvenGrandparent(self, root: Optional[TreeNode]) -> int:
        def dfs(node, parent, grand):
            if not node:
                return 0
            here = node.val if grand is not None and grand % 2 == 0 else 0
            return here + dfs(node.left, node.val, parent) + dfs(node.right, node.val, parent)
        return dfs(root, None, None)


if __name__ == "__main__":
    s = Solution()
    # [6,7,8,2,7,1,3,9,null,1,4,null,null,null,5]
    r = TreeNode(6, TreeNode(7, TreeNode(2, TreeNode(9)), TreeNode(7, TreeNode(1), TreeNode(4))),
                 TreeNode(8, TreeNode(1), TreeNode(3, None, TreeNode(5))))
    assert s.sumEvenGrandparent(r) == 18
    assert s.sumEvenGrandparent(TreeNode(1)) == 0
    print("OK")
