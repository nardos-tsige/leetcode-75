class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        #here, strings must share a repeating pattern, if not...no divisor exists
        if str1 + str2 != str2 + str1:
            return ""
        a = len(str1)
        b = len(str2)
        #euclidean algorithm to calculate GCD
        while b:
            a, b = b, a % b
        return str1[:a]
