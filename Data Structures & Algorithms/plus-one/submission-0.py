class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n=0
        for i in range(0,len(digits)):

                n=n+digits[i]*(10**(len(digits)-i-1))
        res=n+1
        r=[]
        for i in str(res):
            r.append(int(i))
        return r 