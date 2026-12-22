"""
Score a guess: bulls are exact position matches, cows are right digits in wrong places.
Approach: count bulls directly; for the remaining positions, intersect digit frequencies to get cows.
Time: O(n). Space: O(1) digit counts.
"""
from collections import Counter


class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        secret_rest, guess_rest = Counter(), Counter()
        for s, g in zip(secret, guess):
            if s == g:
                bulls += 1
            else:
                secret_rest[s] += 1
                guess_rest[g] += 1
        cows = sum((secret_rest & guess_rest).values())
        return f"{bulls}A{cows}B"


if __name__ == "__main__":
    sol = Solution()
    assert sol.getHint("1807", "7810") == "1A3B"
    assert sol.getHint("1123", "0111") == "1A1B"
    print("OK")
