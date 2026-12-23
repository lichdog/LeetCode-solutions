"""
Reorder a string so characters appear in decreasing frequency.
Approach: count characters, then emit each character repeated its count,
most frequent first.
Time: O(n + alphabet log alphabet). Space: O(alphabet).
"""
from collections import Counter


class Solution:
    def frequencySort(self, s: str) -> str:
        counts = Counter(s)
        return "".join(ch * c for ch, c in
                       sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))


if __name__ == "__main__":
    sol = Solution()
    assert sol.frequencySort("tree") in ("eert", "eetr")
    assert sol.frequencySort("cccaaa") in ("cccaaa", "aaaccc")
    assert sol.frequencySort("Aabb") in ("bbAa", "bbaA")
    print("OK")
