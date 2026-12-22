"""
Restore a BST in which exactly two node values were swapped, without changing its shape.
Approach: inorder scan finds the two out-of-order values; swap them back.
Time: O(n). Space: O(h) for the recursion stack.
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


def tree_vals(root):
    if not root:
        return []
    out, q = [], deque([root])
    while q:
        node = q.popleft()
        if node is None:
            out.append(None)
        else:
            out.append(node.val)
            q.append(node.left)
            q.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        first = second = prev = None

        def inorder(node):
            nonlocal first, second, prev
            if node is None:
                return
            inorder(node.left)
            if prev is not None and prev.val > node.val:
                if first is None:
                    first = prev
                second = node
            prev = node
            inorder(node.right)

        inorder(root)
        first.val, second.val = second.val, first.val


if __name__ == "__main__":
    sol = Solution()
    root = build_tree([1, 3, None, None, 2])
    sol.recoverTree(root)
    assert tree_vals(root) == [3, 1, None, None, 2]
    root = build_tree([3, 1, 4, None, None, 2])
    sol.recoverTree(root)
    assert tree_vals(root) == [2, 1, 4, None, None, 3]
    print("OK")
