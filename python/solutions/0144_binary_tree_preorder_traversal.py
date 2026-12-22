"""
Values of a binary tree in preorder (node, left, right).
Approach: explicit stack, pushing right before left so left is
visited first.
Time: O(n). Space: O(n).
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        out = []
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            out.append(node.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return out


def _build(vals):
    if not vals:
        return None
    root = TreeNode(vals[0])
    q = deque([root])
    i = 1
    while q and i < len(vals):
        node = q.popleft()
        for attr in ("left", "right"):
            if i < len(vals) and vals[i] is not None:
                child = TreeNode(vals[i])
                setattr(node, attr, child)
                q.append(child)
            i += 1
    return root


if __name__ == "__main__":
    sol = Solution()
    assert sol.preorderTraversal(_build([1, None, 2, 3])) == [1, 2, 3]
    assert sol.preorderTraversal(_build([])) == []
    assert sol.preorderTraversal(_build([1])) == [1]
    assert sol.preorderTraversal(_build([1, 2])) == [1, 2]
    assert sol.preorderTraversal(_build([1, None, 2])) == [1, 2]
    print("OK")
