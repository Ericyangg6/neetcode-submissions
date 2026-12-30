class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s2) < len(s1):
            return False
        
        DictS1 = {}
        DictS2 = {}

        for i in range(len(s1)):
            DictS1[s1[i]] = 1 + DictS1.get(s1[i], 0)

        left = right = 0

        while right < len(s2):
            if right < (len(s1) - 1):
                DictS2[s2[right]] = 1+ DictS2.get(s2[right], 0)

            else:
                DictS2[s2[right]] = 1 + DictS2.get(s2[right], 0)

                if DictS1 == DictS2:
                    return True
                
                DictS2[s2[left]] -= 1
                if DictS2[s2[left]] == 0:
                    del DictS2[s2[left]]
                left += 1

            right += 1

        return False
                