"""
Whether every integer from 1 to n appears as a binary substring of s.
Approach: collect values of all substrings up to the bit length of n, then check coverage.
Time: O(|s| log n). Space: O(n).
"""


class Solution:
    def queryString(self, s: str, n: int) -> bool:
        width = n.bit_length()
        found = set()
        for length in range(1, width + 1):
            for i in range(len(s) - length + 1):
                if s[i] == '1':
                    value = int(s[i:i + length], 2)
                    if value <= n:
                        found.add(value)
        return len(found) == n


if __name__ == "__main__":
    sol = Solution()
    assert sol.queryString("0110", 3) is True
    assert sol.queryString("0110", 4) is False
    print("OK")
