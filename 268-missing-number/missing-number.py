class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)

        visited = [0] * (n + 1)

        for num in nums:
            visited[num] = 1

        for i in range(n + 1):
            if visited[i] == 0:
                return i