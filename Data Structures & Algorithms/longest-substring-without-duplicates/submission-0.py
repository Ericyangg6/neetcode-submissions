class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        charSet = set()
        maxSubstring = 0
        left = right = 0

        while right < len(s):
            while s[right] in charSet:
                charSet.remove(s[left])
                left += 1
            
            charSet.add(s[right])
            maxSubstring = max(maxSubstring, right - left + 1)
            right += 1
        return maxSubstring
        