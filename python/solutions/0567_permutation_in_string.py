"""
Summary: Whether s2 contains a substring that is a permutation of s1.
Approach: Sliding window of length |s1| over s2 maintaining character counts
and how many of the 26 counts match s1 counts.
Time: O(|s1| + |s2|). Space: O(1).
"""


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        need = [0] * 26
        have = [0] * 26
        for ch in s1:
            need[ord(ch) - 97] += 1
        matches = sum(1 for c in need if c == 0)
        for i, ch in enumerate(s2):
            idx = ord(ch) - 97
            have[idx] += 1
            if have[idx] == need[idx]:
                matches += 1
            elif have[idx] == need[idx] + 1:
                matches -= 1
            if i >= len(s1):
                out = ord(s2[i - len(s1)]) - 97
                have[out] -= 1
                if have[out] == need[out]:
                    matches += 1
                elif have[out] == need[out] - 1:
                    matches -= 1
            if matches == 26:
                return True
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.checkInclusion("ab", "eidbaooo") is True
    assert s.checkInclusion("ab", "eidboaoo") is False
    print("OK")
