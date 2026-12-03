class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # We have to check every combination of 2 element in the array
        # so if we have [1,2,3,4], we take the firt index (1) of the array and 
        # we check every combination to see if we can get the target  

        # we will create a dictionary where the indexes of the number are stored
        indexMap = {}

        # We will iterate over the list of numbers 
        # we will use enumerate to get both the index and the number at the index
        for i, n in enumerate(nums):
            # we calculate the compliment that will sum with the current number to reach the target
            compliment =  target - n
            # check if th compliment is already in our dictionary
            if compliment in indexMap:
                # if it is, return the indices of the current number and its compliment indices
                return [indexMap[compliment], i]
            indexMap[n] = i
        # no solution are found we return empty array
        return []

