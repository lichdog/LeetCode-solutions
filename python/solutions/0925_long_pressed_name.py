"""
Could typed be name with some keys long-pressed (extra repeats)?
Approach: two pointers; each typed character must match the current
name character or repeat the previous one.
Time: O(n). Space: O(1).
"""


class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        i = 0
        for c in typed:
            if i < len(name) and c == name[i]:
                i += 1
            elif i == 0 or c != name[i-1]:
                return False
        return i == len(name)


if __name__ == "__main__":
    s = Solution()
    assert s.isLongPressedName("alex", "aaleex") is True
    assert s.isLongPressedName("saeed", "ssaaedd") is False
    assert s.isLongPressedName("leelee", "lleeelee") is True
    print("OK")
