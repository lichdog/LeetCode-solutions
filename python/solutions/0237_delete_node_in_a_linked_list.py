"""
Delete a given node from a singly linked list, given only that node
(it is guaranteed not to be the tail).
Approach: copy the next node's value over this one and unlink the
next node, so this node effectively becomes its successor.
Time: O(1). Space: O(1).
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteNode(self, node: ListNode) -> None:
        node.val = node.next.val
        node.next = node.next.next


def _build(values):
    dummy = ListNode()
    tail = dummy
    nodes = []
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
        nodes.append(tail)
    return dummy.next, nodes


def _values(head):
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    sol = Solution()
    head, nodes = _build([4, 5, 1, 9])
    sol.deleteNode(nodes[1])  # delete 5
    assert _values(head) == [4, 1, 9]
    head, nodes = _build([4, 5, 1, 9])
    sol.deleteNode(nodes[2])  # delete 1
    assert _values(head) == [4, 5, 9]
    print("OK")
