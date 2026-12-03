class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # We will create a dictionary to count the occurence of each numbers in the array
        frequency = {}

        # We iterate over the nums and check if the number appears more than once
        # We increment the count in the dictionary if it does 
        for num in nums:
            if num in frequency:
                frequency[num] += 1
            else:
                frequency[num] = 1
        # We will sort the frequency in of numbers in decending order
        sorted_items = sorted(frequency.items(), key=lambda item: item[1], reverse=True)

        # We will extract the top frequent element
        top_k_element = [item[0] for item in sorted_items[:k]]

        return top_k_element
        