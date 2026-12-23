"""
Dictionary where a query matches a word differing in exactly one letter.
Approach: bucket words by length; compare character differences.
Time: O(words * length) per search. Space: O(total length).
"""
from typing import List

class MagicDictionary:
    def __init__(self):
        self.by_len={}
    def buildDict(self, dictionary: List[str]) -> None:
        self.by_len={}
        for w in dictionary: self.by_len.setdefault(len(w),[]).append(w)
    def search(self, searchWord: str) -> bool:
        for w in self.by_len.get(len(searchWord),[]):
            if sum(a!=b for a,b in zip(w,searchWord))==1: return True
        return False

if __name__=="__main__":
    m=MagicDictionary(); m.buildDict(["hello","leetcode"])
    assert m.search("hello") is False
    assert m.search("hhllo") is True
    assert m.search("hell") is False
    assert m.search("leetcoded") is False
    print("OK")
