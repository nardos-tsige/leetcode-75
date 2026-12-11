class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set('aeiou')
        max_vowels = 0
        for i in range(len(s) - k + 1):
            current_count = 0
            for j in range(i, i + k):
                if s[j] in vowels:
                    current_count += 1
            max_vowels = max(max_vowels, current_count)
        return max_vowels
