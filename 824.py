class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        c=0
        sentance1=sentence.split()
        vowels="aeiouAEIOU"
        result=""
        for i in sentance1:
            c+=1
            if i[0] in vowels:
                result+=i+"ma"+"a"*c+ " "
            else:
                result+=i[1:]+i[:1]+"ma"+"a"*c+ " "
        return result.strip()
