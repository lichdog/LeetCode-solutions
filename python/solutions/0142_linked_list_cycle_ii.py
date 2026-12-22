"""
Return the node where a linked list's cycle begins, or None.
Approach: Floyd's tortoise and hare to find a meeting point inside
the cycle, then restart one pointer at the head; advancing both one
step at a time makes them meet at the cycle entrance.
Time: O(n). Space: O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = fast = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                slow = head
                while slow is not fast:
                    slow = slow.next
                    fast = fast.next
                return slow
        return None


def _build(values, pos):
    nodes = [ListNode(v) for v in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    return (nodes[0] if nodes else None), (nodes[pos] if pos >= 0 else None)


if __name__ == "__main__":
    sol = Solution()
    head, entry = _build([3, 2, 0, -4], 1)
    assert sol.detectCycle(head) is entry
    head, entry = _build([1, 2], 0)
    assert sol.detectCycle(head) is entry
    head, _ = _build([1], -1)
    assert sol.detectCycle(head) is None
    print("OK")
