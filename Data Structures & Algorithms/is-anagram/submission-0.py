class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = {}
        b = {}
        for i in range(len(s)):
            if s[i] in a:
                a[s[i]] += 1 
            else:    
                a[s[i]] = 1 
        for k in range(len(t)):
            if t[k] in b:
                b[t[k]] +=1
            else:    
                b[t[k]] = 1 

        if (a == b):
            return True
        return False
