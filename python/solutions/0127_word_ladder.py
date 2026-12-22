"""
127. Word Ladder (Hard) - Graph BFS
Summary: Shortest transformation sequence begin->end changing one
letter at a time, intermediate words must be in the word list.
Approach: BFS level by level; generate neighbours by substituting
each position with a-z and checking membership in a set, removing
visited words. Level count is the sequence length.
Complexity: O(N * L * 26) time, O(N * L) space.
"""
from typing import List
from collections import deque
import string

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList)
        if endWord not in words:
            return 0
        q = deque([beginWord])
        length = 1
        while q:
            for _ in range(len(q)):
                cur = q.popleft()
                if cur == endWord:
                    return length
                for i in range(len(cur)):
                    for ch in string.ascii_lowercase:
                        cand = cur[:i] + ch + cur[i+1:]
                        if cand in words:
                            words.remove(cand)
                            q.append(cand)
            length += 1
        return 0

if __name__ == "__main__":
    s = Solution()
    assert s.ladderLength("hit", "cog",
        ["hot","dot","dog","lot","log","cog"]) == 5
    assert s.ladderLength("hit", "cog",
        ["hot","dot","dog","lot","log"]) == 0
    print("OK")
