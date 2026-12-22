"""
Serialize a binary tree to a string and rebuild it exactly.
Approach: level-order listing with '#' for missing children, comma-separated; deserialization replays the same queue.
Time: O(n). Space: O(n).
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


def tree_vals(root):
    if not root:
        return []
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
        else:
            out.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


class Codec:
    def serialize(self, root: TreeNode) -> str:
        if root is None:
            return ""
        parts = []
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node is None:
                parts.append("#")
            else:
                parts.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
        while parts and parts[-1] == "#":
            parts.pop()
        return ",".join(parts)

    def deserialize(self, data: str) -> TreeNode:
        if not data:
            return None
        vals = data.split(",")
        root = TreeNode(int(vals[0]))
        queue = deque([root])
        i = 1
        while queue and i < len(vals):
            node = queue.popleft()
            if i < len(vals) and vals[i] != "#":
                node.left = TreeNode(int(vals[i]))
                queue.append(node.left)
            i += 1
            if i < len(vals) and vals[i] != "#":
                node.right = TreeNode(int(vals[i]))
                queue.append(node.right)
            i += 1
        return root


if __name__ == "__main__":
    codec = Codec()
    for vals in ([1, 2, 3, None, None, 4, 5], [], [1], [1, 2]):
        assert tree_vals(codec.deserialize(codec.serialize(build_tree(vals)))) == vals
    print("OK")
