class Solution:
    def secondHighest(self, s: str) -> int:
        
        n=len(s)
        maxi=-1
        sec_maxi=-1
        for i in range(n):
            if s[i].isdigit():
                n=int(s[i])
                if(n>maxi):
                    sec_maxi=maxi
                    maxi=n
                elif(n<maxi and n>sec_maxi):
                    sec_maxi=n
        
        
        return sec_maxi

        