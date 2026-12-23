"""
Summary: Replace each word in a sentence by the shortest dictionary root that
is a prefix of it, if any.
Approach: Build a trie of roots; walk each word through it and stop at the
first root ending.
Time: O(total characters). Space: O(total root characters).
"""
from typing import List


class Solution:
    def replaceWords(self, dictionary: List[str], sentence: str) -> str:
        trie = {}
        for root in dictionary:
            node = trie
            for ch in root:
                node = node.setdefault(ch, {})
            node["#"] = True

        def shorten(word):
            node = trie
            for i, ch in enumerate(word):
                if ch not in node:
                    return word
                node = node[ch]
                if "#" in node:
                    return word[:i + 1]
            return word

        return " ".join(shorten(word) for word in sentence.split(" "))


if __name__ == "__main__":
    s = Solution()
    assert s.replaceWords(["cat", "bat", "rat"],
                          "the cattle was rattled by the battery") == \
        "the cat was rat by the bat"
    assert s.replaceWords(["a", "b", "c"],
                          "aadsfasf absbs bbab cadsfafs") == "a a b c"
    print("OK")
