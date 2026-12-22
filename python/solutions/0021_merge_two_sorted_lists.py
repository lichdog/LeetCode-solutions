"""
Merge two sorted linked lists into one sorted list by relinking the
existing nodes.
Approach: dummy head; repeatedly attach the smaller front node, then
attach whichever remainder is left.
Time: O(m + n). Space: O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode],
                      list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                tail.next, list1 = list1, list1.next
            else:
                tail.next, list2 = list2, list2.next
            tail = tail.next
        tail.next = list1 if list1 is not None else list2
        return dummy.next


def _build(values):
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def _values(head):
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    sol = Solution()
    assert _values(sol.mergeTwoLists(_build([1, 2, 4]),
                                     _build([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert _values(sol.mergeTwoLists(None, None)) == []
    assert _values(sol.mergeTwoLists(None, _build([0]))) == [0]
    print("OK")
