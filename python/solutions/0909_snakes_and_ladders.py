"""
909. Snakes and Ladders (Medium) - Graph BFS
Summary: Fewest dice rolls to reach last square, snakes/ladders teleport.
Approach: Flatten boustrophedon board to 1-D destinations, BFS over
squares 1..n*n expanding rolls 1..6, first arrival is minimal.
Complexity: O(n^2) time, O(n^2) space.
"""
from typing import List
from collections import deque

class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:
        n = len(board)
        dest = [0] * (n * n + 1)
        for sq in range(1, n * n + 1):
            r_from_bottom, c_off = divmod(sq - 1, n)
            row = n - 1 - r_from_bottom
            col = c_off if r_from_bottom % 2 == 0 else n - 1 - c_off
            v = board[row][col]
            dest[sq] = v if v != -1 else sq
        dist = [-1] * (n * n + 1)
        dist[1] = 0
        q = deque([1])
        while q:
            cur = q.popleft()
            if cur == n * n:
                return dist[cur]
            for roll in range(1, 7):
                nxt = cur + roll
                if nxt > n * n:
                    break
                nxt = dest[nxt]
                if dist[nxt] == -1:
                    dist[nxt] = dist[cur] + 1
                    q.append(nxt)
        return -1

if __name__ == "__main__":
    s = Solution()
    board = [[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],
             [-1,35,-1,-1,13,-1],[-1,-1,-1,-1,-1,-1],[-1,15,-1,-1,-1,-1]]
    assert s.snakesAndLadders(board) == 4
    assert s.snakesAndLadders([[-1,-1],[-1,3]]) == 1
    print("OK")
