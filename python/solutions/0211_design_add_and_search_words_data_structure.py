"""
211. Design Add and Search Words Data Structure (Medium) - Trie
Summary: Add words; search patterns where '.' matches any letter.
Approach: Trie of dict-children nodes; search recurses, branching over
all children on '.', following the exact child otherwise.
Complexity: add O(L); search O(L) typical, O(nodes) worst with dots.
"""

class _Node:
    __slots__ = ("children", "is_end")
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:
    def __init__(self):
        self.root = _Node()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, _Node())
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(node, i):
            if i == len(word):
                return node.is_end
            ch = word[i]
            if ch == ".":
                return any(dfs(child, i + 1) for child in node.children.values())
            child = node.children.get(ch)
            return child is not None and dfs(child, i + 1)
        return dfs(self.root, 0)

if __name__ == "__main__":
    w = WordDictionary()
    for word in ("bad", "dad", "mad"):
        w.addWord(word)
    assert w.search("pad") is False
    assert w.search("bad") is True
    assert w.search(".ad") is True
    assert w.search("b..") is True
    print("OK")
