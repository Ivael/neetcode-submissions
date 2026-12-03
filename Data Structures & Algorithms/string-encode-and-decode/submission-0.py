class Solution:

    def encode(self, strs: List[str]) -> str:
        # intialize an empty string to hold the encoded result
        encoded_string = ""
        # Append the length of the string, with a delimiter '#', and the string itself
        for s in strs:
            encoded_string += str(len(s)) + "#" + s
        return encoded_string

    def decode(self, s: str) -> List[str]:
        # initialize an empty string to hold the decoded result
        decoded_string = []
        # initialize i for position index in the encoded string 
        i = 0
        # we will do a while loop to iterate over the string
        while i < len(s):
            # find the position of #
            j = s.find('#', i)
            # we extract the length
            length = int(s[i:j])
            # we extract the string using the length
            decoded_string.append(s[j + 1:j + 1 + length])
            # Move the index to the end of the string
            i = j + 1 + length
        return decoded_string
   