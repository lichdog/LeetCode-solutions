"""
Insert val into a maximum binary tree built from an array with val appended.
Approach: walk down the right spine while nodes exceed val, splicing the new node in.
Time: O(h). Space: O(1).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def insertIntoMaxTree(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root is None or val > root.val:
            return TreeNode(val, left=root)
        root.right = self.insertIntoMaxTree(root.right, val)
        return root


def build(vals):
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0] if nodes else None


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
    assert dump(sol.insertIntoMaxTree(build([4, 1, 3, None, None, 2]), 5)) == [5, 4, None, 1, 3, None, None, 2]
    assert dump(sol.insertIntoMaxTree(build([5, 2, 4, None, 1]), 3)) == [5, 2, 4, None, 1, None, 3]
    assert dump(sol.insertIntoMaxTree(build([5, 2, 3, None, 1]), 4)) == [5, 2, 4, None, 1, 3]
    print("OK")
