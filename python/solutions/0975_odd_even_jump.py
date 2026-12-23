"""
Starting indices from which alternating odd/even jumps reach the last index; odd jumps go to the smallest value >= current, even to the largest <= current, ties by smallest index.
Approach: precompute next targets with a sorted structure via monotonic stack on value order, then DP backwards.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def oddEvenJumps(self, arr: List[int]) -> int:
        n = len(arr)

        def next_targets(order):
            nxt = [-1] * n
            stack = []
            for i in order:
                while stack and stack[-1] < i:
                    nxt[stack.pop()] = i
                stack.append(i)
            return nxt

        idx = sorted(range(n), key=lambda i: (arr[i], i))
        odd_next = next_targets(idx)
        idx = sorted(range(n), key=lambda i: (-arr[i], i))
        even_next = next_targets(idx)
        odd_ok = [False] * n
        even_ok = [False] * n
        odd_ok[-1] = even_ok[-1] = True
        for i in range(n - 2, -1, -1):
            if odd_next[i] != -1:
                odd_ok[i] = even_ok[odd_next[i]]
            if even_next[i] != -1:
                even_ok[i] = odd_ok[even_next[i]]
        return sum(odd_ok)


if __name__ == "__main__":
    sol = Solution()
    assert sol.oddEvenJumps([10, 13, 12, 14, 15]) == 2
    assert sol.oddEvenJumps([2, 3, 1, 1, 4]) == 3
    assert sol.oddEvenJumps([5, 1, 3, 4, 2]) == 3
    print("OK")
