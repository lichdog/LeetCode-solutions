"""
Return the smallest level (root is level 1) whose node values sum to the
maximum over all levels.
Approach: breadth-first traversal level by level, tracking the best sum
seen and the first level achieving it.
Time: O(n). Space: O(width).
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
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        q = deque([root])
        level = 0
        best_level = 1
        best_sum = None
        while q:
            level += 1
            level_sum = 0
            for _ in range(len(q)):
                node = q.popleft()
                level_sum += node.val
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if best_sum is None or level_sum > best_sum:
                best_sum = level_sum
                best_level = level
        return best_level


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxLevelSum(build_tree([1, 7, 0, 7, -8, None, None])) == 2
    assert sol.maxLevelSum(build_tree(
        [989, None, 10250, 98693, -89388, None, None, None, -32127])) == 2
    print("OK")
