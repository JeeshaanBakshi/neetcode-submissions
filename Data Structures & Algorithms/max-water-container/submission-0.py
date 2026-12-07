class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l,r=0,len(heights)-1
        lst=[]
        best=0
        #if the min height is less tahn the left 
        while l<r:
             heightwater=min(heights[l],heights[r])
             area=heightwater*(r-l)
             best=max(best,area)
             if heights[l]<heights[r]:
                l=l+1
              
             else:
                r=r-1
        return best
              
