"""
Longest chain where each word is the previous with one letter inserted.
Approach: sort by length; DP deleting each letter to look up predecessors.
Time: O(n log n + total length^2). Space: O(n).
"""
from typing import List


class Solution:
    def longestStrChain(self, words: List[str]) -> int:
        best = {}
        answer = 1
        for w in sorted(words, key=len):
            chain = 1
            for i in range(len(w)):
                chain = max(chain, best.get(w[:i] + w[i + 1:], 0) + 1)
            best[w] = chain
            answer = max(answer, chain)
        return answer


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestStrChain(["a", "b", "ba", "bca", "bda", "bdca"]) == 4
    assert sol.longestStrChain(["xbc", "pcxbcf", "xb", "cxbc", "pcxbc"]) == 5
    assert sol.longestStrChain(["abcd", "dbqca"]) == 1
    print("OK")
