"""
Summary: Postorder traversal (children left to right, then node) of an
N-ary tree.
Approach: Collect root-right-to-left preorder with a stack, then reverse.
Time: O(n). Space: O(n).
"""
from typing import List, Optional


class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children if children is not None else []


class Solution:
    def postorder(self, root: Optional[Node]) -> List[int]:
        if not root:
            return []
        ans, stack = [], [root]
        while stack:
            node = stack.pop()
            ans.append(node.val)
            stack.extend(node.children)
        return ans[::-1]


if __name__ == "__main__":
    s = Solution()
    tree = Node(1, [Node(3, [Node(5), Node(6)]), Node(2), Node(4)])
    assert s.postorder(tree) == [5, 6, 3, 2, 4, 1]
    tree2 = Node(1, [Node(2), Node(3, [Node(6), Node(7, [Node(11, [Node(14)])])]),
                     Node(4, [Node(8, [Node(12)])]),
                     Node(5, [Node(9, [Node(13)]), Node(10)])])
    assert s.postorder(tree2) == [2, 6, 14, 11, 7, 3, 12, 8, 4, 13, 9, 10, 5, 1]
    print("OK")
