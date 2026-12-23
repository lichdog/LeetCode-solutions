"""
Whether a binary tree is complete: levels full except possibly the last, filled left to right.
Approach: breadth-first scan; once a missing child appears, no real node may follow.
Time: O(n). Space: O(n).
"""
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isCompleteTree(self, root: Optional[TreeNode]) -> bool:
        queue = deque([root])
        gap = False
        while queue:
            node = queue.popleft()
            if node is None:
                gap = True
            elif gap:
                return False
            else:
                queue.append(node.left)
                queue.append(node.right)
        return True


def build(vals):
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0] if nodes else None


if __name__ == "__main__":
    sol = Solution()
    assert sol.isCompleteTree(build([1, 2, 3, 4, 5, 6])) is True
    assert sol.isCompleteTree(build([1, 2, 3, 4, 5, None, 7])) is False
    print("OK")
