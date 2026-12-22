"""
Reverse a singly linked list and return the new head.
Approach: walk the list once, flipping each next pointer to the
previous node.
Time: O(n). Space: O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head
        while cur is not None:
            cur.next, prev, cur = prev, cur, cur.next
        return prev


def _build(values):
    dummy = ListNode()
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def _values(head):
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    sol = Solution()
    assert _values(sol.reverseList(_build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert _values(sol.reverseList(_build([1, 2]))) == [2, 1]
    assert _values(sol.reverseList(_build([]))) == []
    print("OK")
