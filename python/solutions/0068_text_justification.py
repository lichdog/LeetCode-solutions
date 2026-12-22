"""
Pack words into lines of fixed width, fully justifying all but the last.
Approach: greedily take words per line; spread leftover spaces evenly
across gaps (earlier gaps get the remainder); last/single-word lines are
left-justified and padded.
Time O(total chars), Space O(line width).
"""
from typing import List
class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        lines=[]; i=0; n=len(words)
        while i<n:
            j=i; width=len(words[i])
            while j+1<n and width+1+len(words[j+1])<=maxWidth:
                j+=1; width+=1+len(words[j])
            chunk=words[i:j+1]
            if j==n-1 or len(chunk)==1:
                lines.append(" ".join(chunk).ljust(maxWidth))
            else:
                gaps=len(chunk)-1
                spaces=maxWidth-sum(len(w) for w in chunk)
                base,extra=divmod(spaces,gaps)
                line=chunk[0]
                for idx,w in enumerate(chunk[1:]):
                    line+=" "*(base+(1 if idx<extra else 0))+w
                lines.append(line)
            i=j+1
        return lines
if __name__ == "__main__":
    s=Solution()
    assert s.fullJustify(["This","is","an","example","of","text","justification."],16)==[
        "This    is    an","example  of text","justification.  "]
    assert s.fullJustify(["What","must","be","acknowledgment","shall","be"],16)==[
        "What   must   be","acknowledgment  ","shall be        "]
    assert s.fullJustify(["Science","is","what","we","understand","well","enough","to","explain",
        "to","a","computer.","Art","is","everything","else","we","do"],20)==[
        "Science  is  what we","understand      well","enough to explain to",
        "a  computer.  Art is","everything  else  we","do                  "]
    print("OK")
