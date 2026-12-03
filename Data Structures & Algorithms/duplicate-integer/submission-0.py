class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numsMap = defaultdict(int)
        for num in nums:
            numsMap[num] = 1 + numsMap[num]
            if numsMap[num] > 1:
                return True
        return False

'''
nums = [1, 2, 1, 3, 3, 1]
numsMap = {1: 3, 2: 1, 3: 2}

'''