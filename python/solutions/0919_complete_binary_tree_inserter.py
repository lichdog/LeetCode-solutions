"""
Insert values into a complete binary tree, returning the parent value.
Approach: BFS queue of nodes still missing a child; each insert fills
the front node's next slot.
Time: O(n) build, O(1) amortised insert. Space: O(n).
"""
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class CBTInserter:
    def __init__(self, root: TreeNode):
        self.root = root
        self.queue = deque([root])
        while self.queue[0].left and self.queue[0].right:
            u = self.queue.popleft()
            self.queue.append(u.left); self.queue.append(u.right)

    def insert(self, val: int) -> int:
        parent = self.queue[0]
        node = TreeNode(val)
        if parent.left is None:
            parent.left = node
        else:
            parent.right = node
            self.queue.popleft()
            self.queue.append(parent.left); self.queue.append(parent.right)
        return parent.val

    def get_root(self) -> TreeNode:
        return self.root


if __name__ == "__main__":
    cbt = CBTInserter(TreeNode(1, TreeNode(2)))
    assert cbt.insert(3) == 1
    assert cbt.insert(4) == 2
    root = cbt.get_root()
    assert root.val == 1 and root.left.val == 2 and root.right.val == 3
    assert root.left.left.val == 4
    print("OK")
