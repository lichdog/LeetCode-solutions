"""
Minimum flips so the binary string is some 0s then some 1s.
Approach: DP tracking flips for strings ending in the 0-phase and the
1-phase.
Time: O(n). Space: O(1).
"""


class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
        zeros_phase = ones_phase = 0
        for c in s:
            ones_phase = min(zeros_phase, ones_phase) + (c == "0")
            zeros_phase += (c == "1")
        return min(zeros_phase, ones_phase)


if __name__ == "__main__":
    s = Solution()
    assert s.minFlipsMonoIncr("00110") == 1
    assert s.minFlipsMonoIncr("010110") == 2
    assert s.minFlipsMonoIncr("00011000") == 2
    print("OK")
