"""
Shortest word containing all letters of license plate (case-insensitive).
Approach: letter counts; scan words keeping first shortest completer.
Time: O(total length). Space: O(1).
"""
from collections import Counter
from typing import List
class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: List[str]) -> str:
        need=Counter(c.lower() for c in licensePlate if c.isalpha())
        best=None
        for w in words:
            have=Counter(w)
            if all(have[c]>=n for c,n in need.items()):
                if best is None or len(w)<len(best): best=w
        return best
if __name__=="__main__":
    s=Solution()
    assert s.shortestCompletingWord("1s3 PSt",["step","steps","stripe","stepple"])=="steps"
    assert s.shortestCompletingWord("1s3 456",["looks","pest","stew","show"])=="pest"
    print("OK")
