"""
Find the BST value closest to a target (ties go to the smaller value).
Approach: walk down the search path, tracking the best value seen; the closest value must lie on that path.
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


class Solution:
    def closestValue(self, root: TreeNode, target: float) -> int:
        best = root.val
        node = root
        while node:
            if (abs(node.val - target), node.val) < (abs(best - target), best):
                best = node.val
            node = node.left if target < node.val else node.right
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.closestValue(build_tree([4, 2, 5, 1, 3]), 3.714286) == 4
    assert sol.closestValue(build_tree([1]), 4.428571) == 1
    print("OK")
