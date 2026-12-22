"""
Add two non-negative integers stored digit-by-digit in reverse order
in linked lists, returning the sum in the same form.
Approach: walk both lists together with a carry, building the result
behind a dummy head.
Time: O(max(m, n)). Space: O(max(m, n)) for the result.
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode],
                      l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        carry = 0
        while l1 is not None or l2 is not None or carry:
            total = carry
            if l1 is not None:
                total += l1.val
                l1 = l1.next
            if l2 is not None:
                total += l2.val
                l2 = l2.next
            carry, digit = divmod(total, 10)
            tail.next = ListNode(digit)
            tail = tail.next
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
    assert _values(sol.addTwoNumbers(_build([2, 4, 3]),
                                     _build([5, 6, 4]))) == [7, 0, 8]
    assert _values(sol.addTwoNumbers(_build([0]), _build([0]))) == [0]
    assert _values(sol.addTwoNumbers(_build([9] * 7),
                                     _build([9] * 4))) == [8, 9, 9, 9, 0, 0, 0, 1]
    print("OK")
