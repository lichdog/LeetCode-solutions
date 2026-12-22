"""
Does the linked list contain a cycle?
Approach: Floyd's tortoise and hare -- a fast pointer moving two
steps per slow step must eventually meet it inside any cycle.
Time: O(n). Space: O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False


def _build(values, pos):
    nodes = [ListNode(v) for v in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


if __name__ == "__main__":
    sol = Solution()
    assert sol.hasCycle(_build([3, 2, 0, -4], 1)) is True
    assert sol.hasCycle(_build([1, 2], 0)) is True
    assert sol.hasCycle(_build([1], -1)) is False
    print("OK")
