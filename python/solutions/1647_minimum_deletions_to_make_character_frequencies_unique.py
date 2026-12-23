"""
Delete the fewest characters so that no two distinct letters occur the
same (non-zero) number of times.
Approach: count letter frequencies, process them largest first, and
whenever a frequency is already taken, shrink it (paying deletions)
until it is free or reaches zero.
Time: O(n + a log a) for alphabet size a. Space: O(a).
"""
from collections import Counter


class Solution:
    def minDeletions(self, s: str) -> int:
        deletions = 0
        used = set()
        for freq in sorted(Counter(s).values(), reverse=True):
            while freq > 0 and freq in used:
                freq -= 1
                deletions += 1
            if freq > 0:
                used.add(freq)
        return deletions


if __name__ == "__main__":
    sol = Solution()
    assert sol.minDeletions("aab") == 0
    assert sol.minDeletions("aaabbbcc") == 2
    assert sol.minDeletions("ceabaacb") == 2
    print("OK")
