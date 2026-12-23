"""
Return the IP address with every dot replaced by "[.]".
Approach: a single string replacement.
Time: O(n). Space: O(n).
"""


class Solution:
    def defangIPaddr(self, address: str) -> str:
        return address.replace(".", "[.]")


if __name__ == "__main__":
    sol = Solution()
    assert sol.defangIPaddr("1.1.1.1") == "1[.]1[.]1[.]1"
    assert sol.defangIPaddr("255.100.50.0") == "255[.]100[.]50[.]0"
    print("OK")
