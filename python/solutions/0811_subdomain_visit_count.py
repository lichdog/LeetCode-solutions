"""
Given visit counts for domains, total visits for every subdomain.
Approach: add each count to every dot-suffix of its domain.
Time: O(total length). Space: O(subdomains).
"""
from typing import List
from collections import Counter


class Solution:
    def subdomainVisits(self, cpdomains: List[str]) -> List[str]:
        cnt = Counter()
        for entry in cpdomains:
            num, domain = entry.split()
            parts = domain.split(".")
            for i in range(len(parts)):
                cnt[".".join(parts[i:])] += int(num)
        return [f"{v} {k}" for k, v in cnt.items()]


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.subdomainVisits(["9001 discuss.leetcode.com"])) == sorted(
        ["9001 leetcode.com", "9001 discuss.leetcode.com", "9001 com"])
    got = s.subdomainVisits(["900 google.mail.com", "50 yahoo.com",
                             "1 intel.mail.com", "5 wiki.org"])
    assert sorted(got) == sorted(
        ["901 mail.com", "50 yahoo.com", "900 google.mail.com",
         "5 wiki.org", "5 org", "1 intel.mail.com", "951 com"])
    print("OK")
