class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        minimum=min(len(str1), len(str2))
        for i in range(minimum, 0, -1):
            candidate = str1[:i]
            if len(str1) % i == 0 and len(str2) % i == 0:
                if candidate * (len(str1) // i) == str1 and candidate * (len(str2) // i) == str2:
                    return candidate

        return ""
