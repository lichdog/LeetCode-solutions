"""
Whether board could arise from alternating play, X first, stopping at a win.
Approach: validate counts and winner/count consistency.
Time: O(1). Space: O(1).
"""
from typing import List
class Solution:
    def validTicTacToe(self, board: List[str]) -> bool:
        x=sum(r.count("X") for r in board); o=sum(r.count("O") for r in board)
        if o>x or x>o+1: return False
        lines=list(board)+["".join(board[i][j] for i in range(3)) for j in range(3)]
        lines += [board[0][0]+board[1][1]+board[2][2], board[0][2]+board[1][1]+board[2][0]]
        xw="XXX" in lines; ow="OOO" in lines
        if xw and ow: return False
        if xw and x!=o+1: return False
        if ow and x!=o: return False
        return True
if __name__=="__main__":
    s=Solution()
    assert s.validTicTacToe(["O  ","   ","   "]) is False
    assert s.validTicTacToe(["XOX"," X ","   "]) is False
    assert s.validTicTacToe(["XOX","O O","XOX"]) is True
    print("OK")
