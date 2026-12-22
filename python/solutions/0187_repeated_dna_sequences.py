"""
All 10-letter substrings of a DNA string that occur more than once.
Approach: slide a 10-character window, remembering seen windows and
collecting any window met a second time.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        seen = set()
        repeated = set()
        for i in range(len(s) - 9):
            window = s[i:i + 10]
            if window in seen:
                repeated.add(window)
            else:
                seen.add(window)
        return list(repeated)


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT")) == sorted(
        ["AAAAACCCCC", "CCCCCAAAAA"]
    )
    assert sorted(sol.findRepeatedDnaSequences("AAAAAAAAAAAAA")) == ["AAAAAAAAAA"]
    print("OK")
