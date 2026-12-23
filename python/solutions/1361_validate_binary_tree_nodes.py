"""
Whether the given left/right child arrays form exactly one binary tree.
Approach: the root is the node with no parent; check there is one and that
a traversal from it reaches every node exactly once.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def validateBinaryTreeNodes(self, n: int, leftChild: List[int], rightChild: List[int]) -> bool:
        has_parent = [False] * n
        for c in leftChild + rightChild:
            if c != -1:
                if has_parent[c]:
                    return False
                has_parent[c] = True
        roots = [i for i in range(n) if not has_parent[i]]
        if len(roots) != 1:
            return False
        seen, stack = set(), roots[:]
        while stack:
            node = stack.pop()
            if node in seen:
                return False
            seen.add(node)
            for c in (leftChild[node], rightChild[node]):
                if c != -1:
                    stack.append(c)
        return len(seen) == n


if __name__ == "__main__":
    s = Solution()
    assert s.validateBinaryTreeNodes(4, [1, -1, 3, -1], [2, -1, -1, -1]) is True
    assert s.validateBinaryTreeNodes(4, [1, -1, 3, -1], [2, 3, -1, -1]) is False
    assert s.validateBinaryTreeNodes(2, [1, 0], [-1, -1]) is False
    assert s.validateBinaryTreeNodes(6, [1, -1, -1, 4, -1, -1], [2, -1, -1, 5, -1, -1]) is False
    print("OK")
