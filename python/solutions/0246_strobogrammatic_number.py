"""
Whether a digit string looks the same rotated 180 degrees.
Approach: two pointers from both ends; each pair must be a digit
and its rotated counterpart (0, 1, 8 self-mirror; 6 and 9 swap).
Time: O(n). Space: O(1).
"""


class Solution:
    def isStrobogrammatic(self, num: str) -> bool:
        mirror = {"0": "0", "1": "1", "6": "9", "8": "8", "9": "6"}
        left, right = 0, len(num) - 1
        while left <= right:
            if mirror.get(num[left]) != num[right]:
                return False
            left += 1
            right -= 1
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.isStrobogrammatic("69") is True
    assert sol.isStrobogrammatic("88") is True
    assert sol.isStrobogrammatic("962") is False
    print("OK")
