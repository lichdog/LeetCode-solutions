"""
Split a string into the maximum number of chunks that read the same
forwards and backwards as a sequence of chunks (first chunk equals last,
and so on).
Approach: greedily peel off the shortest matching prefix/suffix pair;
taking the shortest such pair never hurts, then recurse on the middle.
Time: O(n^2) worst case. Space: O(n).
"""


class Solution:
    def longestDecomposition(self, text: str) -> int:
        n = len(text)
        for k in range(1, n // 2 + 1):
            if text[:k] == text[n - k:]:
                return 2 + self.longestDecomposition(text[k:n - k])
        return 1 if n else 0


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestDecomposition("ghiabcdefhelloadamhelloabcdefghi") == 7
    assert sol.longestDecomposition("merchant") == 1
    assert sol.longestDecomposition("aaa") == 3
    print("OK")
