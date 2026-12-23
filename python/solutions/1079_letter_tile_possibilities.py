"""
Number of distinct non-empty sequences formable from the letter tiles.
Approach: backtracking over letter counts, counting each extension.
Time: O(number of sequences * alphabet). Space: O(n).
"""
from collections import Counter


class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        counts = Counter(tiles)

        def dfs():
            total = 0
            for ch in counts:
                if counts[ch]:
                    counts[ch] -= 1
                    total += 1 + dfs()
                    counts[ch] += 1
            return total

        return dfs()


if __name__ == "__main__":
    sol = Solution()
    assert sol.numTilePossibilities("AAB") == 8
    assert sol.numTilePossibilities("AAABBC") == 188
    assert sol.numTilePossibilities("V") == 1
    print("OK")
