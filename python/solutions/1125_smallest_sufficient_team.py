"""
Choose the smallest team of people whose combined skills cover every
required skill; return their indices.
Approach: bitmask DP over skill sets (at most 16 skills): dp[mask] is a
smallest team achieving exactly that coverage, extended person by person.
Time: O(people * 2^skills). Space: O(2^skills).
"""
from typing import List


class Solution:
    def smallestSufficientTeam(self, req_skills: List[str],
                               people: List[List[str]]) -> List[int]:
        index = {s: i for i, s in enumerate(req_skills)}
        masks = []
        for person in people:
            mask = 0
            for skill in person:
                if skill in index:
                    mask |= 1 << index[skill]
            masks.append(mask)
        full = (1 << len(req_skills)) - 1
        dp = {0: []}
        for i, mask in enumerate(masks):
            for covered, team in list(dp.items()):
                new = covered | mask
                if new not in dp or len(team) + 1 < len(dp[new]):
                    dp[new] = team + [i]
        return dp[full]


if __name__ == "__main__":
    sol = Solution()
    team = sol.smallestSufficientTeam(
        ["java", "nodejs", "reactjs"],
        [["java"], ["nodejs"], ["nodejs", "reactjs"]])
    assert sorted(team) == [0, 2]
    req = ["algorithms", "math", "java", "reactjs", "csharp", "aws"]
    people = [["algorithms", "math", "java"],
              ["algorithms", "math", "reactjs"],
              ["java", "csharp", "aws"],
              ["reactjs", "csharp"],
              ["csharp", "math"],
              ["aws", "java"]]
    team = sol.smallestSufficientTeam(req, people)
    assert len(team) == 2
    assert set(req) <= set().union(*(people[i] for i in team))
    print("OK")
