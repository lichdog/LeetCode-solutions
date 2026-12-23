"""
Answer many queries asking for the XOR of arr[l..r].
Approach: prefix XORs; a range XOR is pref[r+1] ^ pref[l].
Time: O(n + q). Space: O(n).
"""
from typing import List


class Solution:
    def xorQueries(self, arr: List[int], queries: List[List[int]]) -> List[int]:
        pref = [0]
        for x in arr:
            pref.append(pref[-1] ^ x)
        return [pref[r + 1] ^ pref[l] for l, r in queries]


if __name__ == "__main__":
    s = Solution()
    assert s.xorQueries([1, 3, 4, 8], [[0, 1], [1, 2], [0, 3], [3, 3]]) == [2, 7, 14, 8]
    assert s.xorQueries([4, 8, 2, 10], [[2, 3], [1, 3], [0, 0], [0, 3]]) == [8, 0, 4, 4]
    print("OK")
