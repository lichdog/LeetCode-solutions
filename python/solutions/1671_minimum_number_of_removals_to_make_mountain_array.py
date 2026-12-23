"""
Remove the fewest elements so the rest strictly rises to a single peak
(with at least one element on each side) and then strictly falls.
Approach: for each index compute the longest increasing subsequence
ending there and the longest decreasing subsequence starting there via
patience sorting; the best peak keeps the most elements, so removals
are n minus that total.
Time: O(n log n). Space: O(n).
"""
from bisect import bisect_left


class Solution:
    def minimumMountainRemovals(self, nums: list[int]) -> int:
        n = len(nums)

        def lis_lengths(seq):
            tails, lengths = [], []
            for x in seq:
                i = bisect_left(tails, x)
                if i == len(tails):
                    tails.append(x)
                else:
                    tails[i] = x
                lengths.append(i + 1)
            return lengths

        inc = lis_lengths(nums)
        dec = lis_lengths(nums[::-1])[::-1]
        best = max(
            inc[i] + dec[i] - 1
            for i in range(n)
            if inc[i] > 1 and dec[i] > 1
        )
        return n - best


if __name__ == "__main__":
    sol = Solution()
    assert sol.minimumMountainRemovals([1, 3, 1]) == 0
    assert sol.minimumMountainRemovals([2, 1, 1, 5, 6, 2, 3, 1]) == 3
    assert sol.minimumMountainRemovals([4, 3, 2, 1, 1, 2, 3, 1]) == 4
    assert sol.minimumMountainRemovals([1, 2, 3, 4, 4, 3, 2, 1]) == 1
    print("OK")
