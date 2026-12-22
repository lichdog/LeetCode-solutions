"""
Check whether every node's subtree heights differ by at most one.
Approach: post-order height computation that returns -1 as soon as an imbalance is found.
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


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def height(node):
            if node is None:
                return 0
            left = height(node.left)
            if left == -1:
                return -1
            right = height(node.right)
            if right == -1 or abs(left - right) > 1:
                return -1
            return 1 + max(left, right)

        return height(root) != -1


if __name__ == "__main__":
    sol = Solution()
    assert sol.isBalanced(build_tree([3, 9, 20, None, None, 15, 7])) is True
    assert sol.isBalanced(build_tree([1, 2, 2, 3, 3, None, None, 4, 4])) is False
    assert sol.isBalanced(build_tree([])) is True
    print("OK")
