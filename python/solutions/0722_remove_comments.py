"""
Strip // and /* */ comments from source lines, joining across lines.
Approach: scan joined text with in-block state, rebuild lines.
Time: O(n). Space: O(n).
"""
from typing import List
class Solution:
    def removeComments(self, source: List[str]) -> List[str]:
        out=[]; cur=""; i=0; text="\n".join(source); block=False
        while i<len(text):
            if block:
                if text[i:i+2]=="*/": block=False; i+=2
                else: i+=1
            elif text[i:i+2]=="/*": block=True; i+=2
            elif text[i:i+2]=="//":
                while i<len(text) and text[i]!="\n": i+=1
            elif text[i]=="\n": out.append(cur); cur=""; i+=1
            else: cur+=text[i]; i+=1
        out.append(cur)
        return [line for line in out if line]
if __name__=="__main__":
    s=Solution()
    src=["/*Test program */","int main()","{ ","  // variable declaration ","int a, b, c;","/* This is a test","   multiline  ","   comment for ","   testing */","a = b + c;","}"]
    assert s.removeComments(src)==["int main()","{ ","  ","int a, b, c;","a = b + c;","}"]
    assert s.removeComments(["a/*comment","line","more_comment*/b"])==["ab"]
    print("OK")
