class Solution:
    def isValid(self, s: str) -> bool:
        lst=[]
        count=0
        for i in range(len(s)):
            if s[i]=='[' or s[i]=='(' or s[i]=='{':
                lst.append(s[i])
                count+=1
            if count > 0 and lst:
                if s[i]==']':
                    if lst[count-1]=='[':
                        count-=1
                        lst.pop()
                    else:
                        return False
                elif s[i]==')':
                    if lst[count-1]=='(':
                        count-=1
                        lst.pop()
                    else:
                        return False
                elif s[i]=='}':
                    if lst[count-1]=='{':
                        count-=1
                        lst.pop()
                    else:
                        return False
        if not lst and count==0:
            return True
        else:
            return False
