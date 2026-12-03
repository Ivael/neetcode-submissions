class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # create a dictionary that will hold the anagrams
        anagrams = {}

        # Iterate throught each string in the input list
        for s in strs:
            # sort the string and create key  that represent the anagrams
            sorted_str = ''.join(sorted(s))

            # If the sorted string is not in the dictionary, add in the empty list 
            if sorted_str not in anagrams:
                anagrams[sorted_str]=[]

            # Append the original, string to the list corresponding to its sorted key 
            anagrams[sorted_str].append(s)

        # Return the values of the dictionary  as list of lists
        return list(anagrams.values())