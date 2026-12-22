"""
Find the number of nodes on the shortest root-to-leaf path.
Approach: level-order BFS, returning the depth of the first leaf reached.
Time: O(n). Space: O(w) for the widest level.
"""
from collections import deque
from typing import Optional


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
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        q = deque([root])
        depth = 0
        while q:
            depth += 1
            for _ in range(len(q)):
                node = q.popleft()
                if node.left is None and node.right is None:
                    return depth
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return depth


if __name__ == "__main__":
    sol = Solution()
    assert sol.minDepth(build_tree([3, 9, 20, None, None, 15, 7])) == 2
    assert sol.minDepth(build_tree([2, None, 3, None, 4, None, 5, None, 6])) == 5
    print("OK")
