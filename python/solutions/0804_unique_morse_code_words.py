"""
Count distinct Morse-code transformations of the given words.
Approach: map each letter to its code, join per word, collect in a set.
Time: O(total letters). Space: O(words).
"""
from typing import List


class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        codes = [".-","-...","-.-.","-..",".","..-.","--.","....","..",
                 ".---","-.-",".-..","--","-.","---",".--.","--.-",".-.",
                 "...","-","..-","...-",".--","-..-","-.--","--.."]
        return len({"".join(codes[ord(c)-97] for c in w) for w in words})


if __name__ == "__main__":
    s = Solution()
    assert s.uniqueMorseRepresentations(["gin","zen","gig","msg"]) == 2
    assert s.uniqueMorseRepresentations(["a"]) == 1
    print("OK")
