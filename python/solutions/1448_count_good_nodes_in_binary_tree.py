"""
Count nodes whose value is at least every ancestor's value.
Approach: DFS carrying the maximum value seen on the path.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, path_max):
            if not node:
                return 0
            here = node.val >= path_max
            new_max = max(path_max, node.val)
            return here + dfs(node.left, new_max) + dfs(node.right, new_max)
        return dfs(root, root.val)


if __name__ == "__main__":
    s = Solution()
    r = TreeNode(3, TreeNode(1, TreeNode(3)), TreeNode(4, TreeNode(1), TreeNode(5)))
    assert s.goodNodes(r) == 4
    r = TreeNode(3, TreeNode(3, TreeNode(4), TreeNode(2)))
    assert s.goodNodes(r) == 3
    assert s.goodNodes(TreeNode(1)) == 1
    print("OK")
