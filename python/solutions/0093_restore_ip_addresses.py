"""
Insert three dots into a digit string to form every valid IPv4 address.
Approach: backtrack over four segments of length 1-3, rejecting leading zeros and values over 255.
Time: O(1) bounded search. Space: O(1) besides output.
"""
from typing import List


class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        res, parts = [], []

        def backtrack(start):
            if len(parts) == 4:
                if start == len(s):
                    res.append(".".join(parts))
                return
            for length in (1, 2, 3):
                end = start + length
                if end > len(s):
                    break
                seg = s[start:end]
                if (length > 1 and seg[0] == "0") or int(seg) > 255:
                    continue
                parts.append(seg)
                backtrack(end)
                parts.pop()

        backtrack(0)
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.restoreIpAddresses("25525511135")) == sorted(["255.255.11.135", "255.255.111.35"])
    assert sol.restoreIpAddresses("0000") == ["0.0.0.0"]
    assert sorted(sol.restoreIpAddresses("101023")) == sorted(["1.0.10.23", "1.0.102.3", "10.1.0.23", "10.10.2.3", "101.0.2.3"])
    print("OK")
