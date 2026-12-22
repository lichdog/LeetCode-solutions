"""
Flatten the tree in place into a right-leaning chain that follows preorder,
with every left pointer set to None.

Approach: Visit nodes in reverse preorder (right, left, root). Each visited
node's right is pointed at the previously visited node, which is exactly
the next node in preorder; left is cleared.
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
    def flatten(self, root):
        self.prev = None

        def walk(node):
            if node is None:
                return
            walk(node.right)
            walk(node.left)
            node.right = self.prev
            node.left = None
            self.prev = node

        walk(root)


def chain_vals(root):
    out = []
    while root:
        assert root.left is None
        out.append(root.val)
        root = root.right
    return out


if __name__ == "__main__":
    s = Solution()
    root = build_tree([1, 2, 5, 3, 4, None, 6])
    s.flatten(root)
    assert chain_vals(root) == [1, 2, 3, 4, 5, 6]
    empty = build_tree([])
    s.flatten(empty)
    assert empty is None
    single = build_tree([0])
    s.flatten(single)
    assert chain_vals(single) == [0]
    print("OK")
