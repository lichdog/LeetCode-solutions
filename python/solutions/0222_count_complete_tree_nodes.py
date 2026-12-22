"""
Count the nodes of a complete binary tree, faster than visiting all of
them.

Approach: If the leftmost and rightmost spine heights of a subtree match,
it is perfect and holds 2^h - 1 nodes; otherwise recurse into both
children. Only O(log n) levels do real work per branch.
Complexity: O(log^2 n) time, O(log n) recursion space.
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
    def countNodes(self, root):
        if root is None:
            return 0
        left_h = right_h = 0
        node = root
        while node:
            left_h += 1
            node = node.left
        node = root
        while node:
            right_h += 1
            node = node.right
        if left_h == right_h:
            return (1 << left_h) - 1
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)


if __name__ == "__main__":
    s = Solution()
    assert s.countNodes(build_tree([1, 2, 3, 4, 5, 6])) == 6
    assert s.countNodes(build_tree([])) == 0
    assert s.countNodes(build_tree([1])) == 1
    print("OK")
