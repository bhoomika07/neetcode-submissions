class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        right = 0
        min_length = float('inf')
        total = 0

        for right in range(len(nums)):
            total+=nums[right]
            while total >= target:
                length = right-left+1
                min_length = min(length, min_length)
                total-=nums[left]
                left+=1

        
        if min_length == float('inf'):
            min_length = 0
        return min_length
        