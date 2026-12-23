"""
On a board with rows abcde / fghij / klmno / pqrst / uvwxy / z, starting
at a, spell the target with U/D/L/R moves and ! to pick a letter.
Approach: for each letter move up and left before down and right, which
keeps the path off the missing cells beside z.
Time: O(len(target)). Space: O(len(target)).
"""


class Solution:
    def alphabetBoardPath(self, target: str) -> str:
        ans = []
        r = c = 0
        for ch in target:
            idx = ord(ch) - 97
            nr, nc = divmod(idx, 5)
            ans.append("U" * max(0, r - nr))
            ans.append("L" * max(0, c - nc))
            ans.append("D" * max(0, nr - r))
            ans.append("R" * max(0, nc - c))
            ans.append("!")
            r, c = nr, nc
        return "".join(ans)


if __name__ == "__main__":
    sol = Solution()
    assert sol.alphabetBoardPath("leet") == "DDR!UURRR!!DDD!"
    assert sol.alphabetBoardPath("code") == "RR!DDRR!UUL!R!"
    print("OK")
