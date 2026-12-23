"""
Bottles you can drink when numExchange empty bottles buy one full bottle.
Approach: simulate exchanges, keeping leftover empties.
Time: O(numBottles / numExchange). Space: O(1).
"""


class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        drunk = empty = numBottles
        while empty >= numExchange:
            new = empty // numExchange
            drunk += new
            empty = empty % numExchange + new
        return drunk


if __name__ == "__main__":
    s = Solution()
    assert s.numWaterBottles(9, 3) == 13
    assert s.numWaterBottles(15, 4) == 19
    print("OK")
