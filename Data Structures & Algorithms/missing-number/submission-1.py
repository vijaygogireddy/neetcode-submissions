class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        
        # O(1) space
        return sum(range(n+1)) - sum(nums)

        # O(n) space
        return (set(range(n+1)) - set(nums)).pop()