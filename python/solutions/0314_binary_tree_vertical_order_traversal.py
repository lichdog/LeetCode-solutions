"""
Group node values by vertical column, leftmost column first, top to bottom within each.
Approach: BFS tagging each node with its column offset; BFS order gives top-to-bottom within a column.
Time: O(n). Space: O(n).
"""
from collections import defaultdict, deque
from typing import List, Optional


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
    def verticalOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        columns = defaultdict(list)
        queue = deque([(root, 0)])
        while queue:
            node, col = queue.popleft()
            columns[col].append(node.val)
            if node.left:
                queue.append((node.left, col - 1))
            if node.right:
                queue.append((node.right, col + 1))
        return [columns[col] for col in sorted(columns)]


if __name__ == "__main__":
    sol = Solution()
    assert sol.verticalOrder(build_tree([3, 9, 20, None, None, 15, 7])) == \
        [[9], [3, 15], [20], [7]]
    assert sol.verticalOrder(build_tree([3, 9, 8, 4, 0, 1, 7])) == \
        [[4], [9], [3, 0, 1], [8], [7]]
    assert sol.verticalOrder(build_tree(
        [3, 9, 8, 4, 0, 1, 7, None, None, None, 2, 5])) == \
        [[4], [9, 5], [3, 0, 1], [8, 2], [7]]
    print("OK")
