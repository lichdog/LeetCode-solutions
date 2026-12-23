"""
Group strings equivalent under swapping same-parity positions.
Approach: canonical key is the sorted even-index and odd-index letters.
Time: O(total length log length). Space: O(total length).
"""
from typing import List


class Solution:
    def numSpecialEquivGroups(self, words: List[str]) -> int:
        keys = {("".join(sorted(w[::2])), "".join(sorted(w[1::2])))
                for w in words}
        return len(keys)


if __name__ == "__main__":
    s = Solution()
    assert s.numSpecialEquivGroups(
        ["abcd","cdab","cbad","xyzz","zzxy","zzyx"]) == 3
    assert s.numSpecialEquivGroups(
        ["abc","acb","bac","bca","cab","cba"]) == 3
    print("OK")
