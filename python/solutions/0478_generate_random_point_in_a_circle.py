"""
Uniformly random point inside a given circle.
Approach: pick a uniform angle and a radius scaled by sqrt of a uniform
variate, which compensates for area growing with radius.
Time: O(1) per point. Space: O(1).
"""
import math
import random
from typing import List


class Solution:
    def __init__(self, radius: float, x_center: float, y_center: float):
        self.radius = radius
        self.x = x_center
        self.y = y_center

    def randPoint(self) -> List[float]:
        angle = random.uniform(0, 2 * math.pi)
        r = self.radius * math.sqrt(random.random())
        return [self.x + r * math.cos(angle), self.y + r * math.sin(angle)]


if __name__ == "__main__":
    sol = Solution(1.0, 0.0, 0.0)
    for _ in range(200):
        x, y = sol.randPoint()
        assert x * x + y * y <= 1.0 + 1e-9
    print("OK")
