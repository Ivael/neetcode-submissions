class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numMaps = defaultdict(int)
        for num in nums:
            numMaps[num] = 1 + numMaps[num]
            if numMaps[num] > 1:
                return True
        return False
        
