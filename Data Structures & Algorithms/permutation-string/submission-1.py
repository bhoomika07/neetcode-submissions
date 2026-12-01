class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # check if s1 is larger than s2 then not possible to have a permutation that is present in s2
        if len(s1) > len(s2):
            return False
        
        # build the first permutation of length of s1 and check
        s1_map = {}
        s2_map = {}
        for i in range(len(s1)):
            s1_map[s1[i]] = s1_map.get(s1[i],0) + 1
            s2_map[s2[i]] = s2_map.get(s2[i],0) + 1
        
        if s1_map == s2_map:
            return True
        # sliding window of fixed length window size to check for a permutation
        left = 0
        for right in range(len(s1), len(s2)):
            s2_map[s2[right]] = s2_map.get(s2[right],0) + 1

            s2_map[s2[left]]-=1
            if s2_map[s2[left]] == 0:
                del s2_map[s2[left]]
            left+=1

            if s1_map == s2_map:
                return True
        
        return False
        