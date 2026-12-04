class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # ["bat","bag","bank","band"]
        prefix = []
        for i in range(len(strs[0])): # 3
            for j, w in enumerate(strs):
                if not w or i >= len(w) or i >= len(strs[j - 1]) or strs[j][i] != strs[j - 1][i]:
                    return "".join(prefix)
            prefix.append(strs[0][i])
        return "".join(prefix)
'''
["bat","bag","bank","band"]
i = 0, check each word[x][i]
all matches => add to prefix
bat
bag
bank
band
'''