class Solution:
    def countFreq(self, arr):
        
        dictionary = {}
        
        for num in arr:
            dictionary[num] = dictionary.get(num,0) + 1
            
        result = []
        
        for key,value in dictionary.items():
            result.append([key,value])
            
        return result