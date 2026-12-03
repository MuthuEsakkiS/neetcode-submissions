class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        counts = [0]*26
        base = ord('a')
        for char in s:
            counts[ord(char) - base] += 1
        
        for char in t:
            index = ord(char) - base
            if counts[index] == 0:
                return False
            counts[index] -= 1
        return True