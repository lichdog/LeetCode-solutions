"""
Flatten a doubly linked list whose nodes may have child lists, depth-first.
Approach: walk the list; when a node has a child, splice the child list in
before the next node, pushing that next node onto a stack to reattach later.
Time: O(n). Space: O(depth).
"""
from typing import Optional


class Node:
    def __init__(self, val=0, prev=None, next=None, child=None):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child


class Solution:
    def flatten(self, head: Optional[Node]) -> Optional[Node]:
        stack = []
        node = head
        while node:
            if node.child:
                if node.next:
                    stack.append(node.next)
                node.next = node.child
                node.child.prev = node
                node.child = None
            if node.next is None and stack:
                nxt = stack.pop()
                node.next = nxt
                nxt.prev = node
            node = node.next
        return head


def _chain(values):
    nodes = [Node(v) for v in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next, b.prev = b, a
    return nodes


if __name__ == "__main__":
    main = _chain([1, 2, 3, 4, 5, 6])
    middle = _chain([7, 8, 9, 10])
    bottom = _chain([11, 12])
    main[2].child = middle[0]
    middle[1].child = bottom[0]
    head = Solution().flatten(main[0])
    values, prevs_ok, prev = [], True, None
    while head:
        values.append(head.val)
        prevs_ok = prevs_ok and head.prev is prev and head.child is None
        prev, head = head, head.next
    assert values == [1, 2, 3, 7, 8, 11, 12, 9, 10, 4, 5, 6] and prevs_ok
    assert Solution().flatten(None) is None
    print("OK")
