class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        n = len(s)
        if n == 0:
            return 0
        dict = {}

        left = right = 0
        res = 0

        while right < n:

            dict[s[right]] = 1 + dict.get(s[right], 0)

            if (right - left + 1) - max(dict.values()) > k:
                dict[s[left]] -= 1
                left += 1
            else:
                res = max(res, right - left + 1)

            right += 1

        return res



    