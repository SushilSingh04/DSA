from typing import List

class Solution:
    def resultingString(self, s: str) -> str:
        # e d c b
        st = [s[0]]
        
        for i in range(1, len(s)):
            if st: topCh = st[-1]
            if st and (ord(s[i])-97) % 26 in ((ord(topCh) - 97 +1) % 26, (ord(topCh) - 97 -1) % 26):
                st.pop()
            else:
                st.append(s[i])
        
        return ''.join(st)
