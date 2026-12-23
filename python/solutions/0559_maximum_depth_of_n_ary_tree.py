"""
Summary: Maximum depth of an N-ary tree (empty tree has depth 0).
Approach: Depth-first search: one plus the deepest child depth.
Time: O(n). Space: O(h).
"""
from typing import Optional


class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children if children is not None else []


class Solution:
    def maxDepth(self, root: Optional[Node]) -> int:
        if not root:
            return 0
        return 1 + max((self.maxDepth(c) for c in root.children), default=0)


if __name__ == "__main__":
    s = Solution()
    tree = Node(1, [Node(3, [Node(5), Node(6)]), Node(2), Node(4)])
    assert s.maxDepth(tree) == 3
    tree2 = Node(1, [Node(2), Node(3, [Node(6), Node(7, [Node(11, [Node(14)])])]),
                     Node(4, [Node(8, [Node(12)])]),
                     Node(5, [Node(9, [Node(13)]), Node(10)])])
    assert s.maxDepth(tree2) == 5
    print("OK")
