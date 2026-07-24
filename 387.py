class Solution:
    def firstUniqChar(self, s: str) -> int:
        
        index=0
        for i in range(len(s)):
            count=0
            for j in range(len(s)):
                if s[i]==s[j]:
                    count+=1
            if count==1:
                index=i
                break
            elif count>1:
                index=-1
        return index