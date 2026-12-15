class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        setchar=set() # having the values of r it starts from r=l=0 and then goes ahead with 
        l=0
        res=0 # ysing thsi instead of a string caus if the length is 0 it would not crash in the max below 

        for r in range(len(s)):
            while s[r] in setchar:
                setchar.remove(s[l]) # removes the left pointer if it is seen again and goes to the next one 
                l=l+1
            res=max(res,r-l+1) # appeds the list of thsi list the max that it went to withoit getting repeated 
            setchar.add(s[r]) #
        return res