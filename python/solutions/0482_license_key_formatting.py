"""
Regroup a licence key into blocks of k uppercase characters separated by
dashes, with only the first block allowed to be shorter.
Approach: strip dashes, uppercase, then chunk from the right.
Time: O(n). Space: O(n).
"""


class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        cleaned = s.replace("-", "").upper()
        first = len(cleaned) % k
        groups = [cleaned[:first]] if first else []
        groups += [cleaned[i:i + k] for i in range(first, len(cleaned), k)]
        return "-".join(groups)


if __name__ == "__main__":
    sol = Solution()
    assert sol.licenseKeyFormatting("5F3Z-2e-9-w", 4) == "5F3Z-2E9W"
    assert sol.licenseKeyFormatting("2-5g-3-J", 2) == "2-5G-3J"
    print("OK")
