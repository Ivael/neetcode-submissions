class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # I will create a set and store to the store the element of the array
        numSet = set()
        # I will iterate over the array to check if the element are in the set
        for num in nums:
            # If the the elements are already found in the array I will retun True
            if num in numSet:
                return True
            numSet.add(num)
        # If no element in the array duplicate, I will return False
        return False