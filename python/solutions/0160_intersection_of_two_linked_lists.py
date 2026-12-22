"""
First node shared by two linked lists, or None if they never meet.
Approach: walk both lists, switching each pointer to the other list's
head at the end; both then cover the same total length and meet at
the intersection (or both reach None together).
Time: O(m + n). Space: O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def getIntersectionNode(
        self, headA: ListNode, headB: ListNode
    ) -> Optional[ListNode]:
        a, b = headA, headB
        while a is not b:
            a = a.next if a is not None else headB
            b = b.next if b is not None else headA
        return a


def _build(prefix, shared):
    dummy = ListNode(0)
    cur = dummy
    for v in prefix:
        cur.next = ListNode(v)
        cur = cur.next
    cur.next = shared
    return dummy.next


if __name__ == "__main__":
    sol = Solution()
    shared = _build([8, 4, 5], None)
    assert sol.getIntersectionNode(_build([4, 1], shared), _build([5, 6, 1], shared)) is shared
    shared = _build([2, 4], None)
    assert sol.getIntersectionNode(_build([1, 9, 1], shared), _build([3], shared)) is shared
    assert sol.getIntersectionNode(_build([2, 6, 4], None), _build([1, 5], None)) is None
    print("OK")
