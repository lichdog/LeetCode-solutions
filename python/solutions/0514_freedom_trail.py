"""
Summary: A ring of letters rotates either way; spelling a key costs rotation
steps plus one press per character. Find the minimum total steps.
Approach: DP over key position and ring index: from each occurrence of the
previous character, rotate to each occurrence of the next, paying the shorter
circular distance plus one press.
Time: O(|key| * occ^2) where occ is occurrences per letter. Space: O(occ).
"""
from collections import defaultdict


class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        positions = defaultdict(list)
        for i, ch in enumerate(ring):
            positions[ch].append(i)
        n = len(ring)
        dp = {0: 0}
        for ch in key:
            nxt = {}
            for j in positions[ch]:
                nxt[j] = min(cost + min(abs(j - i), n - abs(j - i)) + 1
                             for i, cost in dp.items())
            dp = nxt
        return min(dp.values())


if __name__ == "__main__":
    s = Solution()
    assert s.findRotateSteps("godding", "gd") == 4
    assert s.findRotateSteps("godding", "godding") == 13
    print("OK")
