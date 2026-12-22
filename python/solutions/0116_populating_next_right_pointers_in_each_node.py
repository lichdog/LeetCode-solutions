"""
Point each node's next to its right neighbour on the same level in a
perfect binary tree (or None at the end of a level).
Approach: walk down the left edge; on each level, link every node's
left child to its right child and its right child to the next node's
left child, using next pointers set on the level above.
Time: O(n). Space: O(1).
"""
from collections import deque


class Node:
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


class Solution:
    def connect(self, root):
        level_start = root
        while level_start and level_start.left:
            cur = level_start
            while cur:
                cur.left.next = cur.right
                if cur.next:
                    cur.right.next = cur.next.left
                cur = cur.next
            level_start = level_start.left
        return root


def _build(vals):
    if not vals:
        return None
    root = Node(vals[0])
    q = deque([root])
    i = 1
    while q and i < len(vals):
        node = q.popleft()
        for attr in ("left", "right"):
            if i < len(vals) and vals[i] is not None:
                child = Node(vals[i])
                setattr(node, attr, child)
                q.append(child)
            i += 1
    return root


def _levels(root):
    levels = []
    start = root
    while start:
        level, cur = [], start
        while cur:
            level.append(cur.val)
            cur = cur.next
        levels.append(level)
        start = start.left
    return levels


if __name__ == "__main__":
    sol = Solution()
    root = sol.connect(_build([1, 2, 3, 4, 5, 6, 7]))
    assert _levels(root) == [[1], [2, 3], [4, 5, 6, 7]]
    assert sol.connect(_build([])) is None
    print("OK")
