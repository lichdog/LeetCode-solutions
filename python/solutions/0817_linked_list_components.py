"""
Count connected components of the given values within a linked list.
Approach: a component starts when a listed value follows an unlisted one.
Time: O(n). Space: O(n).
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class Solution:
    def numComponents(self, head: Optional[ListNode],
                      nums: List[int]) -> int:
        wanted = set(nums); ans = 0; prev_in = False
        while head:
            cur_in = head.val in wanted
            if cur_in and not prev_in:
                ans += 1
            prev_in = cur_in; head = head.next
        return ans


def build(vals):
    head = None
    for v in reversed(vals):
        head = ListNode(v, head)
    return head


if __name__ == "__main__":
    s = Solution()
    assert s.numComponents(build([0,1,2,3]), [0,1,3]) == 2
    assert s.numComponents(build([0,1,2,3,4]), [0,3,1,4]) == 2
    print("OK")
