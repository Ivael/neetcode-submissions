class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # We can use python's Counter built-in collection module to check the occurence of each strings 
        # and compare them
        #return Counter(s) == Counter(t)

        # We can also use Python's sorted for function to sort and compare the strings
        #return sorted(s) == sorted(t)

        # if the the lenght of the strings are not equal, they are not anagrams
        if len(s) != len(t):
            return False
        # We will create a dictionary to count the occurence of the first string 
        char_count = {}
        # We will count the occurence of each character in the first string 
        for char in s:
            char_count[char] = char_count.get(char, 0) + 1
        # Decrease the count for each character for in the second string 
        for char in t:
            if char not in char_count:
                return False
            # decrese the occurence of that character in the dictionary
            char_count[char] -= 1
            # If a specific character is not fount anynore in s but in t, Not anagrams
            if char_count[char] < 0:
                return False
        return True
        