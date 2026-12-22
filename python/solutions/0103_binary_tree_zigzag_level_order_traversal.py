"""
Return node values level by level, alternating direction: first level
left-to-right, next right-to-left, and so on.

Approach: Ordinary level-order BFS collecting each level left-to-right,
then reverse every second collected level before appending it.
Complexity: O(n) time, O(w) space for the widest level.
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
    def zigzagLevelOrder(self, root):
        if root is None:
            return []
        levels, q = [], deque([root])
        left_to_right = True
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if not left_to_right:
                level.reverse()
            levels.append(level)
            left_to_right = not left_to_right
        return levels


if __name__ == "__main__":
    s = Solution()
    assert s.zigzagLevelOrder(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [20, 9], [15, 7]]
    assert s.zigzagLevelOrder(build_tree([1])) == [[1]]
    assert s.zigzagLevelOrder(build_tree([])) == []
    print("OK")
