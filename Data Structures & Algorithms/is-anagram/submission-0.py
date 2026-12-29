class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic=dict()
        for i in range(len(s)):
            if s[i] not in dic:    
                dic[s[i]]=1
            else:
                c=dic[s[i]]
                c=c+1
                dic[s[i]]=c
        for i in range(len(t)):
            if t[i] not in dic:
                return False
            elif t[i] in dic:
                c=dic[t[i]]
                c=c-1
                dic[t[i]]=c
        print(dic)
        for i in range(len(dic)):
            if dic[s[i]]!=0:
                return False
        return True
        
