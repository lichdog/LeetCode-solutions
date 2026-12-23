"""
Rebuild the BST whose preorder traversal is given (distinct values).
Approach: recursive bounds; consume values while they fall inside the allowed range.
Time: O(n). Space: O(h).
"""
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def bstFromPreorder(self, preorder: List[int]) -> Optional[TreeNode]:
        self.i = 0

        def build(lo, hi):
            if self.i == len(preorder) or not lo < preorder[self.i] < hi:
                return None
            node = TreeNode(preorder[self.i])
            self.i += 1
            node.left = build(lo, node.val)
            node.right = build(node.val, hi)
            return node

        return build(float('-inf'), float('inf'))


def dump(root):
    out, queue = [], [root]
    while queue:
        node = queue.pop(0)
        out.append(node.val if node else None)
        if node:
            queue.extend([node.left, node.right])
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    sol = Solution()
    assert dump(sol.bstFromPreorder([8, 5, 1, 7, 10, 12])) == [8, 5, 10, 1, 7, None, 12]
    assert dump(sol.bstFromPreorder([1, 3])) == [1, None, 3]
    print("OK")
