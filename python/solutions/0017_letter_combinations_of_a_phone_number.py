"""
17. Letter Combinations of a Phone Number (Medium) - Backtracking
Summary: All letter strings a digit string can spell on a phone keypad.
Approach: Backtrack digit by digit, appending each mapped letter;
empty input yields empty list.
Complexity: O(4^n * n) time, O(n) recursion space.
"""
from typing import List

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        mapping = {"2":"abc","3":"def","4":"ghi","5":"jkl",
                   "6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        out, path = [], []
        def bt(i):
            if i == len(digits):
                out.append("".join(path))
                return
            for ch in mapping[digits[i]]:
                path.append(ch)
                bt(i + 1)
                path.pop()
        bt(0)
        return out

if __name__ == "__main__":
    s = Solution()
    assert s.letterCombinations("23") == ["ad","ae","af","bd","be","bf","cd","ce","cf"]
    assert s.letterCombinations("") == []
    assert s.letterCombinations("2") == ["a","b","c"]
    print("OK")
