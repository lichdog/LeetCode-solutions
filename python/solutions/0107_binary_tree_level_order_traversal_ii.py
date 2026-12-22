"""
Return node values grouped by level, bottom level first.
Approach: queue BFS collecting levels top-down, then reverse the list of levels.
Time: O(n). Space: O(w) for the widest level.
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
    def levelOrderBottom(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        levels, q = [], deque([root])
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            levels.append(level)
        return levels[::-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.levelOrderBottom(build_tree([3, 9, 20, None, None, 15, 7])) == [[15, 7], [9, 20], [3]]
    assert sol.levelOrderBottom(build_tree([1])) == [[1]]
    assert sol.levelOrderBottom(build_tree([])) == []
    print("OK")
