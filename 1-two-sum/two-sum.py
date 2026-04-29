class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictonary = {}
        
        for i in range(len(nums)):
            need = (target - nums[i])

            if need in dictonary:
                return[dictonary[need],i]
            
            dictonary[nums[i]] = i