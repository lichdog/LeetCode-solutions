"""
How many times can the word "balloon" be formed from the letters of the
text, each letter used once?
Approach: count letters; the bottleneck is the minimum over b, a, n and
half the counts of l and o.
Time: O(n). Space: O(1).
"""
from collections import Counter


class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        counts = Counter(text)
        return min(counts["b"], counts["a"], counts["l"] // 2,
                   counts["o"] // 2, counts["n"])


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxNumberOfBalloons("nlaebolko") == 1
    assert sol.maxNumberOfBalloons("loonbalxballpoon") == 2
    assert sol.maxNumberOfBalloons("leetcode") == 0
    print("OK")
