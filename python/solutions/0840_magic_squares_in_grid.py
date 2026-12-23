"""
Count 3x3 subgrids that are magic squares using digits 1..9 once each.
Approach: for each 3x3 window check the digit set and all row, column,
and diagonal sums equal 15.
Time: O(r*c). Space: O(1).
"""
from typing import List


class Solution:
    def numMagicSquaresInside(self, grid: List[List[int]]) -> int:
        ans = 0
        for i in range(len(grid)-2):
            for j in range(len(grid[0])-2):
                sub = [row[j:j+3] for row in grid[i:i+3]]
                flat = [x for row in sub for x in row]
                if sorted(flat) != list(range(1, 10)):
                    continue
                lines = sub + [list(c) for c in zip(*sub)] + \
                    [[sub[0][0], sub[1][1], sub[2][2]],
                     [sub[0][2], sub[1][1], sub[2][0]]]
                if all(sum(line) == 15 for line in lines):
                    ans += 1
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.numMagicSquaresInside(
        [[4,3,8,4],[9,5,1,9],[2,7,6,2]]) == 1
    assert s.numMagicSquaresInside([[8]]) == 0
    print("OK")
