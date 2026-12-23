"""
A binary tree was contaminated by setting every value to -1; the true
values follow root 0, left child 2x+1, right child 2x+2. Support find
queries for a value.
Approach: walk the tree once computing true values and store them in a
set; find is then a set lookup.
Time: O(n) build, O(1) find. Space: O(n).
"""
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(vals):
    if not vals:
        return None
    root = TreeNode(vals[0])
    q = deque([root])
    i = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            q.append(node.right)
        i += 1
    return root


class FindElements:
    def __init__(self, root: TreeNode):
        self.values = set()
        stack = [(root, 0)]
        while stack:
            node, value = stack.pop()
            if node is None:
                continue
            self.values.add(value)
            stack.append((node.left, 2 * value + 1))
            stack.append((node.right, 2 * value + 2))

    def find(self, target: int) -> bool:
        return target in self.values


if __name__ == "__main__":
    finder = FindElements(build_tree([-1, None, -1]))
    assert finder.find(1) is False
    assert finder.find(2) is True
    finder = FindElements(build_tree([-1, -1, -1, -1, -1]))
    assert finder.find(1) is True
    assert finder.find(3) is True
    assert finder.find(5) is False
    finder = FindElements(build_tree([-1, None, -1, -1, None, -1]))
    assert finder.find(2) is True
    assert finder.find(3) is False
    assert finder.find(4) is False
    assert finder.find(5) is True
    print("OK")
