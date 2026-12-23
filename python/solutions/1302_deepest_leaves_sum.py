"""
Sum of values of the leaves at the greatest depth in a binary tree.
Approach: DFS tracking depth; reset the sum when a deeper leaf is found.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def deepestLeavesSum(self, root: Optional[TreeNode]) -> int:
        best = [-1, 0]
        def dfs(node, depth):
            if not node:
                return
            if not node.left and not node.right:
                if depth > best[0]:
                    best[0], best[1] = depth, node.val
                elif depth == best[0]:
                    best[1] += node.val
                return
            dfs(node.left, depth + 1)
            dfs(node.right, depth + 1)
        dfs(root, 0)
        return best[1]


if __name__ == "__main__":
    s = Solution()
    # [1,2,3,4,5,null,6,7,null,null,null,null,8]
    r = TreeNode(1, TreeNode(2, TreeNode(4, TreeNode(7)), TreeNode(5)),
                 TreeNode(3, None, TreeNode(6, None, TreeNode(8))))
    assert s.deepestLeavesSum(r) == 15
    # [6,7,8,2,7,1,3,9,null,1,4,null,null,null,5]
    r = TreeNode(6, TreeNode(7, TreeNode(2, TreeNode(9)), TreeNode(7, TreeNode(1), TreeNode(4))),
                 TreeNode(8, TreeNode(1), TreeNode(3, None, TreeNode(5))))
    assert s.deepestLeavesSum(r) == 19
    print("OK")
