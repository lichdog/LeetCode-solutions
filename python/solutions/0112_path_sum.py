"""
Decide whether some root-to-leaf path sums to targetSum.

Approach: Carry the remaining sum down the recursion; at a leaf the path
works exactly when the leaf value equals what remains.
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
    def hasPathSum(self, root, targetSum):
        if root is None:
            return False
        if root.left is None and root.right is None:
            return root.val == targetSum
        rest = targetSum - root.val
        return (self.hasPathSum(root.left, rest)
                or self.hasPathSum(root.right, rest))


if __name__ == "__main__":
    s = Solution()
    tree = build_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
    assert s.hasPathSum(tree, 22) is True
    assert s.hasPathSum(build_tree([1, 2, 3]), 5) is False
    assert s.hasPathSum(build_tree([]), 0) is False
    print("OK")
