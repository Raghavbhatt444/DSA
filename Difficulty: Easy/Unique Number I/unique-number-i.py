class Solution:
    def findUnique(self, arr):
        result = 0
        
        for nums in arr:
            result ^= nums
            
        return result