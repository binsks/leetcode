class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        sum=1
        if num==1:
            return False
        for i in range(2,int(num**0.5)+1):
            if num%i==0:
                sum+=i
                pair=num//i
                if pair!=i:
                    sum+=pair
        return sum==num