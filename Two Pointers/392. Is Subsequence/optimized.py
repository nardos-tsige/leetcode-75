class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0#pointer for s
        j = 0# for t
        while i < len(s) and j < len(t):
            if s[i] == t[j]:
                i += 1 #found a match, move to the next char in s
            j += 1 #always move to next char in t(it contains extra chars in the middle)
        return i == len(s)
