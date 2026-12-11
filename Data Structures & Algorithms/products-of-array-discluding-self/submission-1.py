class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [0] * len(nums)
        prd = 1
        for i in range(len(nums)):
            result[i] = prd
            prd = prd * nums[i]
        prd = 1
        for i in range(len(nums)-1,-1,-1):
            result[i] = result[i] * prd
            prd = prd * nums[i]
        return result