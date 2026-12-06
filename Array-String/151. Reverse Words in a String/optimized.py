class Solution:
    def reverseWords(self, s: str) -> str:
        #split the string into words(it automatically removes extra spaces)
        words = s.split()
        words.reverse()
        return " ".join(words)
