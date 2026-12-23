"""
Longest word buildable one prefix-letter at a time; smallest lexicographic tie.
Approach: sort by length then name; keep words whose prefix is buildable.
Time: O(n log n). Space: O(n).
"""
from typing import List
class Solution:
    def longestWord(self, words: List[str]) -> str:
        built={""}; best=""
        for w in sorted(words,key=lambda x:(len(x),x)):
            if w[:-1] in built:
                built.add(w)
                if len(w)>len(best): best=w
        return best
if __name__=="__main__":
    s=Solution()
    assert s.longestWord(["w","wo","wor","worl","world"])=="world"
    assert s.longestWord(["a","banana","app","appl","ap","apply","apple"])=="apple"
    print("OK")
