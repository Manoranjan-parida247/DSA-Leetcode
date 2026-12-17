class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs) == 1:
            return strs[0]
        
        strs.sort()

        first_word = strs[0]
        last_word = strs[-1]

        for i in range(min(len(first_word), len(last_word))):
            if first_word[i] != last_word[i]:
                return first_word[:i]

        return first_word[:min(len(first_word), len(last_word))]
        