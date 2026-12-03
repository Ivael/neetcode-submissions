class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # We have to check every combination of 2 element in the array
        # so if we have [1,2,3,4], we take the firt index (1) of the array and 
        # we check every combination to see if we can get the target  

        # We will create a dictionary to store the indices of the nums
        indexMap = {}

        # We will iterate of the array
        # We will enumerate it to get both the index and the number at that index
        for i, n in enumerate(nums):
            # we will calculate the compliment that will sum with the current number to reach the target
            compliment = target - n
            # if we have the compliment in the dictionary, we retun its indices
            if compliment in indexMap:
                return [indexMap[compliment], i]
            indexMap[n] = i
        return []


