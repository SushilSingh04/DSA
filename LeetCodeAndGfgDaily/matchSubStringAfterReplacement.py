from typing import List
from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = defaultdict(list)
        for old, new in mappings:
            mp[old].append(new)

        n = len(s)
        m = len(sub)
        for i in range(n-m+1):
            j = 0
            while j < m:
                # print('j: ',j, s[i+j], sub[j])
                if s[i+j] != sub[j] and s[i+j] not in mp[sub[j]]:
                    break
                j+=1
            if j == m:
                return True
        
        return False
            
        
