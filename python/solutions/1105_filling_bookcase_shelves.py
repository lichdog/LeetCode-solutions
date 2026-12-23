"""
Place books in order onto shelves of a fixed width; a shelf height is the
tallest book on it. Minimise the total height of all shelves.
Approach: DP over prefixes; dp[i] is the best height for the first i
books, trying every choice of how many of the last books share a shelf
while they fit the width.
Time: O(n^2). Space: O(n).
"""
from typing import List


class Solution:
    def minHeightShelves(self, books: List[List[int]], shelfWidth: int) -> int:
        n = len(books)
        dp = [0] + [10 ** 9] * n
        for i in range(1, n + 1):
            width = height = 0
            for j in range(i, 0, -1):
                width += books[j - 1][0]
                if width > shelfWidth:
                    break
                height = max(height, books[j - 1][1])
                dp[i] = min(dp[i], dp[j - 1] + height)
        return dp[n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.minHeightShelves(
        [[1, 1], [2, 3], [2, 3], [1, 1], [1, 1], [1, 1], [1, 2]], 4) == 6
    assert sol.minHeightShelves([[1, 3], [2, 4], [3, 2]], 6) == 4
    print("OK")
