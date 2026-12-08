from typing import List
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        currSum = 0
        n = len(nums)
        totalSum = sum(nums)
        ans = 0
        minAvgDiff = float('inf')

        for i in range(n):
            if minAvgDiff == 0:
                break
            currSum += nums[i]
            avg1 = currSum//(i+1)
            avg2 = (totalSum - currSum)//(n-i-1) if n-i-1 > 0 else 0
            if abs(avg1-avg2) < minAvgDiff:
                minAvgDiff = abs(avg1-avg2)
                ans = i
        
        return ans


