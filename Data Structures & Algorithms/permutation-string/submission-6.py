class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        s1count = {}
        s2count = {}
        if len(s1) > len(s2):
            return False
        for char in range(len(s1)):
            s1count[s1[char]] = s1count.get(s1[char], 0)+1
        for right in range(len(s2)):
            s2count[s2[right]] = s2count.get(s2[right], 0)+1
            if (right - left + 1) > len(s1):
                s2count[s2[left]] -= 1
                if s2count[s2[left]] == 0:
                    del s2count[s2[left]]
                left += 1
            if s1count == s2count:
                return True
        return False                        