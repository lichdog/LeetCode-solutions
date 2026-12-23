"""
Repeatedly delete consecutive runs of nodes summing to zero until none
remain, and return the resulting list head.
Approach: prefix sums from a dummy head; record the last node reaching
each prefix sum, then walk again jumping over any span whose endpoints
share a prefix sum (that span sums to zero).
Time: O(n). Space: O(n).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_list(values):
    dummy = ListNode()
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def list_vals(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


class Solution:
    def removeZeroSumSublists(self, head: Optional[ListNode]
                              ) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        last = {}
        prefix = 0
        node = dummy
        while node:
            prefix += node.val
            last[prefix] = node
            node = node.next
        prefix = 0
        node = dummy
        while node:
            prefix += node.val
            node.next = last[prefix].next
            node = node.next
        return dummy.next


if __name__ == "__main__":
    sol = Solution()
    assert list_vals(sol.removeZeroSumSublists(
        build_list([1, 2, -3, 3, 1]))) == [3, 1]
    assert list_vals(sol.removeZeroSumSublists(
        build_list([1, 2, 3, -3, 4]))) == [1, 2, 4]
    assert list_vals(sol.removeZeroSumSublists(
        build_list([1, 2, 3, -3, -2]))) == [1]
    print("OK")
