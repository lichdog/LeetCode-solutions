"""
Summary: Common strings of two lists with the smallest sum of their indices.
Approach: Index the second list, scan the first, and keep all ties for the
minimum index sum.
Time: O(n+m). Space: O(m).
"""
from typing import List


class Solution:
    def findRestaurant(self, list1: List[str], list2: List[str]) -> List[str]:
        pos = {word: i for i, word in enumerate(list2)}
        best, ans = None, []
        for i, word in enumerate(list1):
            if word in pos:
                total = i + pos[word]
                if best is None or total < best:
                    best, ans = total, [word]
                elif total == best:
                    ans.append(word)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.findRestaurant(
        ["Shogun", "Tapioca Express", "Burger King", "KFC"],
        ["Piatti", "The Grill at Torrey Pines", "Hungry Hunter Steakhouse",
         "Shogun"]) == ["Shogun"]
    assert s.findRestaurant(["Shogun", "Tapioca Express", "Burger King", "KFC"],
                            ["KFC", "Shogun", "Burger King"]) == ["Shogun"]
    assert s.findRestaurant(["happy", "sad", "good"],
                            ["sad", "happy", "good"]) == ["happy", "sad"]
    print("OK")
