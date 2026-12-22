"""
Every distinct palindrome that can be formed by rearranging a string.
Approach: if more than one character has an odd count there are
none; otherwise permute half the letters (with backtracking that
skips duplicates) and mirror each half around the odd centre.
Time: O((n/2)! * n). Space: O(n) extra besides the result.
"""
from collections import Counter
from typing import List


class Solution:
    def generatePalindromes(self, s: str) -> List[str]:
        counts = Counter(s)
        odd = [ch for ch, c in counts.items() if c % 2]
        if len(odd) > 1:
            return []
        centre = odd[0] if odd else ""
        half = sorted(ch * (c // 2) for ch, c in counts.items())
        half = list("".join(half))
        result = []
        used = [False] * len(half)

        def backtrack(path):
            if len(path) == len(half):
                left = "".join(path)
                result.append(left + centre + left[::-1])
                return
            for i, ch in enumerate(half):
                if used[i]:
                    continue
                if i > 0 and half[i] == half[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                path.append(ch)
                backtrack(path)
                path.pop()
                used[i] = False

        backtrack([])
        return result


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.generatePalindromes("aabb")) == ["abba", "baab"]
    assert sol.generatePalindromes("abc") == []
    print("OK")
