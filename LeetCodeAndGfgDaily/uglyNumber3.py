import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def cntUglyNum(num):
            total = num//a + num//b + num//c
            ab = a*b//math.gcd(a,b)
            bc = b*c//math.gcd(b,c)
            ca = c*a//math.gcd(c,a)

            abc = a*bc//math.gcd(a,bc)

            return total - (num//ab + num//bc + num//ca) + num//abc

        # print(cntUglyNum(10))
        low = 1
        high = 2*(10**9)

        while low <= high:
            mid = (low + high)//2
            cnt = cntUglyNum(mid)
            if cnt == n:
                if mid % a == 0 or mid % b == 0 or mid % c == 0:
                    return mid
                high = mid-1
            elif cnt < n:
                low = mid+1
            else:
                high = mid-1
        
        return 0