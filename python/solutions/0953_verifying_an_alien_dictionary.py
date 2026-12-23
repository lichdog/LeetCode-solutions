"""
Whether words are sorted under a given alien alphabet order.
Approach: rank each letter, compare neighbouring words letter by letter.
Time: O(total letters). Space: O(1) besides the rank table.
"""
from typing import List


class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        rank = {c: i for i, c in enumerate(order)}
        for a, b in zip(words, words[1:]):
            for ca, cb in zip(a, b):
                if ca != cb:
                    if rank[ca] > rank[cb]:
                        return False
                    break
            else:
                if len(a) > len(b):
                    return False
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.isAlienSorted(["hello", "leetcode"], "hlabcdefgijkmnopqrstuvwxyz") is True
    assert sol.isAlienSorted(["word", "world", "row"], "worldabcefghijkmnpqstuvxyz") is False
    assert sol.isAlienSorted(["apple", "app"], "abcdefghijklmnopqrstuvwxyz") is False
    print("OK")
