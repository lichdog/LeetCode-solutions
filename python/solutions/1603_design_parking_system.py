"""
Design a parking lot with fixed numbers of big, medium, and small spots;
each arriving car takes a spot of its own size if one is still free.
Approach: keep remaining counts in a list indexed by car type and
decrement on a successful park.
Time: O(1) per operation. Space: O(1).
"""


class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        self.remaining = [0, big, medium, small]

    def addCar(self, carType: int) -> bool:
        if self.remaining[carType] == 0:
            return False
        self.remaining[carType] -= 1
        return True


if __name__ == "__main__":
    lot = ParkingSystem(1, 1, 0)
    assert lot.addCar(1) is True
    assert lot.addCar(2) is True
    assert lot.addCar(3) is False
    assert lot.addCar(1) is False
    print("OK")
