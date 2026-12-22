"""
Point each node's next to its right neighbour on the same level (or None
at the end of a level), for an arbitrary binary tree.

Approach: Traverse one level at a time using the next pointers already set
for it, while chaining that level's children left-to-right behind a dummy
head; the dummy's next becomes the start of the following level. This
needs no queue.
Complexity: O(n) time, O(1) extra space.
"""
from collections import deque


class Node:
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


def build_node_tree(vals):
    if not vals:
        return None
    root = Node(vals[0])
    q = deque([root])
    i = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = Node(vals[i])
            q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = Node(vals[i])
            q.append(node.right)
        i += 1
    return root


def next_levels(root):
    levels = []
    start = root
    while start:
        level, cur, next_start = [], start, None
        while cur:
            level.append(cur.val)
            if next_start is None:
                next_start = cur.left or cur.right
            cur = cur.next
        levels.append(level)
        start = next_start
    return levels


class Solution:
    def connect(self, root):
        level_start = root
        while level_start:
            dummy = Node()
            tail = dummy
            cur = level_start
            while cur:
                for child in (cur.left, cur.right):
                    if child:
                        tail.next = child
                        tail = child
                cur = cur.next
            level_start = dummy.next
        return root


if __name__ == "__main__":
    s = Solution()
    root = s.connect(build_node_tree([1, 2, 3, 4, 5, None, 7]))
    assert next_levels(root) == [[1], [2, 3], [4, 5, 7]]
    assert s.connect(build_node_tree([])) is None
    print("OK")
