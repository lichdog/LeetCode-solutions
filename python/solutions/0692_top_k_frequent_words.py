"""
k most frequent words, ties broken lexicographically.
Approach: count, sort by (-frequency, word).
Time: O(n log n). Space: O(n).
"""
from collections import Counter
from typing import List
class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        c=Counter(words)
        return sorted(c,key=lambda w:(-c[w],w))[:k]
if __name__=="__main__":
    s=Solution()
    assert s.topKFrequent(["i","love","leetcode","i","love","coding"],2)==["i","love"]
    assert s.topKFrequent(["the","day","is","sunny","the","the","the","sunny","is","is"],4)==["the","is","sunny","day"]
    print("OK")
