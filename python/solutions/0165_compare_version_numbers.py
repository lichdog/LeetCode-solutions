"""
Compare two dotted version strings: -1, 0, or 1.
Approach: compare revision by revision as integers, treating missing
trailing revisions as zero.
Time: O(n + m). Space: O(n + m).
"""


class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        parts1 = [int(p) for p in version1.split(".")]
        parts2 = [int(p) for p in version2.split(".")]
        for i in range(max(len(parts1), len(parts2))):
            a = parts1[i] if i < len(parts1) else 0
            b = parts2[i] if i < len(parts2) else 0
            if a != b:
                return 1 if a > b else -1
        return 0


if __name__ == "__main__":
    sol = Solution()
    assert sol.compareVersion("1.2", "1.10") == -1
    assert sol.compareVersion("1.01", "1.001") == 0
    assert sol.compareVersion("1.0", "1.0.0.0") == 0
    print("OK")
