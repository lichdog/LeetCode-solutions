"""
Write the words of a sentence vertically, one column per character index,
trimming trailing spaces from each row.
Approach: build rows up to the longest word, padding short words with spaces.
Time: O(total chars + rows * words). Space: O(output).
"""
from typing import List


class Solution:
    def printVertically(self, s: str) -> List[str]:
        words = s.split()
        rows = []
        for i in range(max(len(w) for w in words)):
            rows.append("".join(w[i] if i < len(w) else " " for w in words).rstrip())
        return rows


if __name__ == "__main__":
    s = Solution()
    assert s.printVertically("HOW ARE YOU") == ["HAY", "ORO", "WEU"]
    assert s.printVertically("TO BE OR NOT TO BE") == ["TBONTB", "OEROOE", "   T"]
    assert s.printVertically("CONTEST IS COMING") == ["CIC", "OSO", "N M", "T I", "E N", "S G", "T"]
    print("OK")
