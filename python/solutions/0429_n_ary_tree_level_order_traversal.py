"""
Values of an N-ary tree grouped by depth, top level first.
Approach: breadth-first traversal, draining one whole level per round.
Time: O(n). Space: O(n).
"""
from collections import deque
from typing import List, Optional


class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children or []


class Solution:
    def levelOrder(self, root: Optional[Node]) -> List[List[int]]:
        if root is None:
            return []
        out = []
        queue = deque([root])
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                queue.extend(node.children)
            out.append(level)
        return out


if __name__ == "__main__":
    sol = Solution()
    tree = Node(1, [Node(3, [Node(5), Node(6)]), Node(2), Node(4)])
    assert sol.levelOrder(tree) == [[1], [3, 2, 4], [5, 6]]
    assert sol.levelOrder(None) == []
    print("OK")
