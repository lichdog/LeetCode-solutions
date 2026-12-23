"""
Rank teams by votes: more first-place votes wins, then second-place, etc.;
ties broken alphabetically.
Approach: tally positions per team and sort by the negated tally vector.
Time: O(v * t + t^2 log t). Space: O(t^2).
"""
from typing import List


class Solution:
    def rankTeams(self, votes: List[str]) -> str:
        teams = votes[0]
        tally = {t: [0] * len(teams) for t in teams}
        for vote in votes:
            for pos, t in enumerate(vote):
                tally[t][pos] += 1
        return "".join(sorted(teams, key=lambda t: ([-c for c in tally[t]], t)))


if __name__ == "__main__":
    s = Solution()
    assert s.rankTeams(["ABC", "ACB", "ABC", "ACB", "ACB"]) == "ACB"
    assert s.rankTeams(["WXYZ", "XYZW"]) == "XWYZ"
    assert s.rankTeams(["ZMNAGUEDSJYLBOPHRQICWFXTVK"]) == "ZMNAGUEDSJYLBOPHRQICWFXTVK"
    print("OK")
