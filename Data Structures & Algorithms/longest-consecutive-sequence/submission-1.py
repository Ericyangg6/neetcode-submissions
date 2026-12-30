class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return 0
        
        arr = sorted(list(set(nums)))

        counter = 1
        maxVal = 1

        for i in range(len(arr)-1):
            if arr[i] + 1 != arr[i+1]:
                counter = 1
            else:
                counter += 1
            maxVal = max(maxVal, counter)
        
        return maxVal

        