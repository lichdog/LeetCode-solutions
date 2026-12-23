"""
Swap the values of the k-th node from the start of a linked list and
the k-th node from its end.
Approach: walk to the k-th node from the front, then advance a second
pointer from the head in step with the first until it reaches the tail;
the second pointer then sits on the k-th node from the end. Swap values.
Time: O(n). Space: O(1).
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def swapNodes(self, head: ListNode, k: int) -> ListNode:
        first = head
        for _ in range(k - 1):
            first = first.next
        second, probe = head, first
        while probe.next:
            probe = probe.next
            second = second.next
        first.val, second.val = second.val, first.val
        return head


def _build(values):
    dummy = ListNode()
    node = dummy
    for v in values:
        node.next = ListNode(v)
        node = node.next
    return dummy.next


def _values(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    sol = Solution()
    assert _values(sol.swapNodes(_build([1, 2, 3, 4, 5]), 2)) == [1, 4, 3, 2, 5]
    assert _values(sol.swapNodes(_build([7, 9, 6, 6, 7, 8, 3, 0, 9, 5]), 5)) == [
        7, 9, 6, 6, 8, 7, 3, 0, 9, 5
    ]
    print("OK")
