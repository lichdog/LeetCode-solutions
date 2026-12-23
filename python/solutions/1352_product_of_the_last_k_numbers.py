"""
Stream of numbers supporting add and product of the last k added.
Approach: prefix products, resetting after a zero; a query crossing the
last zero has product 0.
Time: O(1) per operation. Space: O(n).
"""


class ProductOfNumbers:
    def __init__(self):
        self.pref = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.pref = [1]
        else:
            self.pref.append(self.pref[-1] * num)

    def getProduct(self, k: int) -> int:
        if k >= len(self.pref):
            return 0
        return self.pref[-1] // self.pref[-1 - k]


if __name__ == "__main__":
    p = ProductOfNumbers()
    for x in [3, 0, 2, 5, 4]:
        p.add(x)
    assert p.getProduct(2) == 20
    assert p.getProduct(3) == 40
    assert p.getProduct(4) == 0
    p.add(8)
    assert p.getProduct(2) == 32
    print("OK")
