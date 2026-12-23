"""
All times a binary watch (4 hour LEDs, 6 minute LEDs) can show with a given
number of LEDs lit.
Approach: try every valid hour/minute pair and keep those whose bit counts
add up to the requested number.
Time: O(1). Space: O(1) besides the output.
"""
from typing import List


class Solution:
    def readBinaryWatch(self, turnedOn: int) -> List[str]:
        out = []
        for hour in range(12):
            for minute in range(60):
                if bin(hour).count("1") + bin(minute).count("1") == turnedOn:
                    out.append(f"{hour}:{minute:02d}")
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.readBinaryWatch(1) == [
        "0:01", "0:02", "0:04", "0:08", "0:16", "0:32",
        "1:00", "2:00", "4:00", "8:00"]
    assert sol.readBinaryWatch(9) == []
    print("OK")
