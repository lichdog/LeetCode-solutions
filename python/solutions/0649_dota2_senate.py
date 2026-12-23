"""
Summary: Radiant and Dire senators in a circle repeatedly ban the next
opponent; which party wins.
Approach: Queue indices of each party; the earlier senator bans the other and
rejoins one round later (index + n).
Time: O(n). Space: O(n).
"""
from collections import deque


class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        radiant = deque(i for i, ch in enumerate(senate) if ch == "R")
        dire = deque(i for i, ch in enumerate(senate) if ch == "D")
        n = len(senate)
        while radiant and dire:
            r, d = radiant.popleft(), dire.popleft()
            if r < d:
                radiant.append(r + n)
            else:
                dire.append(d + n)
        return "Radiant" if radiant else "Dire"


if __name__ == "__main__":
    s = Solution()
    assert s.predictPartyVictory("RD") == "Radiant"
    assert s.predictPartyVictory("RDD") == "Dire"
    print("OK")
