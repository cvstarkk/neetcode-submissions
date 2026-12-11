class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sChar = {}
        tChar = {}

        for c in s:
            sChar[c] = sChar.get(c, 0) + 1
        for c in t:
            tChar[c] = tChar.get(c, 0) + 1
        
        if sChar == tChar:
            return True
        else: 
            return False