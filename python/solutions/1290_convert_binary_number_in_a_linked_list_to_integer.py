"""
The linked list holds the bits of a binary number, most significant
first; return its integer value.
Approach: fold left: value = value * 2 + bit for each node.
Time: O(n). Space: O(1).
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


class Solution:
    def getDecimalValue(self, head: Optional[ListNode]) -> int:
        value = 0
        while head:
            value = value * 2 + head.val
            head = head.next
        return value


if __name__ == "__main__":
    sol = Solution()
    assert sol.getDecimalValue(build_list([1, 0, 1])) == 5
    assert sol.getDecimalValue(build_list([0])) == 0
    print("OK")
