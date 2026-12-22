"""
Sort a linked list with insertion sort.
Approach: grow a sorted list behind a dummy head; for each node from
the input, scan the sorted part for its insertion point and splice
it in.
Time: O(n^2). Space: O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        cur = head
        while cur is not None:
            nxt = cur.next
            prev = dummy
            while prev.next is not None and prev.next.val <= cur.val:
                prev = prev.next
            cur.next = prev.next
            prev.next = cur
            cur = nxt
        return dummy.next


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
    assert _values(sol.insertionSortList(_build([4, 2, 1, 3]))) == [1, 2, 3, 4]
    assert _values(sol.insertionSortList(_build([-1, 5, 3, 4, 0]))) == [-1, 0, 3, 4, 5]
    print("OK")
