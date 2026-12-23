"""
Last survivor when repeatedly deleting every other number, alternating the
direction of each pass.
Approach: track the head of the remaining arithmetic progression, its step
and count; the head moves when deleting left-to-right or when count is odd.
Time: O(log n). Space: O(1).
"""


class Solution:
    def lastRemaining(self, n: int) -> int:
        head, step, count = 1, 1, n
        left_to_right = True
        while count > 1:
            if left_to_right or count % 2 == 1:
                head += step
            step *= 2
            count //= 2
            left_to_right = not left_to_right
        return head


if __name__ == "__main__":
    sol = Solution()
    assert sol.lastRemaining(9) == 6
    assert sol.lastRemaining(1) == 1
    print("OK")
