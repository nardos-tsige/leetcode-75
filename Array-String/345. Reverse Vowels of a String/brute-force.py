class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set('aeiouAEIOU')
        vowel_list = []
        for i in s:
            if i in vowels:
                vowel_list.append(i)
        vowel_list.reverse()
        result = []
        idx = 0
        for i in s:
            if i in vowels:
                result.append(vowel_list[idx])
                idx += 1
            else:
                result.append(i)
        return ''.join(result)
