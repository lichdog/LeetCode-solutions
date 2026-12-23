"""
Number of downward paths in a binary tree whose values sum to the target.
Approach: DFS keeping frequencies of root-to-node prefix sums; paths ending
at the current node equal the frequency of (prefix - target).
Time: O(n). Space: O(height).
"""
from collections import Counter
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        counts = Counter({0: 1})

        def dfs(node, prefix):
            if node is None:
                return 0
            prefix += node.val
            total = counts[prefix - targetSum]
            counts[prefix] += 1
            total += dfs(node.left, prefix) + dfs(node.right, prefix)
            counts[prefix] -= 1
            return total

        return dfs(root, 0)


if __name__ == "__main__":
    sol = Solution()
    tree = TreeNode(10,
                    TreeNode(5, TreeNode(3, TreeNode(3), TreeNode(-2)),
                             TreeNode(2, None, TreeNode(1))),
                    TreeNode(-3, None, TreeNode(11)))
    assert sol.pathSum(tree, 8) == 3
    assert sol.pathSum(TreeNode(1), 0) == 0
    print("OK")
