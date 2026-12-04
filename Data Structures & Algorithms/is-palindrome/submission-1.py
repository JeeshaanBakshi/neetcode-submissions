class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = s                

        s=""
        for i in l:
                if i.isalpha() or i. isdigit():
                    s=s+i
                else : 
                    pass
                s=s.lower()
        print(s[::-1])       
        if s==s[::-1]:
            return True 
        else :
            return False