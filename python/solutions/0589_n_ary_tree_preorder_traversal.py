"""
Summary: Preorder traversal (node before children, left to right) of an
N-ary tree.
Approach: Iterative stack pushing children in reverse order.
Time: O(n). Space: O(n).
"""
from typing import List, Optional


class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children if children is not None else []


class Solution:
    def preorder(self, root: Optional[Node]) -> List[int]:
        if not root:
            return []
        ans, stack = [], [root]
        while stack:
            node = stack.pop()
            ans.append(node.val)
            stack.extend(reversed(node.children))
        return ans


if __name__ == "__main__":
    s = Solution()
    tree = Node(1, [Node(3, [Node(5), Node(6)]), Node(2), Node(4)])
    assert s.preorder(tree) == [1, 3, 5, 6, 2, 4]
    tree2 = Node(1, [Node(2), Node(3, [Node(6), Node(7, [Node(11, [Node(14)])])]),
                     Node(4, [Node(8, [Node(12)])]),
                     Node(5, [Node(9, [Node(13)]), Node(10)])])
    assert s.preorder(tree2) == [1, 2, 3, 6, 7, 11, 14, 4, 8, 12, 5, 9, 13, 10]
    print("OK")
