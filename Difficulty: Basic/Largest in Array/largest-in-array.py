class Solution:
    def largest(self, arr):
 
        largest_element = arr[0]
        
        if len(arr) == 0:
            return "no largest element"
            
        if len(arr) == 1:
            return arr
            
        for num in arr:
            if num > largest_element:
                largest_element = num 
        return largest_element
        
