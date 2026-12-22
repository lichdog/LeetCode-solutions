"""
Find the inorder successor of a node in a BST, or None if there is none.
Approach: walk from the root; whenever we go left, that node is a candidate successor, and going right discards smaller values.
Time: O(h). Space: O(1).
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
    queue = deque([root])
    i = 1
    while queue and i < len(vals):
        node = queue.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            queue.append(node.right)
        i += 1
    return root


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
    def inorderSuccessor(self, root: TreeNode, p: TreeNode) -> TreeNode:
        successor = None
        node = root
        while node:
            if p.val < node.val:
                successor = node
                node = node.left
            else:
                node = node.right
        return successor


if __name__ == "__main__":
    sol = Solution()
    root = build_tree([2, 1, 3])
    assert sol.inorderSuccessor(root, find_node(root, 1)).val == 2
    root = build_tree([5, 3, 6, 2, 4, None, None, 1])
    assert sol.inorderSuccessor(root, find_node(root, 6)) is None
    print("OK")
