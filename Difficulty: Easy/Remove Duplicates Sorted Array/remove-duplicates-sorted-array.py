class Solution:
    def removeDuplicates(self, arr):
        if len(arr) == 0:
            return []
            
        if len(arr) == 1:
            return arr
            
        i = 0  
        
        
        for j in range(1,len(arr)):
            
            if arr[j] != arr[i]:
                i += 1 
                arr[i] = arr[j]
                
        return arr[:i+1]