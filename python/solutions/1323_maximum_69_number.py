"""
Change at most one digit 6 to 9 to maximise the number.
Approach: flip the first (leftmost) 6.
Time: O(digits). Space: O(digits).
"""


class Solution:
    def maximum69Number(self, num: int) -> int:
        return int(str(num).replace("6", "9", 1))


if __name__ == "__main__":
    s = Solution()
    assert s.maximum69Number(9669) == 9969
    assert s.maximum69Number(9996) == 9999
    assert s.maximum69Number(9999) == 9999
    print("OK")
