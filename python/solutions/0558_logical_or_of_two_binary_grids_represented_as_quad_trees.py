"""
Summary: Logical OR of two binary grids represented as quad-trees.
Approach: Recurse on quadrants; a leaf True node absorbs the other tree, a
leaf False node yields the other tree, and equal leaf children collapse.
Time: O(number of visited nodes). Space: O(h).
"""
from typing import Optional


class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None,
                 bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight


class Solution:
    def intersect(self, quadTree1: "Node", quadTree2: "Node") -> "Node":
        if quadTree1.isLeaf:
            return quadTree1 if quadTree1.val else quadTree2
        if quadTree2.isLeaf:
            return quadTree2 if quadTree2.val else quadTree1
        tl = self.intersect(quadTree1.topLeft, quadTree2.topLeft)
        tr = self.intersect(quadTree1.topRight, quadTree2.topRight)
        bl = self.intersect(quadTree1.bottomLeft, quadTree2.bottomLeft)
        br = self.intersect(quadTree1.bottomRight, quadTree2.bottomRight)
        kids = (tl, tr, bl, br)
        if all(k.isLeaf for k in kids) and len({k.val for k in kids}) == 1:
            return Node(tl.val, True)
        return Node(True, False, tl, tr, bl, br)


if __name__ == "__main__":
    s = Solution()

    def leaf(v):
        return Node(v, True)

    # Two complementary quad-trees whose OR is uniformly true.
    t1 = Node(True, False, leaf(True), leaf(True), leaf(True),
              Node(False, False, leaf(True), leaf(False), leaf(True), leaf(False)))
    t2 = Node(True, False, leaf(True), leaf(True),
              Node(False, False, leaf(False), leaf(False), leaf(False), leaf(False)),
              Node(False, False, leaf(True), leaf(True), leaf(True), leaf(True)))
    merged = s.intersect(t1, t2)
    assert merged.isLeaf and merged.val is True
    # All-zero OR all-one gives an all-one leaf.
    assert s.intersect(leaf(False), leaf(True)).val is True
    print("OK")
