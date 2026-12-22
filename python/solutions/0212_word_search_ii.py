"""
212. Word Search II (Hard) - Trie
Summary: Find all dictionary words traceable on a letter board using
adjacent cells, each cell at most once per word.
Approach: Build a trie of words, DFS from every cell following trie
edges, record word at end nodes (clearing it to avoid duplicates),
prune empty trie branches.
Complexity: O(cells * 4^L) worst time, O(total word chars) space.
"""
from typing import List

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = {}
        for w in words:
            node = root
            for ch in w:
                node = node.setdefault(ch, {})
            node["#"] = w
        rows, cols = len(board), len(board[0])
        found = []
        def dfs(r, c, node):
            ch = board[r][c]
            nxt = node.get(ch)
            if nxt is None:
                return
            if "#" in nxt:
                found.append(nxt.pop("#"))
            board[r][c] = "*"
            for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "*":
                    dfs(nr, nc, nxt)
            board[r][c] = ch
            if not nxt:
                del node[ch]
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)
        return found

if __name__ == "__main__":
    s = Solution()
    board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
    assert sorted(s.findWords([row[:] for row in board],
        ["oath","pea","eat","rain"])) == ["eat","oath"]
    assert s.findWords([["a","b"],["c","d"]], ["abcb"]) == []
    print("OK")
