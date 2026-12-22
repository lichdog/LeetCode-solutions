"""
All index pairs whose concatenation reads the same forwards and backwards.
Approach: index words by their reverse; for each word, split it at every point and match a palindromic side against a stored reverse.
Time: O(n * L^2). Space: O(n * L).
"""
from typing import List


class Solution:
    def palindromePairs(self, words: List[str]) -> List[List[int]]:
        index = {w[::-1]: i for i, w in enumerate(words)}
        ans = []
        seen = set()

        def add(pair):
            if tuple(pair) not in seen:
                seen.add(tuple(pair))
                ans.append(pair)

        for i, w in enumerate(words):
            for cut in range(len(w) + 1):
                left, right = w[:cut], w[cut:]
                if left == left[::-1] and right in index \
                        and index[right] != i:
                    add([index[right], i])
                if right == right[::-1] and left in index \
                        and index[left] != i:
                    add([i, index[left]])
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.palindromePairs(
        ["abcd", "dcba", "lls", "s", "sssll"])) == \
        sorted([[0, 1], [1, 0], [3, 2], [2, 4]])
    assert sorted(sol.palindromePairs(["bat", "tab", "cat"])) == [[0, 1], [1, 0]]
    assert sorted(sol.palindromePairs(["a", ""])) == [[0, 1], [1, 0]]
    print("OK")
