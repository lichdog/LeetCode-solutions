"""
Check whether a comma-separated preorder string encodes a valid binary tree.
Approach: count open slots, starting with one; each token fills a slot and a real node opens two more, never letting slots go negative and ending at zero.
Time: O(n). Space: O(1).
"""


class Solution:
    def isValidSerialization(self, preorder: str) -> bool:
        slots = 1
        for token in preorder.split(","):
            if slots == 0:
                return False
            slots -= 1
            if token != "#":
                slots += 2
        return slots == 0


if __name__ == "__main__":
    sol = Solution()
    assert sol.isValidSerialization("9,3,4,#,#,1,#,#,2,#,6,#,#") is True
    assert sol.isValidSerialization("1,#") is False
    assert sol.isValidSerialization("9,#,#,1") is False
    print("OK")
