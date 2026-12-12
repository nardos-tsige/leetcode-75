class Solution:
    def removeStars(self, s: str) -> str:
        res = s
        while '*' in res:
            star_idx = res.find('*')
            res = res[:star_idx - 1] + res[star_idx + 1:]
        return res
