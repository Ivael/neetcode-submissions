class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Create a new string to on hold the characters in revers order
        newStr = ""

        # we iterate over the string s 
        for c in s:
            # Check if the character is alphanumeric
            if c.isalnum():
                # If it is, add it to the newStr. And convert it to lower case
                newStr += c.lower()
        # Check if it is the exact same case when it is reversed.
        # [::-1] is the way to reverse a string in python
        return newStr == newStr[::-1]