"""
Encode a binary search tree to a string and rebuild it.
Approach: preorder traversal is enough for a BST; decoding consumes values
while they fall inside the current (low, high) bound.
Time: O(n) each way. Space: O(n).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        values = []

        def walk(node):
            if node:
                values.append(str(node.val))
                walk(node.left)
                walk(node.right)

        walk(root)
        return ",".join(values)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        values = [int(v) for v in data.split(",")]
        index = 0

        def build(low, high):
            nonlocal index
            if index >= len(values) or not low < values[index] < high:
                return None
            node = TreeNode(values[index])
            index += 1
            node.left = build(low, node.val)
            node.right = build(node.val, high)
            return node

        return build(float("-inf"), float("inf"))


if __name__ == "__main__":
    codec = Codec()
    tree = TreeNode(2, TreeNode(1), TreeNode(3))
    rebuilt = codec.deserialize(codec.serialize(tree))
    assert (rebuilt.val, rebuilt.left.val, rebuilt.right.val) == (2, 1, 3)
    assert codec.deserialize(codec.serialize(None)) is None
    print("OK")
