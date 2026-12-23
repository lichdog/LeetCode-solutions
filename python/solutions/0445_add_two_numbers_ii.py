"""
Add two numbers stored most-significant-digit first in linked lists, without
reversing the inputs.
Approach: push both lists' digits onto stacks, then add from the least
significant end, prepending result nodes.
Time: O(m + n). Space: O(m + n).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode],
                      l2: Optional[ListNode]) -> Optional[ListNode]:
        def to_stack(node):
            stack = []
            while node:
                stack.append(node.val)
                node = node.next
            return stack

        s1, s2 = to_stack(l1), to_stack(l2)
        carry = 0
        head = None
        while s1 or s2 or carry:
            total = carry
            if s1:
                total += s1.pop()
            if s2:
                total += s2.pop()
            head = ListNode(total % 10, head)
            carry = total // 10
        return head


def _build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def _values(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    sol = Solution()
    assert _values(sol.addTwoNumbers(_build([7, 2, 4, 3]),
                                     _build([5, 6, 4]))) == [7, 8, 0, 7]
    assert _values(sol.addTwoNumbers(_build([0]), _build([0]))) == [0]
    assert _values(sol.addTwoNumbers(_build([1]), _build([9, 9]))) == [1, 0, 0]
    print("OK")
