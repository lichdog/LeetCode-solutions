"""
Values of a binary tree in postorder (left, right, node).
Approach: stack of (node, expanded) pairs; an unexpanded node pushes
its expanded self, then its children, so it is emitted last.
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
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        out = []
        stack = [(root, False)] if root else []
        while stack:
            node, expanded = stack.pop()
            if expanded:
                out.append(node.val)
            else:
                stack.append((node, True))
                if node.right:
                    stack.append((node.right, False))
                if node.left:
                    stack.append((node.left, False))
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
    assert sol.postorderTraversal(_build([1, None, 2, 3])) == [3, 2, 1]
    assert sol.postorderTraversal(_build([])) == []
    assert sol.postorderTraversal(_build([1])) == [1]
    print("OK")
