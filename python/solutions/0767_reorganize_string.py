"""
Rearrange so no adjacent characters match, or empty if impossible.
Approach: max-heap by count, always place most frequent not just used.
Time: O(n log sigma). Space: O(sigma).
"""
import heapq
from collections import Counter
class Solution:
    def reorganizeString(self, s: str) -> str:
        heap=[(-c,ch) for ch,c in Counter(s).items()]; heapq.heapify(heap)
        out=[]; prev=None
        while heap:
            c,ch=heapq.heappop(heap); out.append(ch)
            if prev: heapq.heappush(heap,prev)
            prev=(c+1,ch) if c+1<0 else None
        return "".join(out) if len(out)==len(s) else ""
if __name__=="__main__":
    s=Solution()
    assert s.reorganizeString("aab")=="aba"
    assert s.reorganizeString("aaab")==""
    print("OK")
