"""
On an 8x8 board, return the queens that can attack the king, meaning
the nearest queen in each of the eight directions from the king.
Approach: put queens in a set and walk outward from the king along each
direction until a queen or the board edge is met.
Time: O(queens). Space: O(queens).
"""
from typing import List


class Solution:
    def queensAttacktheKing(self, queens: List[List[int]],
                            king: List[int]) -> List[List[int]]:
        queen_set = {(r, c) for r, c in queens}
        ans = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == dc == 0:
                    continue
                r, c = king
                while True:
                    r += dr
                    c += dc
                    if not (0 <= r < 8 and 0 <= c < 8):
                        break
                    if (r, c) in queen_set:
                        ans.append([r, c])
                        break
        return ans


if __name__ == "__main__":
    sol = Solution()
    got = sol.queensAttacktheKing(
        [[0, 1], [1, 0], [4, 0], [0, 4], [3, 3], [2, 4]], [0, 0])
    assert sorted(got) == sorted([[0, 1], [1, 0], [3, 3]])
    got = sol.queensAttacktheKing(
        [[0, 0], [1, 1], [2, 2], [3, 4], [3, 5], [4, 4], [4, 5]], [3, 3])
    assert sorted(got) == sorted([[2, 2], [3, 4], [4, 4]])
    print("OK")
