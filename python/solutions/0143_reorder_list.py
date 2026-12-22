"""
Reorder L0 -> L1 -> ... -> Ln into L0 -> Ln -> L1 -> Ln-1 -> ...
Approach: find the middle with slow/fast pointers, reverse the second
half in place, then interleave the two halves node by node.
Time: O(n). Space: O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None or head.next is None:
            return
        slow, fast = head, head.next
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None

        prev = None
        while second is not None:
            second.next, prev, second = prev, second, second.next

        first = head
        while prev is not None:
            first_next, second_next = first.next, prev.next
            first.next = prev
            prev.next = first_next
            first, prev = first_next, second_next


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
    head = _build([1, 2, 3, 4])
    sol.reorderList(head)
    assert _values(head) == [1, 4, 2, 3]
    head = _build([1, 2, 3, 4, 5])
    sol.reorderList(head)
    assert _values(head) == [1, 5, 2, 4, 3]
    print("OK")
