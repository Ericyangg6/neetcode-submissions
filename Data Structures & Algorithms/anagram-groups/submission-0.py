class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        dict = {}

        for i in range(len(strs)):
            char = [0] * 26
            
            for c in strs[i]:
                char[ord(c) - ord('a')] += 1
            
            if tuple(char) not in dict:
                dict[tuple(char)] = []

            dict[tuple(char)].append(strs[i])

        return list(dict.values())

        


