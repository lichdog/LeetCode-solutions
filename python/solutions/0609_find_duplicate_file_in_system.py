"""
Summary: Group file paths by identical content from directory listings like
root/a 1.txt(abcd) 2.txt(efgh).
Approach: Parse each entry into path and content, group paths in a dict keyed
by content, and return groups with more than one file.
Time: O(total input size). Space: O(total input size).
"""
from collections import defaultdict
from typing import List


class Solution:
    def findDuplicate(self, paths: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for entry in paths:
            parts = entry.split(" ")
            directory = parts[0]
            for file in parts[1:]:
                name, _, rest = file.partition("(")
                groups[rest[:-1]].append(directory + "/" + name)
        return [group for group in groups.values() if len(group) > 1]


if __name__ == "__main__":
    s = Solution()
    got = {frozenset(g) for g in s.findDuplicate([
        "root/a 1.txt(abcd) 2.txt(efgh)", "root/c 3.txt(abcd)",
        "root/c/d 4.txt(efgh)", "root 4.txt(efgh)"])}
    assert got == {frozenset({"root/a/1.txt", "root/c/3.txt"}),
                   frozenset({"root/a/2.txt", "root/c/d/4.txt", "root/4.txt"})}
    got2 = {frozenset(g) for g in s.findDuplicate([
        "root/a 1.txt(abcd) 2.txt(efgh)", "root/c 3.txt(abcd)",
        "root/c/d 4.txt(efgh)"])}
    assert got2 == {frozenset({"root/a/1.txt", "root/c/3.txt"}),
                    frozenset({"root/a/2.txt", "root/c/d/4.txt"})}
    print("OK")
