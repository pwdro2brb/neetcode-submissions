class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        conS, conT = {}, {}

        for i in range(len(t)):
            conS[s[i]] = 1 + conS.get(s[i], 0)
            conT[t[i]] = 1 + conT.get(t[i], 0)
        return conS == conT