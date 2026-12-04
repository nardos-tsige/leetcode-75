class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = []
        n = len(word1)
        m = len(word2)
        k = max(n,m)#iterate through the longer string to ensure all characters are processed
        for i in range(k):
            if i < n:
                result.append(word1[i])
            if i < m:
                result.append(word2[i])

        return "".join(result)#finally, join the collected characters into the final string
