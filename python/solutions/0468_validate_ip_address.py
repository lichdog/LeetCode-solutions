"""
Classify a string as a valid IPv4 address, IPv6 address, or neither.
Approach: split on the separator; IPv4 needs four decimal octets without
leading zeros, IPv6 eight groups of one to four hex digits.
Time: O(n). Space: O(n).
"""
import string


class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        if "." in queryIP:
            parts = queryIP.split(".")
            if len(parts) == 4 and all(
                    part.isdigit() and str(int(part)) == part
                    and int(part) <= 255 for part in parts):
                return "IPv4"
            return "Neither"
        if ":" in queryIP:
            parts = queryIP.split(":")
            hexdigits = set(string.hexdigits)
            if len(parts) == 8 and all(
                    1 <= len(part) <= 4 and set(part) <= hexdigits
                    for part in parts):
                return "IPv6"
            return "Neither"
        return "Neither"


if __name__ == "__main__":
    sol = Solution()
    assert sol.validIPAddress("172.16.254.1") == "IPv4"
    assert sol.validIPAddress(
        "2001:0db8:85a3:0:0:8A2E:0370:7334") == "IPv6"
    assert sol.validIPAddress("256.256.256.256") == "Neither"
    print("OK")
