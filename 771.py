class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        count=0
        jewel=set(jewels)
        for i in stones:
            if i in jewel:
                count+=1
            
        return count