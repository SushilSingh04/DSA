class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        i = 0
        n = len(hamsters)
        arr = list(hamsters)
        while i < n and hamsters[i] != 'H':
            i+=1
        
        minFood = 0
        while i < n:
            if arr[i] == '.' or arr[i] == 'F':
                i+=1
            elif i+1 < n and arr[i+1] == '.' and arr[i-1] != 'F':
                minFood += 1
                arr[i+1] = 'F'
                i+=1
            elif i-1 >= 0 and arr[i-1] == '.' or arr[i-1] == 'F':
                if arr[i-1] == '.':
                    minFood += 1
                elif arr[i-1] == 'F':
                    pass
                i+=1
            elif (i-1 >= 0 and arr[i-1] == 'H' and i+1 < n and arr[i+1] == 'H') or (i-1 < 0 or i+1 >= n):
                return -1
        
        return minFood