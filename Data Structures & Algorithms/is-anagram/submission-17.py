class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        result = {}

        for i in range(len(s)):
            result[s[i]] = 1 + result.get(s[i],0)
        
        for char in range(len(t)):
            if result.get(t[char], 0) == 0:
                return False
            result[t[char]] -= 1
            # print(result)
           
        return True