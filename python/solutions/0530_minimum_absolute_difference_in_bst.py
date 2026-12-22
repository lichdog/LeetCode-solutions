"""
Find the smallest absolute difference between any two distinct node
values in a BST.

Approach: Inorder traversal visits BST values in sorted order, so the
minimum difference must occur between consecutive visited values; track
the previous value and the best gap seen.
Complexity: O(n) time, O(h) recursion space.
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


def find_node(root, val):
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        if node.val == val:
            return node
        stack.append(node.left)
        stack.append(node.right)
    return None


class Solution:
    def getMinimumDifference(self, root):
        self.prev = None
        self.best = float("inf")

        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            if self.prev is not None:
                self.best = min(self.best, node.val - self.prev)
            self.prev = node.val
            inorder(node.right)

        inorder(root)
        return self.best


if __name__ == "__main__":
    s = Solution()
    assert s.getMinimumDifference(build_tree([4, 2, 6, 1, 3])) == 1
    assert s.getMinimumDifference(build_tree([1, 0, 48, None, None, 12, 49])) == 1
    print("OK")
