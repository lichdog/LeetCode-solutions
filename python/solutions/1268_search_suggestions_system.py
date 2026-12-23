"""
As each character of the search word is typed, suggest up to three
products (lexicographically smallest) having the typed prefix.
Approach: sort the products once; for each prefix binary-search the
first product with that prefix and take the next few that still match.
Time: O(p log p + len(word) * log p). Space: O(p).
"""
from bisect import bisect_left
from typing import List


class Solution:
    def suggestedProducts(self, products: List[str],
                          searchWord: str) -> List[List[str]]:
        products = sorted(products)
        ans = []
        prefix = ""
        for ch in searchWord:
            prefix += ch
            start = bisect_left(products, prefix)
            suggestions = []
            for product in products[start:start + 3]:
                if product.startswith(prefix):
                    suggestions.append(product)
            ans.append(suggestions)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.suggestedProducts(
        ["mobile", "mouse", "moneypot", "monitor", "mousepad"],
        "mouse") == [["mobile", "moneypot", "monitor"],
                     ["mobile", "moneypot", "monitor"],
                     ["mouse", "mousepad"],
                     ["mouse", "mousepad"],
                     ["mouse", "mousepad"]]
    assert sol.suggestedProducts(["havana"], "tatiana") == [[]] * 7
    print("OK")
