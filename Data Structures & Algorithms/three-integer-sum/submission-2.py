class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        arr = []
        nums.sort()

        for i in range(len(nums)):

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            j = len(nums) - 1
            k = i + 1

            while k < j:
                if nums[i] + nums[j] + nums[k] == 0:
                    triplet = [nums[i], nums[k], nums[j]]
                    arr.append(triplet)
                    j = j - 1
                    k = k + 1
                    while k < j and nums[k] == nums[k-1]:
                        k = k + 1
                    while k < j and nums[j] == nums[j + 1]:
                        j = j - 1
                elif nums[i] + nums[j] + nums[k] > 0:
                    j = j - 1
                else:
                    k = k + 1
        return arr
