class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp = {}
        for i in range(len(nums)):
            mp[nums[i]] = i

        for val1, val2 in operations:
            prevVal = mp[val1]
            del mp[val1]
            mp[val2] = prevVal
        
        for key, val in mp.items():
            nums[val] = key
        
        return nums
