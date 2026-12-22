"""
Split a string into pieces that are all palindromes, in every way.
Approach: backtrack over cut positions, extending the current piece
only while it stays a palindrome (checked with a precomputed table).
Time: O(n * 2^n). Space: O(n^2).
"""
from typing import List


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        pal = [[False] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                pal[i][j] = s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1])

        result = []
        path = []

        def backtrack(start):
            if start == n:
                result.append(list(path))
                return
            for end in range(start, n):
                if pal[start][end]:
                    path.append(s[start:end + 1])
                    backtrack(end + 1)
                    path.pop()

        backtrack(0)
        return result


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.partition("aab")) == sorted([["a", "a", "b"], ["aa", "b"]])
    assert sol.partition("a") == [["a"]]
    print("OK")
