"""
Count distinct delivered email addresses: dots in the local part are
ignored and everything after '+' there is dropped.
Approach: normalise each address and count the set.
Time: O(total length). Space: O(total length).
"""
from typing import List


class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        seen = set()
        for e in emails:
            local, domain = e.split("@")
            local = local.split("+")[0].replace(".", "")
            seen.add(local + "@" + domain)
        return len(seen)


if __name__ == "__main__":
    s = Solution()
    assert s.numUniqueEmails(
        ["test.email+alex@leetcode.com",
         "test.e.mail+bob.cathy@leetcode.com",
         "testemail+david@lee.tcode.com"]) == 2
    assert s.numUniqueEmails(
        ["a@leetcode.com","b@leetcode.com","c@leetcode.com"]) == 3
    print("OK")
