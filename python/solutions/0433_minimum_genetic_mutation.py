"""
433. Minimum Genetic Mutation (Medium) - Graph BFS
Summary: Fewest single-letter mutations start->end via bank genes.
Approach: BFS over bank; neighbours differ in exactly one position.
First time end is dequeued/reached gives the minimum steps.
Complexity: O(B^2 * L) time, O(B) space (B bank size, L=8).
"""
from typing import List
from collections import deque

class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        bank_set = set(bank)
        if endGene not in bank_set:
            return -1
        q = deque([(startGene, 0)])
        seen = {startGene}
        while q:
            cur, steps = q.popleft()
            if cur == endGene:
                return steps
            for gene in bank_set:
                if gene not in seen and sum(a != b for a, b in zip(cur, gene)) == 1:
                    seen.add(gene)
                    q.append((gene, steps + 1))
        return -1

if __name__ == "__main__":
    s = Solution()
    assert s.minMutation("AACCGGTT", "AACCGGTA", ["AACCGGTA"]) == 1
    assert s.minMutation("AACCGGTT", "AAACGGTA",
                         ["AACCGGTA","AACCGCTA","AAACGGTA"]) == 2
    print("OK")
