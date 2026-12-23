"""
Summary: Buy exact quantities of items at individual prices or via special
offers (bundles), minimising total cost.
Approach: Memoised DFS over the remaining-needs tuple: pay individually, or
apply any offer that fits and recurse.
Time: O(product of needs * offers). Space: O(product of needs).
"""
from functools import lru_cache
from typing import List


class Solution:
    def shoppingOffers(self, price: List[int], special: List[List[int]],
                       needs: List[int]) -> int:
        offers = [tuple(o) for o in special]

        @lru_cache(maxsize=None)
        def dp(state):
            best = sum(p * need for p, need in zip(price, state))
            for offer in offers:
                if all(offer[i] <= state[i] for i in range(len(state))):
                    nxt = tuple(state[i] - offer[i] for i in range(len(state)))
                    best = min(best, offer[-1] + dp(nxt))
            return best

        return dp(tuple(needs))


if __name__ == "__main__":
    s = Solution()
    assert s.shoppingOffers([2, 5], [[3, 0, 5], [1, 2, 10]], [3, 2]) == 14
    assert s.shoppingOffers([2, 3, 4], [[1, 1, 0, 4], [2, 2, 1, 9]],
                            [1, 2, 1]) == 11
    print("OK")
