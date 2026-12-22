"""
Decide whether the tree is a valid BST: every node's value must lie
strictly between all ancestors it is in the right/left subtree of.

Approach: Recurse with an open interval (low, high) that tightens at each
node; a value outside its interval, or a failing subtree, invalidates it.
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
    def isValidBST(self, root):
        def check(node, low, high):
            if node is None:
                return True
            if not low < node.val < high:
                return False
            return (check(node.left, low, node.val)
                    and check(node.right, node.val, high))

        return check(root, float("-inf"), float("inf"))


if __name__ == "__main__":
    s = Solution()
    assert s.isValidBST(build_tree([2, 1, 3])) is True
    assert s.isValidBST(build_tree([5, 1, 4, None, None, 3, 6])) is False
    print("OK")
