"""
Whether a singly linked list reads the same forwards and backwards.
Approach: find the midpoint with fast/slow pointers, reverse the
second half in place, then compare the two halves.
Time: O(n). Space: O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        prev = None
        while slow is not None:
            slow.next, prev, slow = prev, slow, slow.next
        left, right = head, prev
        while right is not None:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next
        return True


def _build(values):
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


if __name__ == "__main__":
    sol = Solution()
    assert sol.isPalindrome(_build([1, 2, 2, 1])) is True
    assert sol.isPalindrome(_build([1, 2])) is False
    print("OK")
