class Solution:
	def countOddEven(self, arr):
		even = 0 
		odd = 0 
		
		for num in arr:
		    
		    if num % 2 == 0:
		        even += 1 
		    
		    else:
		        odd += 1
		    
        return [odd,even]