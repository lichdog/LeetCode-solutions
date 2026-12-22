"""
Each root-to-leaf path spells a decimal number (digits 0-9); return the
sum over all such paths.

Approach: Depth-first walk carrying the prefix value; extending a path
multiplies it by ten and adds the node digit, and leaves contribute their
completed number.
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
    def sumNumbers(self, root):
        def dfs(node, prefix):
            if node is None:
                return 0
            prefix = prefix * 10 + node.val
            if node.left is None and node.right is None:
                return prefix
            return dfs(node.left, prefix) + dfs(node.right, prefix)

        return dfs(root, 0)


if __name__ == "__main__":
    s = Solution()
    assert s.sumNumbers(build_tree([1, 2, 3])) == 25
    assert s.sumNumbers(build_tree([4, 9, 0, 5, 1])) == 1026
    print("OK")
