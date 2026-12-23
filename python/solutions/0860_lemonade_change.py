"""
Sell lemonade for $5, giving change from earlier bills; can every
customer be served?
Approach: greedily hand back a $10+$5 before three $5s for a $20.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        five = ten = 0
        for b in bills:
            if b == 5:
                five += 1
            elif b == 10:
                if five == 0:
                    return False
                five -= 1; ten += 1
            else:
                if ten and five:
                    ten -= 1; five -= 1
                elif five >= 3:
                    five -= 3
                else:
                    return False
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.lemonadeChange([5,5,5,10,20]) is True
    assert s.lemonadeChange([5,5,10,10,20]) is False
    print("OK")
