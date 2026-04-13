class Solution:
    def getMinMax(self, arr):
        if len(arr) == 0:
            return none 
            
        max_value = arr[0] 
        min_value = arr[0] 
        
        for i in range(1,len(arr)):
            if arr[i] > max_value:
                max_value = arr[i]
                
            if arr[i] < min_value:
                min_value = arr[i]
                
            
        return [min_value,max_value]