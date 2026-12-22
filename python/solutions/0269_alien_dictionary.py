"""
Recover the letter order implied by a dictionary sorted in an alien alphabet.
Approach: edges from the first differing letters of adjacent words, then Kahn topological sort; a cycle or bad prefix means no valid order.
Time: O(total letters). Space: O(1) alphabet-sized.
"""
from collections import defaultdict, deque
from typing import List


class Solution:
    def alienOrder(self, words: List[str]) -> str:
        graph = defaultdict(set)
        indegree = {c: 0 for word in words for c in word}
        for first, second in zip(words, words[1:]):
            for a, b in zip(first, second):
                if a != b:
                    if b not in graph[a]:
                        graph[a].add(b)
                        indegree[b] += 1
                    break
            else:
                if len(first) > len(second):
                    return ""
        queue = deque(c for c, d in indegree.items() if d == 0)
        order = []
        while queue:
            c = queue.popleft()
            order.append(c)
            for nxt in graph[c]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)
        return "".join(order) if len(order) == len(indegree) else ""


if __name__ == "__main__":
    sol = Solution()
    assert sol.alienOrder(["wrt", "wrf", "er", "ett", "rftt"]) == "wertf"
    assert sol.alienOrder(["z", "x"]) == "zx"
    assert sol.alienOrder(["z", "x", "z"]) == ""
    print("OK")
