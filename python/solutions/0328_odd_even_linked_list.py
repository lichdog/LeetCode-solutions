"""
Group odd-positioned nodes before even-positioned ones, keeping relative order.
Approach: walk the list once, splicing nodes onto separate odd and even chains, then join the chains.
Time: O(n). Space: O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None
        odd, even = head, head.next
        even_head = even
        while even is not None and even.next is not None:
            odd.next = even.next
            odd = odd.next
            even.next = odd.next
            even = even.next
        odd.next = even_head
        return head


if __name__ == "__main__":
    def build(vals):
        dummy = tail = ListNode()
        for v in vals:
            tail.next = tail = ListNode(v)
        return dummy.next

    def dump(node):
        out = []
        while node:
            out.append(node.val)
            node = node.next
        return out

    sol = Solution()
    assert dump(sol.oddEvenList(build([1, 2, 3, 4, 5]))) == [1, 3, 5, 2, 4]
    assert dump(sol.oddEvenList(build([2, 1, 3, 5, 6, 4, 7]))) == [2, 3, 6, 7, 1, 5, 4]
    print("OK")
