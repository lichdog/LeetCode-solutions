"""
Length of the longest downward path where each value is one more than its parent.
Approach: DFS carrying the current consecutive run length; reset it whenever the parent-child step is not +1.
Time: O(n). Space: O(h).
"""
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(vals):
    if not vals:
        return None
    root = TreeNode(vals[0])
    queue = deque([root])
    i = 1
    while queue and i < len(vals):
        node = queue.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            queue.append(node.right)
        i += 1
    return root


class Solution:
    def longestConsecutive(self, root: TreeNode) -> int:
        best = 0

        def dfs(node, parent_val, run):
            nonlocal best
            if node is None:
                return
            run = run + 1 if parent_val is not None and node.val == parent_val + 1 else 1
            best = max(best, run)
            dfs(node.left, node.val, run)
            dfs(node.right, node.val, run)

        dfs(root, None, 0)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestConsecutive(
        build_tree([1, None, 3, 2, 4, None, None, None, 5])) == 3
    assert sol.longestConsecutive(build_tree([2, None, 3, 2, None, 1])) == 2
    print("OK")
