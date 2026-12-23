"""
For each list node, the value of the next node to its right with a larger value, else 0.
Approach: copy values to an array and use a decreasing monotonic stack.
Time: O(n). Space: O(n).
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def nextLargerNodes(self, head: Optional[ListNode]) -> List[int]:
        values = []
        while head:
            values.append(head.val)
            head = head.next
        out = [0] * len(values)
        stack = []
        for i, v in enumerate(values):
            while stack and values[stack[-1]] < v:
                out[stack.pop()] = v
            stack.append(i)
        return out


def build(vals):
    head = None
    for v in reversed(vals):
        head = ListNode(v, head)
    return head


if __name__ == "__main__":
    sol = Solution()
    assert sol.nextLargerNodes(build([2, 1, 5])) == [5, 5, 0]
    assert sol.nextLargerNodes(build([2, 7, 4, 3, 5])) == [7, 0, 5, 5, 0]
    print("OK")
