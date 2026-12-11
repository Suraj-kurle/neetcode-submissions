class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        ind1 = 0
        ind2 = 0
        i = 0
        j = len(numbers) - 1

        while i < j:
            if numbers[i] + numbers[j] == target:
                ind1 = i
                ind2 = j
                return [ind1+1, ind2+1]
            elif numbers[i] + numbers[j] > target:
                j = j - 1
            else:
                i = i + 1
        
        