"""
Translate to Goat Latin: vowel-initial words gain "ma"; consonant-initial
words move their first letter to the end plus "ma"; then append 'a'
repeated by word position.
Approach: apply the rules word by word.
Time: O(n). Space: O(n).
"""


class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        out = []
        for i, w in enumerate(sentence.split(), 1):
            w = w + "ma" if w[0].lower() in "aeiou" else w[1:] + w[0] + "ma"
            out.append(w + "a"*i)
        return " ".join(out)


if __name__ == "__main__":
    s = Solution()
    assert s.toGoatLatin("I speak Goat Latin") == \
        "Imaa peaksmaaa oatGmaaaa atinLmaaaaa"
    assert s.toGoatLatin("The quick brown fox jumped over the lazy dog") == \
        ("heTmaa uickqmaaa rownbmaaaa oxfmaaaaa umpedjmaaaaaa "
         "overmaaaaaaa hetmaaaaaaaa azylmaaaaaaaaa ogdmaaaaaaaaaa")
    print("OK")
