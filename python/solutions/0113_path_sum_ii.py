"""
List every root-to-leaf path whose values add up to the target sum.
Approach: DFS carrying the running path and remaining sum, recording at matching leaves.
Time: O(n^2) worst case for copying paths. Space: O(h) besides output.
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(vals):
    if not vals:
        return None
    root = TreeNode(vals[0])
    q = deque([root])
    i = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            q.append(node.right)
        i += 1
    return root


class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        res, path = [], []

        def dfs(node, remaining):
            if node is None:
                return
            path.append(node.val)
            remaining -= node.val
            if node.left is None and node.right is None and remaining == 0:
                res.append(path[:])
            dfs(node.left, remaining)
            dfs(node.right, remaining)
            path.pop()

        dfs(root, targetSum)
        return res


if __name__ == "__main__":
    sol = Solution()
    norm = lambda xs: sorted(xs)
    tree = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1])
    assert norm(sol.pathSum(tree, 22)) == norm([[5, 4, 11, 2], [5, 8, 4, 5]])
    assert sol.pathSum(build_tree([1, 2, 3]), 5) == []
    assert sol.pathSum(build_tree([1, 2]), 0) == []
    print("OK")
