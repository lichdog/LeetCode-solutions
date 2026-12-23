"""
How many words are subsequences of s.
Approach: positions per letter in s; binary-search each word through them.
Time: O(|s| + total word length log |s|). Space: O(|s|).
"""
import bisect
from collections import defaultdict
from typing import List
class Solution:
    def numMatchingSubseq(self, s: str, words: List[str]) -> int:
        pos=defaultdict(list)
        for i,c in enumerate(s): pos[c].append(i)
        ans=0
        for w in words:
            at=-1; ok=True
            for c in w:
                lst=pos.get(c,[]); i=bisect.bisect_right(lst,at)
                if i==len(lst): ok=False; break
                at=lst[i]
            ans+=ok
        return ans
if __name__=="__main__":
    s=Solution()
    assert s.numMatchingSubseq("abcde",["a","bb","acd","ace"])==3
    assert s.numMatchingSubseq("dsahjpjauf",["ahjpjau","ja","ahbwzgqnuk","tnmlanowax"])==2
    print("OK")
