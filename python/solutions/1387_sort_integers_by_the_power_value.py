"""
The k-th integer in [lo, hi] ordered by Collatz steps to reach 1 (ties by value).
Approach: memoised power computation, then sort.
Time: O((hi-lo) log(hi-lo)) plus Collatz steps. Space: O(range).
"""


class Solution:
    def getKth(self, lo: int, hi: int, k: int) -> int:
        memo = {1: 0}
        def power(x):
            if x not in memo:
                memo[x] = 1 + power(x // 2 if x % 2 == 0 else 3 * x + 1)
            return memo[x]
        return sorted(range(lo, hi + 1), key=lambda x: (power(x), x))[k - 1]


if __name__ == "__main__":
    s = Solution()
    assert s.getKth(12, 15, 2) == 13
    assert s.getKth(7, 11, 4) == 7
    print("OK")
