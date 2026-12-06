class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res = len(nums) # get last index
        
        for idx, num in enumerate(nums):
            res = res ^ idx ^ num

        return res

        
        
        
        n = len(nums)
        # O(1) space
        return sum(range(n+1)) - sum(nums)
        return (n * (n+1)) // 2 - sum(nums)
        

        # O(n) space
        return (set(range(n+1)) - set(nums)).pop()